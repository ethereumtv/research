# SPDX-FileCopyrightText: 2026 Ethereum TV
# SPDX-License-Identifier: MIT

"""Verify the files and grouped observations of the Flashbots case, offline."""

import csv
import hashlib
import itertools
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path


CASE = Path(__file__).resolve().parents[1]
OUTCOMES = ("neither", "frame_only", "selector_only", "both")


def check(ok, message):
    if not ok:
        raise ValueError(message)


ROOT = CASE.parents[1]


def verify_tree(root, label):
    """Treat the manifests as declarations, never as paths to open blindly."""
    manifest = root / "SHA256SUMS"
    check(root.is_dir() and not root.is_symlink(), "Invalid verification root")
    check(manifest.is_file() and not manifest.is_symlink(), "Missing or linked manifest")
    files = {}

    def walk(folder):
        for path in folder.iterdir():
            if folder == ROOT and path.name == ".git":
                continue
            check(not path.is_symlink(), "Unexpected symbolic link")
            if path.is_dir():
                walk(path)
            elif path != manifest:
                check(path.is_file(), "Unexpected file type")
                files[path.relative_to(root).as_posix()] = path

    walk(root)
    seen = set()
    for line in manifest.read_text(encoding="ascii").splitlines():
        digest, separator, name = line.partition("  ")
        check(separator and re.fullmatch("[0-9a-f]{64}", digest), "Malformed manifest")
        check(name in files and name not in seen, "Unknown or repeated manifest entry")
        seen.add(name)
        actual = hashlib.sha256(files[name].read_bytes()).hexdigest()
        check(actual == digest, "Checksum mismatch in " + name)
    check(seen == set(files), "Unexpected file outside the manifest")
    print(f"{label} files verified: {len(seen)} checksums")


def verify_files():
    verify_tree(ROOT, "Repository")
    verify_tree(CASE, "Case")


def table(name):
    with (CASE / "evidence" / (name + ".csv")).open(encoding="ascii", newline="") as stream:
        reader = csv.DictReader(stream)
        keys = reader.fieldnames or []
        check(keys and len(keys) == len(set(keys)), "Bad header in " + name)
        rows = list(reader)
        check(rows and all(None not in r and all(r.values()) for r in rows), "Bad row in " + name)
        return rows


def total(rows, field, weight=None):
    return sum(int(r[field]) * (int(r[weight]) if weight else 1) for r in rows)


def forum():
    names = table("filenames")
    earlier = total(names, "each_early_run", "names")
    later = total(names, "later_inventory", "names")
    shared = sum(int(r["names"]) for r in names if r["each_early_run"] == r["later_inventory"] == "1")
    check((earlier, later, shared) == (16, 18, 15), "Filename overlap")
    styles = table("stylesheets")
    times = [datetime.strptime(r["later_modified_utc"], "%Y-%m-%dT%H:%M:%SZ") for r in styles]
    span = int((max(times) - min(times)).total_seconds())
    check(len(styles) == 3 and span == 115, "Stylesheet timing")
    print(f"Theme script names: {earlier} earlier, {later} later, {shared} shared. Stylesheet span: {span}s.")

    pages = table("page-groups")
    old = [r for r in pages if r["inline_blocks"] == "5"]
    new = [r for r in pages if r["inline_blocks"] == "0"]
    check(len(old) + len(new) == len(pages), "Unexpected inline block count")
    for group, expected in ((old, (35, 35, 20)), (new, (29, 28, 17))):
        others = [r for r in group if r["group"] == "other_types"]
        counts = total(group, "captures"), total(group, "addresses"), total(others, "captures")
        check(counts == expected, "Page counts by group")
    check(all(r["stylesheets"] == "older" for r in old) and
          all(r["stylesheets"] == "newer" for r in new), "Stylesheet groups")
    pairs = table("matched-pages")
    overlap = total(pairs, "shared_addresses")
    distinct = total(pages, "addresses") - overlap
    check(distinct == 60 and overlap == 3, "Address overlap")
    matched = [total([r for r in group if r["group"] == "matched_type"], "captures")
               for group in (old, new)]
    shared = total(pairs, "capture_pairs")
    check(shared == 3 and matched[0] * matched[1] - shared == 177, "Other-address controls")
    blocks = table("inline-blocks")
    sizes = [total(blocks, k) for k in ("code_bytes", "tag_bytes", "newline_bytes")]
    check(len(blocks) == 5 and sizes == [5601, 480, 5], "Block measurements")
    size = sum(sizes)
    losses = {r["size_assignment"]: (int(r["capture_pairs"]), int(r["loss_min_bytes"]),
                                    int(r["loss_max_bytes"])) for r in pairs}
    check(losses == {"unique": (2, size, size), "ambiguous": (1, size, 6113)}, "Matched pages")
    print(f"Crawler captures: {total(pages, 'captures')} on {distinct} addresses. "
          f"Two unambiguous pairs each lost {size:,} bytes.")


