# SPDX-FileCopyrightText: 2026 Ethereum TV
# SPDX-License-Identifier: MIT

"""Compare one saved, uncompressed response on stdin to known forum fingerprints."""

import csv
import hashlib
import re
import sys
from pathlib import Path


TABLES = Path(__file__).resolve().parents[1] / "supplement" / "tables"
LIMIT = 1024 * 1024
NOTE = b"\n//# sourceMappingURL="


def fingerprint(data):
    return len(data), hashlib.sha256(data).hexdigest()


def read_table(filename):
    with (TABLES / filename).open(encoding="ascii", newline="") as stream:
        return list(csv.DictReader(stream))


def indicators():
    rows = read_table("address-comparison.csv")
    if len(rows) != 3:
        raise ValueError("Check the edition")
    blocks = {}
    for label, row in zip(("first", "second", "third"), rows):
        if not row["comparison"].lower().startswith(label + " address,"):
            raise ValueError("Unexpected table order")
        blocks[int(row["compiled_portion_bytes"]), row["compiled_portion_sha256"]] = label
    complete = {}
    for row in read_table("file-fingerprints.csv"):
        key = int(row["code_bytes_before_trailing_note"]), row["code_sha256_before_trailing_note"]
        if key in blocks:
            complete[int(row["response_bytes"]), row["response_sha256"]] = blocks[key]
    for row in read_table("fingerprints.csv"):
        if row["object"] == "flashcam":
            complete[int(row["bytes"]), row["sha256"]] = "Flashcam"
    if len(complete) != 6 or len(blocks) != 3:
        raise ValueError("Incomplete indicators")
    return complete, blocks


def compare(data, complete, blocks):
    full = fingerprint(data)
    if full in complete:
        return "Exact response match (" + complete[full] + ")."
    if full in blocks:
        return "Exact compiled block match (" + blocks[full] + ")."
    body, separator, note = data.partition(NOTE)
    if separator and re.fullmatch(rb"[^\r\n]+\r?\n?", note):
        label = blocks.get(fingerprint(body))
        if label:
            return "Code matches before the final source-map comment (" + label + ")."
    return None


def main():
    if len(sys.argv) != 1 or sys.stdin.isatty():
        print("Pipe one saved response to standard input. No URL or filename arguments.", file=sys.stderr)
        return 2
    data = sys.stdin.buffer.read(LIMIT + 1)
    if not data or len(data) > LIMIT:
        print("Not compared. Supply one uncompressed response of 1 byte to 1 MiB.", file=sys.stderr)
        return 2
    result = compare(data, *indicators())
    if result:
        print(result, "Preserve the original and review authorization and logs.")
        return 1
    print("No exact match in this small set. This does not establish safety.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, csv.Error):
        print("Unable to compare. Verify the research edition and the input.", file=sys.stderr)
        sys.exit(2)
