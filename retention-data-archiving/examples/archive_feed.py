#!/usr/bin/env python3
"""Build a native MISP feed from a reviewed list of organisation-only events."""

import argparse
import csv
from datetime import date
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import UUID

from pymisp import MISPEvent, PyMISP


def event_attributes(event):
    attributes = list(event.attributes)
    for obj in event.objects:
        attributes.extend(obj.attributes)
    return attributes


def check_scope(event, organisation, before, attributes):
    if (
        str(event.distribution) != "0"
        or event.Orgc.uuid != organisation
        or event.Org.uuid != organisation
        or event.date >= before
    ):
        raise SystemExit(f"{event.uuid}: outside the requested organisation or event date cutoff")
    if event.get("protected") in (True, "1"):
        raise SystemExit(f"{event.uuid}: this example does not archive protected events or signatures")
    records = [*attributes, *event.objects, *event.event_reports]
    if any(str(record.get("distribution")) not in {"0", "5"} for record in records):
        raise SystemExit(f"{event.uuid}: this example only accepts organisation-only or inherited records")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("event_list", type=Path, help="Reviewed event UUIDs, one per line")
    parser.add_argument("output", type=Path, help="New directory for this feed batch")
    parser.add_argument("--organisation", type=UUID, required=True, help="Owning and creator organisation UUID")
    parser.add_argument("--before", type=date.fromisoformat, required=True, help="Exclusive event date cutoff (YYYY-MM-DD)")
    parser.add_argument(
        "--index-type", action="append", required=True,
        choices=["domain", "hostname", "ip-dst", "ip-src", "md5", "sha1", "sha256", "url"],
        help="Atomic attribute type approved for cache lookup, repeatable",
    )
    args = parser.parse_args()
    event_ids = [str(UUID(line.strip())) for line in args.event_list.read_text().splitlines() if line.strip()]
    if not event_ids or len(set(event_ids)) != len(event_ids):
        parser.error("Provide a non-empty list of unique event UUIDs")
    if args.output.exists() or args.output.is_symlink():
        parser.error("Choose a new output directory")

    # New files contain private intelligence. Grant the feed service access separately.
    os.umask(0o077)
    misp = PyMISP(os.environ["MISP_URL"], os.environ["MISP_KEY"], ssl=True, timeout=60)
    manifest = {}
    hash_count = 0

    with TemporaryDirectory(prefix=".archive-", dir=args.output.parent) as temp:
        staging = Path(temp)
        with (staging / "hashes.csv").open("w", newline="", encoding="utf-8") as index:
            writer = csv.writer(index)
            for event_id in event_ids:
                event = misp.get_event(event_id, pythonify=True)
                if not isinstance(event, MISPEvent) or event.uuid != event_id:
                    raise SystemExit(f"{event_id}: could not read the requested event")
                attributes = event_attributes(event)
                check_scope(event, str(args.organisation), args.before, attributes)
                # PyMISP's manifest includes exportable local tags by default.
                for record in (event, *attributes):
                    record.tags = [
                        tag for tag in record.tags if tag.get("local") not in (True, "1")
                    ]
                manifest.update(event.manifest)
                feed_event = event.to_feed(
                    valid_distributions=[0, 5],
                    with_distribution=True,
                    with_local_tags=False,
                    with_cryptographic_keys=False,
                )
                hashes = set()
                if event.get("disable_correlation") not in (True, "1"):
                    for attribute in attributes:
                        if (
                            attribute.type in args.index_type
                            and attribute.get("disable_correlation") not in (True, "1")
                        ):
                            hashes.update(attribute.hash_values("md5"))
                writer.writerows((value_hash, event_id) for value_hash in sorted(hashes))
                hash_count += len(hashes)
                (staging / f"{event_id}.json").write_text(
                    json.dumps(feed_event, ensure_ascii=False) + "\n", encoding="utf-8",
                )
        if not hash_count:
            raise SystemExit("The batch has no approved values for the lookup cache")
        (staging / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False) + "\n", encoding="utf-8")
        staging.rename(args.output)

    print(f"Wrote {len(manifest)} events and {hash_count} hash rows to {args.output}")


if __name__ == "__main__":
    main()