def outside_archive():
    rows = table("archive-entries")
    kinds = Counter()
    for r in rows:
        kinds[r["kind"]] += int(r["entries"])
    check(kinds == {"script": 14, "revisit": 2, "html": 1}, "Archive classes")
    scripts = [r for r in rows if r["kind"] == "script"]
    stated = [r for r in scripts if r["length_bytes"] == "418"]
    unstated = [r for r in scripts if r["length_bytes"] == "unstated"]
    check((total(stated, "entries"), total(unstated, "entries")) == (6, 8), "Archive length counts")
    check(len({r["digest_group"] for r in stated}) == 1, "Digest group mismatch")
    dates = Counter()
    for r in scripts:
        dates[r["modified_day_utc"]] += int(r["entries"])
    check(dates == {"2026-12-15": 13, "2026-12-22": 1}, "Modification dates")
    check({r["modified_day_utc"] for r in stated} == set(dates), "Shared digest across dates")
    check(min(r["capture_day_utc"] for r in stated) < max(dates), "Earlier archive observation")
    day24 = [r for r in scripts if r["capture_day_utc"] == "2026-12-24"]
    check(total(day24, "entries") == 2 and all(r["length_bytes"] == "unstated" and
          r["modified_day_utc"] == "2026-12-15" and r["digest_group"] != stated[0]["digest_group"]
          for r in day24), "24 December archive comparison")
    print(f"Archive: {sum(kinds.values())} entries, {kinds['script']} script responses, "
          f"{total(stated, 'entries')} explicit lengths of 418 bytes.")


def domains():
    # Keep duplicate choices. Two reports may have the same outcome.
    profiles = []
    basis = Counter()
    linked = []
    for r in table("domain-profiles"):
        count = int(r["domains"])
        counts = [int(r[k]) for k in OUTCOMES]
        check(1 <= count <= 37 and min(counts) >= 0 and sum(counts) in (1, 2), "Domain profile")
        choices = tuple(i for i, n in enumerate(counts) for _ in range(n))
        profiles.extend([choices] * count)
        if r["basis"] == "response_linked":
            linked.extend([choices] * count)
        basis[r["basis"]] += count
        basis[r["basis"] + "_reports"] += count * len(choices)
    check(basis == {"response_linked": 34, "response_linked_reports": 41,
                    "report_indicator": 3, "report_indicator_reports": 3}, "Evidence tiers")
    check(Counter(itertools.chain.from_iterable(linked)) == {0: 12, 1: 17, 2: 12}, "Linked subset")
    check(sum(1 in p for p in linked) == 15, "Response-linked frame domains")
    all_reports = Counter(itertools.chain.from_iterable(profiles))
    check(all_reports == {0: 14, 1: 18, 2: 12}, "Report outcomes")
    with_frame = sum(1 in p for p in profiles)
    with_selector = sum(2 in p for p in profiles)
    check((with_frame, with_selector) == (16, 10), "Domain outcomes")
    check(not any(1 in p and 2 in p for p in profiles), "Domain with both matches")
    selections = [(s.count(1), s.count(2), s.count(3)) for s in itertools.product(*profiles)]
    check(Counter(selections) == {(15, 10, 0): 64, (16, 10, 0): 64}, "Domain selection")
    print(f"Opening fingerprint: {sum(all_reports.values())} reports, {len(profiles)} domains "
          f"({basis['response_linked']} response-linked, {basis['report_indicator']} indicator only).")
    print(f"Exact matches: {all_reports[1]} frame, {all_reports[2]} selector, {all_reports[3]} both. "
          f"One per domain: {len(selections)} selections, 15-16 frame, 10 selector, 0 both.")


def scans():
    periods = table("scan-periods")
    for row in periods:
        check(sum(int(row[k]) for k in OUTCOMES) == int(row["reports"]), "Period totals")
    before = [r for r in periods if r["period"] in ("dec20_21", "dec22_early")]
    after = [r for r in periods if r["period"] in ("dec22_late", "dec23_25")]
    for rows, expected in ((before, (12, 10, 12, 0, 12)), (after, (26, 23, 0, 17, 0))):
        actual = tuple(total(rows, k) for k in ("reports", "domains", "selector_request",
                                                "frame_only", "selector_only"))
        check(actual == expected, "Period comparison")
    check(total(periods, "reports") == 38, "Detailed sample")
    outer = {r["period"]: (int(r["selector_request"]), int(r["reports"])) for r in periods
             if r["period"] in ("dec20_21", "dec23_25")}
    check(outer == {"dec20_21": (10, 10), "dec23_25": (0, 11)}, "Omitting 22 December")
    pairs = table("repeat-pairs")
    same = [r for r in pairs if r["host"] == "same"]
    matches = total(same, "relation_count")
    changed = total(same, "frame_changed", "relation_count")
    check((total(pairs, "relation_count"), matches, changed) == (5, 3, 1), "Repeat pairs")
    check(total(same, "country_changed", "relation_count") == matches, "Scanner countries")
    check(all(r["frame_changed"] == r["beacon_changed"] for r in pairs), "Beacon changes")
    for flag in ("control_changed", "tracker_changed", "request_changed", "status_changed"):
        check(total(pairs, flag, "relation_count") == 0, "Change in " + flag)
    print(f"Detailed scans: {total(periods, 'reports')}. "
          f"Same-host pairs: {changed}/{matches} changed frame, all changed country.")

    analytics = table("analytics")
    comparisons = (
        (("early", "late"), (0, 27, 11, 11)),
        (("additional",), (0, 1, 1, 1)),
        (("early", "late", "additional"), (0, 28, 12, 12)),
        (("omit_two_largest",), (0, 19, 7, 7)),
    )
    for groups, expected in comparisons:
        sample = [r for r in analytics if r["sample"] in groups]
        stats = tuple(total([r for r in sample if r["region"] == g], k)
                      for g in ("inside", "outside") for k in ("beacon", "reports"))
        check(stats == expected, "Beacon split")
        if len(groups) == 3:
            print(f"Recorded beacons: {stats[0]}/{stats[1]} inside the region, "
                  f"{stats[2]}/{stats[3]} outside.")
    controls = table("file-controls")
    hashes = {r["resource"]: int(r["distinct_digests"]) for r in controls}
    check(hashes == {"hidden_page": 4, "tracker": 2, "control": 1}, "File comparison")
    check(all(int(r["reports"]) == 38 for r in controls), "Control sample")
    flags = {r["resource"]: (r["cache_hit"], r["dynamic"]) for r in controls}
    check(flags == {"tracker": ("38", "0"), "hidden_page": ("0", "38"),
                    "control": ("na", "na")}, "Cache flags")
    cache = table("cache-groups")
    late = [r for r in cache if r["period"] == "late"]
    for rows, expected in ((cache, (21, 23, 0, 15)), (late, (10, 11, 0, 15))):
        stats = tuple(total(rows, k, "locations") for k in ("a_http200", "a_reports", "b_http200", "b_reports"))
        check(stats == expected, "Tracker groups")
    mixed = sum(int(r["locations"]) for r in late if int(r["a_reports"]) and int(r["b_reports"]))
    check(mixed == 0 and total(late, "locations") == 10, "Location overlap")
    with_b = [r for r in late if int(r["b_reports"])]
    check(total(with_b, "locations") == 2, "Later groups with tracker B")
    print(f"Later location groups with both tracker versions: {mixed}/{total(late, 'locations')}.")


