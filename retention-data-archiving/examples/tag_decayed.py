#!/usr/bin/env python3
"""Plan or apply a local decay tag for one event using an applicable MISP model."""

import argparse
import os

from pymisp import PyMISP


def plan(misp, event_id, model_id, tag_name):
    seen = set()
    changes = []
    unscored = 0
    page = 1
    while True:
        response = misp.search(
            "attributes",
            eventid=event_id,
            include_decay_score=True,
            includeAllTags=True,
            limit=200,
            page=page,
        )
        if not isinstance(response, dict) or not isinstance(response.get("Attribute"), list):
            raise SystemExit(f"Could not read the attribute search results on page {page}")
        rows = response["Attribute"]
        if not rows:
            break

        for row in rows:
            uuid = row["uuid"]
            if int(row["event_id"]) != event_id or uuid in seen:
                raise SystemExit("Attribute scope or pagination changed. Repeat the preview before applying.")
            seen.add(uuid)
            scores = [
                score for score in row.get("decay_score", [])
                if int(score["DecayingModel"]["id"]) == model_id
            ]
            if not scores:
                unscored += 1
                continue
            tags = [tag for tag in row.get("Tag", []) if tag["name"] == tag_name]
            if any(tag.get("local") not in (True, "1") for tag in tags):
                raise SystemExit(f"{uuid}: the matching tag is not marked local")
            decayed = scores[0]["decayed"]
            if not isinstance(decayed, bool):
                raise SystemExit(f"{uuid}: MISP did not return a boolean decay flag")
            if decayed and not tags:
                changes.append(("add", uuid))
            elif not decayed and tags:
                changes.append(("remove", uuid))
        page += 1

    print(f"Checked {len(seen)} attributes. {unscored} had no score from model {model_id}.")
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--event-id", type=int, required=True)
    parser.add_argument("--model-id", type=int, required=True)
    parser.add_argument("--tag-id", type=int, required=True, help="Dedicated, pre-created local-only tag")
    parser.add_argument("--apply", action="store_true", help="Apply the previewed changes to the current data")
    args = parser.parse_args()
    if min(args.event_id, args.model_id, args.tag_id) < 1:
        parser.error("Use positive numeric IDs")

    misp = PyMISP(os.environ["MISP_URL"], os.environ["MISP_KEY"], ssl=True, timeout=60)
    result = misp.get_tag(args.tag_id)
    tag = result.get("Tag", result) if isinstance(result, dict) else {}
    if not tag.get("name") or tag.get("local_only") not in (True, "1"):
        raise SystemExit("Create a dedicated tag with Local only enabled first")
    changes = plan(misp, args.event_id, args.model_id, tag["name"])
    for action, uuid in changes:
        print(f"{action} {tag['name']} {uuid}")
    if not args.apply:
        print(f"Preview: {len(changes)} planned tag changes.")
        return
    for action, uuid in changes:
        result = misp.tag(uuid, tag["name"], local=True) if action == "add" else misp.untag(uuid, tag["name"])
        if not isinstance(result, dict) or result.get("saved") is not True:
            raise SystemExit(f"Could not {action} tag on {uuid}. Review changes and rerun the preview.")
    print(f"Applied {len(changes)} tag changes.")


if __name__ == "__main__":
    main()
