# API Advanced

This MISP 3.0 workshop covers authenticated requests, reading OpenAPI, event and
attribute search, export policies, paging, checkpoints, data writes, PyMISP,
MispQL, values and workspace research, and operational verification. Allow
85–95 minutes for the deck and 30–40 minutes for the lab. For an offline session,
use the screenshots, JSON fixtures and failure scenarios.

[Classroom PDF](misp-api-advanced.pdf) · [Trainer PDF](misp-api-advanced-trainer.pdf) · [Shared slide build](../README.md)

## Read the contract

Open **API → OpenAPI** in your instance or download `/doc/openapi.yaml` from
its base URL. Use `GET /servers/getVersion` to identify the running version.
The public reference serves **2.5**. Its core event and attribute operations
carry over to MISP 3.0. Check the installed reference and
role for new endpoints, flags, and effective permissions.

[Public OpenAPI reference](https://www.misp-project.org/openapi/) · [Reviewed 3.0 YAML at 8fb1d907](https://github.com/MISP/MISP/blob/8fb1d9072e937f85d9435931daa84103a6002e47/app/webroot/doc/openapi.yaml) · [Automation API in the MISP Book](https://www.circl.lu/doc/misp/automation/)

## Prepare the lab

Use a disposable MISP 3.0 instance. Prepare a writer that can create and edit
its own events, a read-only key for that account or a reader in the same
organisation, and a reader in another organisation. Enable Analyst Data and
collection permissions for the optional 3.0 exercises. Use a fresh lab per
group, or scope each search to the event created by your group below. Use
only the fictional `.example` domains. Keep them unpublished and out of any
operational detection or sharing path.

From this directory, open Bash with curl, jq and Python 3 installed. Load the
helper and use the read-only key first. For a private CA, set `CURL_CA_BUNDLE`
and, for the Python example, `REQUESTS_CA_BUNDLE` to its PEM bundle.

```bash
cd examples
umask 077
set -o pipefail
source ./misp-api.sh
export MISP_URL='https://misp.training.example'
read -r -s -p 'Read-only lab key: ' READER_KEY
printf '\n'
export MISP_KEY="$READER_KEY"
misp_api GET /servers/getVersion |
  jq -e '{version, pymisp_recommended_version, collection_sync}'
```

Keep the key out of shell tracing, URL parameters, recordings and saved request
files. The helper sends the raw key in the `Authorization` header and uses
bounded timeouts. Review any HTTP error locally and check the response shape
before processing data.

## Lab A · Baseline and scope

Find `POST /attributes/restSearch` in OpenAPI. Follow
`RestSearchAttributesRequest` and `AttributesRestSearchResponse` and identify
the JSON result for this format. Run the exact search before the fixture
exists. On a fresh lab, the response should contain an empty array.

```bash
misp_api POST /attributes/restSearch --data-binary @attribute-search.json |
  jq -e '.response.Attribute | arrays | map({uuid, event_uuid, type})'
```

After Lab B, set `MISP_KEY` back to the reader key and compare this request
with the included PyMISP script. Install a PyMISP version appropriate for your
instance in a virtual environment using the server recommendation as a
starting point. PyMISP 3.0.0 was used for this exercise. The same core search
also returned typed results with PyMISP 2.5.34.4.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'pymisp==3.0.0'
MISP_KEY="$READER_KEY" python pymisp_read.py
```

Compare the UUID and type with the curl result. This script returns one page,
as intentionally requested. In a shared lab the first visible matching row
may belong to another exercise event, so compare on an isolated instance.

## Lab B · One private write, three visibility checks

Before the exercise, enable the [SEWF taxonomy and its tags](https://www.circl.lu/doc/misp/taxonomy/#sewf-exercises) on the isolated instance.
Give the writer permission to attach global tags and keep synchronization off.
Check the saved event for `sewf:scope="exercise-only"` and `sewf:handover="hold"` after each write.
Use the same tags on manually created workshop events.

Read the writer key. Allocate the event UUID before sending the request.
Keep the UUID if the response is lost, and verify state before another write.

```bash
read -r -s -p 'Writer lab key: ' WRITER_KEY
printf '\n'
export MISP_KEY="$WRITER_KEY"
EVENT_UUID=$(python3 -c 'from uuid import uuid4; print(uuid4())')

jq --arg uuid "$EVENT_UUID" '.Event.uuid = $uuid' create-event.json |
  misp_api POST /events/add --data-binary @- |
  jq -e --arg uuid "$EVENT_UUID" '.Event | select(.uuid == $uuid) |
      {uuid, info, distribution, published}'

EVENT_ID=$(misp_api GET "/events/view/$EVENT_UUID" | jq -er '.Event.id')
ATTRIBUTE_UUID=$(misp_api POST "/attributes/add/$EVENT_UUID" \
  --data-binary @add-attribute.json | jq -er '.Attribute.uuid')
```

Check that the event has distribution **0**, is unpublished, and belongs to
the writer's organisation. The attribute inherits the event's distribution
and has `to_ids` off. Use the event's local ID only for the event filter on
this instance. Keep the UUIDs for portable identity.

Change the description using an explicit payload. The ordinary edit can omit
the old timestamp. Confirm the saved event, including its new description,
distribution, publication state and existing attribute.

```bash
jq -n --arg uuid "$EVENT_UUID" \
  '{Event: {uuid: $uuid, info: "API Advanced workshop: reviewed"}}' > edit.json
misp_api POST "/events/edit/$EVENT_UUID" --data-binary @edit.json |
  jq -er '.Event.uuid'
misp_api GET "/events/view/$EVENT_UUID" |
  jq -e '.Event | {uuid, info, distribution, published, Attribute:
      [.Attribute[] | {uuid, type, value, to_ids}]}'