def wider_forums():
    survey = table("forum-survey")
    followup = table("forum-followup")
    code = table("forum-code")
    versions = table("frame-versions")
    coverage = ["hosts_with_200", "attempts", "responses_200", "at_limit", "hosts_all_200_below_limit"]
    for rows, key, labels, fields in [
        (survey, "pass", ["first", "second"],
         ["inputs", "recognized", "additional_final_hosts", "no_asset_address", "matching_inputs", "positive_aliases"] + coverage),
        (followup, "source", ["recheck", "map_lead"],
         ["inputs", "recognized", "with_theme_script", "detector_flags", "matching_inputs"] + coverage),
        (code, "address", ["original", "second"], ["forums", "prefix_bytes", "earlier_original_matches"]),
        (versions, "version", ["original_page", "archived_page", "without_analytics", "other", "unavailable"],
         ["reports", "selector_matches"]),
    ]:
        check(list(rows[0]) == [key] + fields, "Unexpected columns in " + key)
        check([r[key] for r in rows] == labels, "Unexpected labels in " + key)
        check(all(r[f].isdecimal() for r in rows for f in fields), "Invalid count in " + key)
    stats = [tuple(int(v) for k, v in r.items() if k != "pass") for r in survey]
    check(stats == [(2829, 2356, 2345, 1167, 8, 0, 1188, 7894, 7885, 1, 1186),
                    (440, 178, 177, 32, 2, 2, 146, 717, 715, 0, 145)], "Survey counts")
    unique = total(survey, "matching_inputs") - total(survey, "positive_aliases")
    extra = [tuple(int(v) for k, v in r.items() if k != "source") for r in followup]
    check(extra == [(1199, 1198, 607, 2, 0, 605, 4026, 4015, 27, 573),
                    (1, 1, 1, 1, 1, 1, 3, 3, 0, 1)], "Follow-up counts")
    check(extra[0][0] == total(survey, "no_asset_address"), "Repeat inputs")
    combined = survey + [followup[0]]
    check([total(combined, field) for field in coverage] == [1939, 12637, 12615, 28, 1904],
          "Survey coverage, excluding the separate source-map lead")
    check(total(survey, "recognized") - total(combined, "hosts_with_200") == 595, "No successful response")
    all_other = unique + total(followup, "matching_inputs")
    check(unique == 8 and all_other == total(code, "forums") == 9, "Positive site counts")
    check([(int(r["forums"]), int(r["prefix_bytes"]), int(r["earlier_original_matches"])) for r in code]
          == [(2, 676, 0), (7, 707, 2)], "Forum file comparison")
    check([(int(r["reports"]), int(r["selector_matches"])) for r in versions]
          == [(18, 0), (2, 2), (10, 10), (11, 0), (3, 0)], "Page versions")
    profiles = table("domain-profiles")
    counts = [total(profiles, field, "domains") for field in ("neither", "frame_only", "selector_only", "both")]
    check(total(versions, "reports") == sum(counts) and int(versions[0]["reports"]) == counts[1] + counts[3]
          and total(versions, "selector_matches") == counts[2] + counts[3]
          and int(versions[0]["selector_matches"]) == counts[3], "Frame profile comparison")
    print(f"Recognized inputs: {total(survey, 'recognized')}. Final hostnames: {total(survey, 'additional_final_hosts')}.")
    print(f"Inputs with a theme response: {total(combined, 'hosts_with_200')}. "
          f"Responses reaching the read limit: {total(combined, 'at_limit')}.")
    print(f"Survey forums: {unique}. Including separate lead: {all_other}. Selector matches: {total(versions, 'selector_matches')}.")


def companion(name):
    path = CASE / "supplement" / "tables" / (name + ".csv")
    with path.open(encoding="ascii", newline="") as stream:
        reader = csv.DictReader(stream)
        keys = reader.fieldnames or []
        check(keys and len(keys) == len(set(keys)), "Bad header in " + name)
        rows = list(reader)
        check(rows and all(None not in r and all(r.values()) for r in rows), "Bad row in " + name)
        return rows


def numbers(row, names):
    return tuple(int(row[n]) for n in names.split())


def totals(rows, names):
    return tuple(total(rows, name) for name in names.split())


def stamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def check_changes():
    pairs = companion("archive-pairs")
    check(len(pairs) == len({r["forum"] for r in pairs}) == 9, "Forum duplicates")
    styles = Counter(r["ad_stylesheet"] for r in pairs)
    check(styles == {"appeared": 5, "retained": 2, "absent": 2}, "Ad history")
    for row in pairs:
        s0, s1, j0, j1 = numbers(row, "styles_before styles_after theme_scripts_before theme_scripts_after")
        check(s1 - s0 == int(row["ad_stylesheet"] == "appeared") and j1 == j0 + 1, "Page deltas")
        check(row["same_revision"] == row["retained_order"] == "yes", "Page alignment")
    check(totals(pairs, "styles_before styles_after theme_scripts_before theme_scripts_after")
          == (272, 277, 2, 11), "Archive pairs")
    later = {r["forum"] for r in pairs if r["address"] == "second"}
    check(len(later) == 7 and len(pairs) - len(later) == 2, "Address groups")
    changes = companion("earlier-versions")
    switched = {r["forum"] for r in changes}
    check(len(changes) == 3 and switched == {"Roon", "Wiren Board"} and switched <= later,
          "The same alternate hostname comparison cannot add another forum")
    code = {row["address"]: row for row in table("forum-code")}
    check(int(code["second"]["earlier_original_matches"]) == len(switched)
          and int(code["second"]["forums"]) == len(later), "Historical count and group size")
    check({(r["forum"], r["second_host"]) for r in changes}
          == {("Roon", "main"), ("Wiren Board", "main"), ("Wiren Board", "alternate")},
          "Each forum and later hostname counted once")
    check({(r["forum"], r["first_seen_utc"]) for r in changes}
          == {("Roon", "2026-12-24T14:08:48Z"), ("Wiren Board", "2026-12-26T07:37:31Z")},
          "Earlier observations")
    for row in changes:
        earlier = stamp(row["first_seen_utc"])
        cached = stamp(row["second_cache_utc"])
        check(row["second_observed_date_utc"] == "2026-12-27", "Later observation date")
        observed = datetime.fromisoformat(row["second_observed_date_utc"]).date()
        check(earlier < cached and cached.date() < observed, "Observed order")
        check((observed - earlier.date()).days == int(row["calendar_days_between"]),
              "UTC calendar day difference")
        check(numbers(row, "first_bytes second_bytes") == (770, 801), "Response sizes")
        pair = (row["first_evidence"], row["first_theme_link"])
        check(pair == (("body", "direct") if row["forum"] == "Roon" else ("report_digest", "inferred")),
              "Evidence strength")
    cache = {r["forum"]: stamp(r["second_cache_utc"]) for r in changes}
    check((cache["Roon"] - cache["Wiren Board"]).total_seconds() == 11556, "Cache gap")
    forms = companion("source-comparison")
    check(totals(forms, "maps") == (9,), "Map count")
    check([numbers(r, "maps source_bytes compiled_without_lf prefix_including_lf") for r in forms]
          == [(1, 516, 675, 676), (1, 770, 675, 676), (7, 541, 706, 707)], "Mapped inputs")
    fingerprints = companion("fingerprints")
    check(len(fingerprints) == len({r["sha256"] for r in fingerprints}) == 6 and
          all(re.fullmatch(r"[a-f0-9]{64}", r["sha256"]) for r in fingerprints), "Fingerprint syntax")
    sizes = {r["object"]: int(r["bytes"]) for r in fingerprints}
    check(sizes == {"flashcam": 1465, "first_compiled": 675, "first_prefix": 676,
                    "second_source": 541, "second_compiled": 706, "second_prefix": 707}, "Byte conventions")
    windows = companion("ad-windows")
    changed = {r["forum"] for r in pairs if r["ad_stylesheet"] == "appeared"}
    check(len(windows) == 5 and {r["forum"] for r in windows} == changed, "Advertising evidence")
    check(sum(r["prior_switch_off_date"] != "unknown" for r in windows) == 2, "Two direct switches")
    check(all(r["order_known"] == "no" and r["last_neither_date"] < r["first_both_date"] for r in windows),
          "No inferred ordering")
    settings = companion("ad-settings")
    for r in settings:
        sites, complete, enabled = numbers(r, "sites all_123_values switch_on")
        on = sum(numbers(r, "switch_only on_other_changes_no_provider on_provider_fields"))
        check(sites == complete and enabled == on and enabled + int(r["off_provider_fields"]) <= sites,
              "Advertising partitions")
    check([numbers(r, "sites switch_on switch_only") for r in settings] ==
          [(5, 5, 5), (4, 2, 0), (73, 13, 6), (321, 98, 69)], "Advertising comparison")
    print("Archive pairs: 272 to 277 stylesheets, 2 to 11 theme scripts. Two earlier links among seven.")
    print("Five gained an advertising stylesheet. Two had direct earlier switch readings.")