```

Run the same known-event search as the reader and as the other organisation's
reader. Expect a match for the first and no match for the second. With the
same-organisation read-only key, repeat the edit request against the lab fixture.
Expect the request to be denied. Switch back to the writer after testing.

```bash
jq --arg id "$EVENT_ID" '.eventid = $id' attribute-search.json > scoped-search.json
MISP_KEY="$READER_KEY" misp_api POST /attributes/restSearch \
  --data-binary @scoped-search.json | jq -e '.response.Attribute | arrays'
MISP_KEY="$READER_KEY" misp_api POST "/events/edit/$EVENT_UUID" \
  --data-binary @edit.json
```

Use the published/IDS detection policy with the same event scope. Expect no
values in the file. The contextual observation should remain visible to the
same-organisation reader.

```bash
jq --arg id "$EVENT_ID" '.eventid = $id' detection-export.json |
  MISP_KEY="$READER_KEY" MISP_ACCEPT=text/plain misp_api POST /attributes/restSearch \
    --data-binary @- --output training-detection.txt
```

### Optional · Value, Analyst Note and private collection

On 3.0, fetch the value summary and use the returned address. For comparison,
the attribute UUID targets one specific occurrence. A private note attached
to the value records context that applies across occurrences the caller can see.

```bash
VALUE_SHA256=$(misp_api GET /values/view --get \
  --data-urlencode 'value=api-workshop.example' | jq -er '.Value.sha256')
misp_api POST "/analystData/add/Note/$VALUE_SHA256/AttributeValue" \
  --data-binary @value-note.json
```

Record the returned note UUID and verify the target and distribution. For a
collection exercise, create an organisation-only research collection and
submit the value to it.

```bash
COLLECTION_UUID=$(misp_api POST /collections/add --data-binary \
  '{"Collection":{"name":"API Advanced workshop: private research","type":"research","distribution":0}}' |
  jq -er '.Collection.uuid')
misp_api POST "/collection_elements/addItems/$COLLECTION_UUID" \
  --data-binary '{"items":[{"type":"Value","value":"api-workshop.example"}]}'
misp_api GET "/collections/view/$COLLECTION_UUID"
```

Review the saved item and audience. A member can store value text that any
reader of the collection can see. Check this distinction before sharing
collections with real data. [Values and research data](https://www.circl.lu/doc/misp/automation/#api-value-targets) · [Collections](https://www.circl.lu/doc/misp/collections/)

## Lab C · Page and simulate recovery

Add one or two distinct reserved domains to the same event. Keep the
distribution and IDS settings from the first fixture. Use the scoped search,
change `value` to `"%.example"`, set `order` to `"Attribute.id ASC"`, and
keep the page limit at one. Use the same fixed modification window for all
pages and request successive pages until the plain JSON query returns an empty
array. Record how many distinct UUIDs arrived and confirm against the event.
Check the first and last pages by hand before wrapping the request in a loop.

Simulate a downstream failure before committing the checkpoint. Replay the
full window with overlap, upsert by UUID and save the checkpoint only after
the full batch succeeds. Discuss how the integration will handle an expiry,
soft deletion, hard deletion, or change in audience. Do not copy the JSON
completion rule unchanged into a filtered detection exporter.

Use the upstream [bounded Python example](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/a.7-rest-API/examples/search_attributes.py)
as a companion for plain JSON traversal. It accepts a limited set of filters
and uses the upstream `MISP_API_KEY` environment variable.

## Clean up

Review the UUID and title of each exercise record. Remove the exercise
collection and value note if created, then the private event, using the
appropriate ownership and deletion permissions in the lab UI. Confirm the
fixtures no longer appear in normal searches. Remove generated response
files, unset the local key variables and retire the lab keys.

## Sources

The workshop adapts the upstream [REST API course](https://github.com/MISP/misp-training/tree/b93884a7e2cefbeebdee0521e19638bca6962ed2/a.7-rest-API)
and [PyMISP course](https://github.com/MISP/misp-training/tree/b93884a7e2cefbeebdee0521e19638bca6962ed2/a.2-pymisp),
including their notebook, Postman and paging exercises. Slides reuse the
MISP 3.0 screenshots from the [Automation chapter](../../automation/index.qmd).
The attribute search screenshot shows the bundled OpenAPI page from the same
3.0 snapshot linked above, captured at 1440 × 690 on an isolated instance.
The [PyMISP](../../pymisp/index.qmd) and [MispQL](../../mispql/index.qmd) chapters
cover additional client examples and 3.0 capabilities.