def check_samples():
    coverage = companion("version-coverage")
    for row in coverage:
        n, missing, unreadable, observed, full, hits = numbers(
            row, "destinations unlisted listed_unreadable readable complete matches")
        check(n == missing + unreadable + observed and hits <= full <= observed, "Coverage")
    check(len(coverage) == 8 and
          [numbers(r, "readable matches") for r in coverage] ==
          [(68, 8), (1116, 0), (82, 8), (1245, 0), (82, 8), (1845, 0), (83, 9), (1845, 0)],
          "Readable host comparison")
    lead = [r for r in coverage if r["sample"] == "with_lead"]
    check(totals(lead, "destinations unlisted listed_unreadable readable") == (2521, 590, 3, 1928),
          "Separate lead")
    labels = companion("labels")
    check(totals(labels[:3], "destinations readable complete matches") == (97, 83, 82, 9)
          and [int(r["matches"]) for r in labels] == [2, 6, 1, 0], "Version variants")
    bands = companion("membership-bands")
    for r in bands:
        check(int(r["readable"]) == sum(numbers(r, "october_readable other_readable")), "Membership bands")
    for prefix, expected in (("initial", 1109), ("rechecked", 1654)):
        subset = [r for r in bands if r["sample"] == prefix]
        check(totals(subset, "readable october_readable october_matches other_matches") ==
              (expected, 68, 8, 0), "Membership subset")
    spellings = companion("directory-spellings")
    check([int(r["forums_with_entry"]) for r in spellings] == [6, 1, 1] and
          len({r["spelling"] for r in spellings}) == 3, "Spelling counts")
    coverage = companion("directory-coverage")
    for row in coverage:
        n, ok, absent, names = numbers(row, "destinations status_200 no_200 name_matches")
        check(n == ok + absent and names <= ok, "Directory coverage")
    for family in ("october", "other"):
        pieces = [r for r in coverage if r["label_group"] == family]
        fields = "destinations status_200 no_200 name_matches"
        check(len(pieces) == 3 and totals(pieces[:2], fields) == numbers(pieces[2], fields), "Directory join")
    combined = [r for r in coverage if r["sample"] == "combined"]
    check(totals(combined, "destinations status_200 name_matches") == (2584, 2213, 13), "Directory union")
    check([numbers(r, "name_matches status_200") for r in combined] == [(12, 84), (1, 2129)],
          "Directory cohorts")
    controls = companion("directory-controls")
    for r in controls:
        n, a, b, c, d = numbers(r, "forums with_script both without_script name_without_script")
        check(n == a + c and b <= a and d <= c, "Directory groups")
    check([numbers(r, "both with_script name_without_script without_script") for r in controls] ==
          [(8, 9, 4, 61), (6, 9, 3, 61), (8, 9, 4, 26)], "Coverage controls")
    activity = companion("activity-controls")
    check(all(numbers(r, "accounts sampled_matches other_accounts") == (459, 7, 452) for r in activity),
          "Activity denominator")
    check([numbers(r, "matches_passing others_passing") for r in activity] ==
          [(2, 1), (2, 0), (2, 0), (3, 7)], "Activity sensitivity")
    index = companion("flashbots-index")
    check(total(index, "directory_paths") == total(index, "name_in_path") == 0, "Directory gaps")
    check([numbers(r, "index_entries profiles") for r in index if r["archive"] == "Wayback 202612"]
          == [(1883, 87)], "December index")
    print("Readable destinations: 8/82 vs 0/1,845 before adding the separate case.")
    print("Directory controls: 8/9 vs 4/61. No Flashbots directory result.")


def check_followup():
    grouped = companion("later-scans")
    for day, counts in [("2026-12-26", (1, 6)), ("2026-12-28", (3, 4))]:
        batch = [r for r in grouped if r["day"] == day]
        check(total(batch, "hosts") == 6 and total(batch, "reports_per_host", "hosts") == 7,
              "Later scan coverage")
        check(tuple(total(batch, k, "hosts") for k in ("page_one", "page_two")) == counts,
              "Hidden page versions")
        for r in batch:
            n = int(r["reports_per_host"])
            check(n == sum(numbers(r, "page_one page_two")) and
                  numbers(r, "opener_matches next_file_one next_file_two") == (n, n, n), "Scan profile")
    check(len(grouped) == 6 and sum(int(r["hosts"]) for r in grouped) == 12, "Host totals")
    check([r["repeat_gap_seconds"] for r in grouped if min(numbers(r, "page_one page_two")) > 0] ==
          ["156"], "One repeated host with two page fingerprints")
    routes = companion("other-routes")
    check(totals([r for r in routes if r["sample"] == "other_reports"], "reports") == (56,),
          "Other routes")
    check([int(r["reports"]) for r in routes] == [5, 3, 2, 46, 10], "Distinct samples")
    pairs = companion("companion-controls")
    for r in pairs:
        groups, shared, a, other, b, same, n = tuple(int(v) for v in list(r.values())[1:])
        check(n == groups * (groups - 1) // 2 == shared + other and
              same == a + b and a <= shared and b <= other, "Companion pair partitions")
    check(len(pairs) == 8 and int(pairs[0]["total_pairs"]) == 435 and int(pairs[-1]["total_pairs"]) == 253,
          "Pair controls")
    wallets = companion("wallet-apps")
    check(len({r["app"] for r in wallets}) == 7 and
          Counter((r["on_six_app_list"], r["search_in_notes"]) for r in wallets) ==
          {("yes", "observed"): 4, ("yes", "not_observed"): 2, ("no", "separate_routine"): 1},
          "Wallet evidence distinctions")
    attempts = companion("outreach")
    check(totals(attempts, "organizations initial_attempts alternate_address_attempts initial_delivery_notices")
          == (15, 15, 3, 3), "Disclosure attempts")
    check(total([r for r in attempts if r["group"] != "precautionary"], "organizations") == 10,
          "Ten direct organizations")
    check(len(list((CASE / "evidence").glob("*.csv"))) == 16 and
          len(list((CASE / "supplement" / "tables").glob("*.csv"))) == 27, "Table inventory")
    print("Earlier comparison of 14 reports on 12 hostnames across two days. Six listed apps, one separate routine.")
    print("Ten organizations plus five precautions. Three reported failures and three alternate routes.")


def check_timing():
    """Recount the overlapping triples from the anonymized time differences."""
    rows = companion("timing-gaps")
    check(len(rows) == 795, "Timing population")
    fields = ("day_group", "run", "position", "elapsed_seconds")
    runs = []
    for row in rows:
        day = row["day_group"]
        check(tuple(row) == fields and day in ("dec15", "other"), "Timing schema")
        number, position, seconds = numbers(row, "run position elapsed_seconds")
        if number == len(runs) + 1:
            check(seconds == 0, "Timing origin")
            runs.append((day, []))
        check(runs and number == len(runs), "Timing run order")
        group, times = runs[-1]
        check(group == day and position == len(times) + 1, "Timing row order")
        check(not times or 0 <= seconds - times[-1] <= 142, "Timing step")
        times.append(seconds)

    check(len(runs) == 510 and max(len(t) for _, t in runs) == 32, "Timing run sizes")
    check(sum(len(t) for day, t in runs if day == "dec15") == 292, "Timing day counts")
    totals = Counter()
    matches = []
    for run_number, (day, times) in enumerate(runs, 1):
        for i, j, k in itertools.combinations(range(len(times)), 3):
            a, b, c = times[i], times[j], times[k]
            if c - a > 142:
                continue
            totals["all"] += 1
            if c - a == 142:
                totals["full_span"] += 1
            if day == "dec15":
                totals["day"] += 1
            if b - a == c - b > 0:
                totals["equal"] += 1
                if day == "dec15":
                    totals["day_equal"] += 1
                if b - a == 71:
                    offsets = [t - a for t in times if a <= t <= c]
                    check((run_number, len(times), i + 1, j + 1, k + 1, a) == (35, 32, 19, 25, 31, 73),
                          "Timing example positions")
                    matches.append((day, offsets))
    check(totals == Counter(all=6112, day=5982, equal=69, day_equal=66, full_span=79), "Timing totals")
    check(matches == [("dec15", [0, 2, 8, 14, 22, 38, 71, 77, 80, 88, 94, 141, 142])],
          "Timing match")
    print("795 comparison hosts, 6,112 triples, 69 with equal gaps, one with two 71-second gaps.")


def check_historical_hosts():
    """Recount the fixed scan sample. No network lookups or live addresses."""
    rows = companion("observed-page-hosts")
    keys = ("page_hostname_defanged first_day_dec_utc last_day_dec_utc scan_count "
            "first_opener second_opener document_1 document_2 both_later_scripts")
    check(list(rows[0]) == keys.split(), "Historical record columns")
    names = [r["page_hostname_defanged"] for r in rows]
    check(len(names) == 54 and names == sorted(set(names)), "Unique final hostnames")
    normalized = set()
    check(min(int(r["first_day_dec_utc"]) for r in rows) == 20, "Earliest day in the sample")
    groups = Counter()
    second_document_days = Counter()
    profiles = Counter()
    reports = Counter()
    days = Counter()
    day_sites = Counter()
    docs = Counter()
    shared = Counter()
    for name, row in zip(names, rows):
        parts = name.split("[.]")
        check(len(parts) >= 2 and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?", v)
                                      and len(v) <= 63 for v in parts), "Broken dots only")
        normalized.add(tuple(parts[1:] if parts[0] in ("m", "www") else parts))
        check(all(re.fullmatch("0|[1-9][0-9]*", row[k]) for k in keys.split()[1:]),
              "Unsigned scan counts")
        first, last, n, a, b, d1, d2, both = numbers(row, " ".join(keys.split()[1:]))
        check(20 <= first <= last <= 28 and 1 <= n <= 61 and (n > 1 or first == last),
              "December dates and scan count")
        check(a in (0, n) and b in (0, n) and a + b <= n and d1 + d2 <= n and both <= n,
              "Opening and document matches")
        if a:
            check(last <= 25 and both == 0, "First opening file")
            if d1 or d2:
                check(first == last == 25 and (n, d1, d2) == (2, 1, 1), "First opener and both documents")
            group = "A"
        elif b:
            check(first == last and first in (26, 28) and d1 + d2 == both == n,
                  "Second opening file")
            group = "B"
            profiles[(first, n, d1, d2)] += 1
            second_document_days[first] += d2
            days[first] += n
            day_sites[first] += 1
        elif both:
            check(name == "biengioilanhtho[.]gov[.]vn" and first == last == 27 and
                  n == d2 == both == 1, "Portal comparison")
            group = "C"
        else:
            check(name == "www[.]mm-authorizedtours[.]com" and first == last == 28 and
                  n == 1 and d1 == d2 == 0, "Domain only")
            group = "D"
        groups[group] += 1
        reports[group] += n
        docs[group] += d2
        if d2 and both:
            shared[group] += 1
    check(len(normalized) == 49, "Prefix sensitivity")
    check(groups == Counter(A=36, B=16, C=1, D=1) and reports == Counter(A=41, B=18, C=1, D=1),
          "Disjoint groups and reports")
    check(sum(reports.values()) == 61 and sum(int(r["first_day_dec_utc"]) == 28 for r in rows) == 11,
          "Sample and first appearances")
    check(days == {26: 7, 28: 11} and day_sites == {26: 6, 28: 10}, "Second script by day")
    check(profiles == {(26, 2, 0, 2): 1, (26, 1, 1, 0): 1, (26, 1, 0, 1): 4,
                       (28, 2, 1, 1): 1, (28, 1, 1, 0): 3, (28, 1, 0, 1): 6},
          "Second opening file, per-host scan and document counts")
    check(second_document_days == {26: 6, 28: 7}, "Shared document by scan day")
    check(totals(rows, "document_1 document_2 both_later_scripts") == (6, 15, 19) and
          docs["A"] == 1 and docs["B"] == 13 and shared["B"] == 12,
          "Shared document and two later scripts")
    matches = [r for r in rows if r["second_opener"] == r["both_later_scripts"] == r["scan_count"]
               and int(r["document_1"]) > 0]
    check(len(matches) == total(matches, "document_1") == 5, "Three-file comparison")
    check(Counter(r["first_day_dec_utc"] for r in matches) == {"26": 1, "28": 4},
          "Three-file matches by day")
    print("61 scans on 54 other hostnames. Opening matches on 36 and 16 of them.")
    print("Five scans on five hosts matched the three files. One on 26 December, four on 28.")
    print("One portal matched three files in 13 scans of 12 other hosts. One domain-only result.")


def check_intervals():
    """Compare the operator timeline with the published start and end minutes."""
    rows = companion("intervals-timeline")
    expected = [
        ("first_key", "2026-12-26T14:15:13Z", "na"),
        ("admin_key", "2026-12-26T14:18:55Z", "na"),
        ("component_created", "2026-12-26T14:24:32Z", "na"),
        ("component_live", "2026-12-26T14:24:34Z", "2026-12-26T14:24Z"),
        ("component_removed", "2026-12-28T16:25:00Z", "2026-12-28T16:25Z"),
    ]
    columns = ["event", "utc", "seconds_from_first_key", "public_notice_minute_utc"]
    check(len(rows) == len(expected) and all(list(row) == columns for row in rows),
          "Intervals table shape")
    times = []
    for row, (event, utc, minute) in zip(rows, expected):
        check((row["event"], row["utc"]) == (event, utc), "Intervals event and time")
        times.append(stamp(row["utc"]))
        elapsed = (times[-1] - times[0]).total_seconds()
        check(row["seconds_from_first_key"] == str(int(elapsed)), "Intervals elapsed time")
        check(row["public_notice_minute_utc"] == minute and
              (minute == "na" or times[-1].strftime("%Y-%m-%dT%H:%MZ") == minute),
              "Intervals notice precision")
    first, admin, created, live, removed = times
    check((live - first).total_seconds() == 561 and
          (created - admin).total_seconds() == 337 and
          (live - created).total_seconds() == 2 and
          (removed - live).total_seconds() == 180026, "Intervals event durations")
    earliest = stamp("2026-12-26T14:22:10Z")
    check((earliest - admin).total_seconds() == 195 and
          (created - earliest).total_seconds() == 142, "Intervals file comparison")
    print("Intervals reported 561 seconds to activation and 180,026 seconds live.")
    print("Both endpoints agree with the minute precision of the public announcement.")


def check_update():
    """Compare dated evidence, keeping missing pages and unmatched pages separate."""
    status = companion("forum-status")
    old = {r["forum"]: r for r in companion("archive-pairs")}
    current = {r["forum"]: r for r in status}
    changed = ("SaddoBoxing", "Failbetter Games", "Victorious in Prayer", "Viki")
    absent = {"Roon", "Wiren Board", "Mudspike", "Intervals"}
    check(len(status) == 10 and set(current) == set(old) | {"Flashbots"}, "Ten forums")
    for name, row in current.items():
        before = {"Wiren Board": "Connection refused", "Flashbots": "Timeout",
                  "Intervals": "Previous reference absent", "Mudspike": "Previous reference absent"}
        check(row["28_dec_2026"] == before.get(name, "Same file as 27 Dec"), "Earlier comparison")
        result = ("Timeout", "Not checked")
        if name in changed:
            result = ("Related code updated", "Yes")
        elif name == "GLPI":
            result = ("Same file as 28 Dec", "Yes")
        elif name in absent:
            result = ("No matching reference observed", "No match observed")
        check((row["29_dec_2026"], row["related_code_29_dec"]) == result, "Current comparison")
    addresses = companion("address-comparison")
    previous = {r["object"]: r["sha256"] for r in companion("fingerprints")}
    check([r["comparison"].split()[0] for r in addresses] == ["First", "Second", "Third"] and
          [int(r["compiled_portion_bytes"]) for r in addresses] == [675, 706, 708], "Address order")
    codes = [r["compiled_portion_sha256"] for r in addresses]
    check(codes == [previous["first_compiled"], previous["second_compiled"],
                    "b1107521e23305abb594b9b63ef2fb57f5a01071db22c10177a25a595dc51137"], "Code identity")
    hashes = {r["address_sha256"] for r in addresses}
    check(len(hashes) == 3 and all(re.fullmatch("[0-9a-f]{64}", x) for x in hashes), "Address digests")
    files = companion("file-fingerprints")
    check(len(files) == len({r["response_sha256"] for r in files}) == 7, "Distinct file responses")
    for r in files:
        check(all(re.fullmatch("[0-9a-f]{64}", r[c]) for c in
                  ("response_sha256", "code_sha256_before_trailing_note")), "File digest format")
        check(int(r["response_bytes"]) > int(r["code_bytes_before_trailing_note"]) > 0, "File size")
    controls = [r for r in files if r["finding"] == "Other file also present on 28 Dec"]
    check(sorted((r["forum"], int(r["response_bytes"])) for r in controls) == [("Roon", 400), ("Viki", 6104)]
          and all(r["code_sha256_before_trailing_note"] not in codes for r in controls), "Other files")
    same = [r for r in files if r["finding"] == "Exact historical match"]
    check(len(same) == 1 and same[0]["forum"] == "GLPI" and same[0]["code_sha256_before_trailing_note"] == codes[0]
          and numbers(same[0], "response_bytes code_bytes_before_trailing_note") == (770, 675), "GLPI")
    new = sorted((r for r in files if r["finding"] == "New shared block"), key=lambda r: r["http_last_modified_utc"])
    check(tuple(r["forum"] for r in new) == changed, "Four changed files")
    times = [stamp(r["http_last_modified_utc"]) for r in new]
    check([r["http_last_modified_utc"] for r in new] == ["2026-12-29T" + t + "Z" for t in
          ("07:06:37", "07:07:55", "07:08:34", "07:09:06")] and
          [(b-a).total_seconds() for a, b in zip(times, times[1:])] == [78, 39, 32], "Modification headers")
    for row in new:
        earlier = old[row["forum"]]
        check(row["code_sha256_before_trailing_note"] == codes[2] and
              row["code_bytes_before_trailing_note"] == "708", "New compiled portion")
        check(int(row["response_bytes"]) - int(earlier["response_bytes"]) ==
              (2 if earlier["address"] == "second" else 33), "Size changes")
    pairs = list(itertools.combinations(new, 2))
    check(len(pairs) == 6 and all(a["response_sha256"] != b["response_sha256"] and
          a["code_sha256_before_trailing_note"] == b["code_sha256_before_trailing_note"]
          for a, b in pairs), "Whole-file and code-only comparison")
    print("29 December. Five related files, four unmatched homepages, one timeout. Six pairs share code.")


def check_grouping():
    """Group only the archived .com and .net rows in this fixed sample."""
    domains = {}
    for r in companion("observed-page-hosts"):
        labels = r["page_hostname_defanged"].split("[.]")
        if labels[-2:] == ["gov", "vn"]:
            continue
        check(labels[-1] in ("com", "net") and (len(labels) == 2 or
              (len(labels) == 3 and labels[0] in ("www", "m"))), "Unexpected hostname grouping")
        domains.setdefault(tuple(labels[-2:]), []).append(r)
    check(len(domains) == 48, "Registration groups")
    groups = [rows for rows in domains.values() if total(rows, "second_opener")]
    check(len(groups) == 13 and all(total(g, "scan_count") == total(g, "second_opener") ==
          total(g, "both_later_scripts") for g in groups), "Second opener groups")
    repeated = [g for g in groups if total(g, "scan_count") > 1]
    varied = [g for g in repeated if total(g, "document_1") and total(g, "document_2")]
    check(sum(bool(total(g, "document_1")) for g in groups) == 5 and
          sum(bool(total(g, "document_2")) for g in groups) == 11, "Distinct document groups")
    check(len(repeated) == 4 and sorted(map(len, varied)) == [1, 2, 2] and
          all(len({r[c] for r in g for c in ("first_day_dec_utc", "last_day_dec_utc")}) == 1
              for g in repeated), "Same-day changes in archived files")
    windows = companion("registration-windows")
    fields = "names hour_18_utc hour_12_utc other_hours archived_before_2026 archived_before_2026_in_release_hour"
    check([numbers(r, fields) for r in windows] == [(18, 13, 0, 5, 16, 12), (20, 0, 13, 7, 14, 11)],
          "Registration counts")
    check([r["period_utc"] for r in windows] ==
          ["2026-01-01_to_2026-09-30", "2026-10-01_to_2026-12-29"], "Registration periods")
    check(totals(windows, fields) == (38, 13, 13, 12, 30, 23), "Registration overlap")
    print("Three of five domain groups also showed a second document. 23 of 26 names had earlier archives.")


def check_late_archive():
    """Recount the separate six-report window without joining on names or dates alone."""
    rows = companion("late-archive")
    fields = ("reports first_opener second_opener document_1 document_2 "
              "later_script_1 later_script_2 additional_confirmed_hostnames")
    check(list(rows[0]) == ["utc_day"] + fields.split(), "Late archive columns")
    expected = Counter([("2026-12-28", (1, 0, 1, 1, 0, 1, 1, 1)),
                        ("2026-12-28", (1, 0, 1, 0, 1, 1, 1, 1)),
                        ("2026-12-29", (4, 0, 0, 0, 0, 0, 0, 0))])
    check(Counter((r["utc_day"], numbers(r, fields)) for r in rows) == expected, "Late file patterns")
    check(totals(rows, fields) == (6, 0, 2, 1, 1, 2, 2, 2), "Late response counts")
    initial = companion("observed-page-hosts")
    early = total([r for r in initial if r["both_later_scripts"] == r["scan_count"]], "document_1")
    check(early == 5 and early + total(rows, "document_1") == 6 and
          len(initial) + total(rows, "additional_confirmed_hostnames") == 56, "Two comparison periods")
    print("Six further reports, two additional hostnames, one further three-file match. Four unresolved.")


def main():
    verify_files()
    forum()
    outside_archive()
    domains()
    scans()
    wider_forums()
    check_changes()
    check_samples()
    check_followup()
    check_timing()
    check_historical_hosts()
    check_intervals()
    check_update()
    check_grouping()
    check_late_archive()
    print("Checks passed for the edition files and arithmetic. Source captures are not included.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError, TypeError, csv.Error) as error:
        print("Verification failed:", error, file=sys.stderr)
        sys.exit(1)
