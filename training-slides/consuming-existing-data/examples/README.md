# Consuming existing data workshop

Use these fictional inputs on an isolated instance running stable MISP 3.0.
You can teach from the slide screenshots if the classroom has no instance. A live API exercise
needs Bash, cURL, jq, and a user authorized to create and modify their organization's
events. The feed and workflow demonstrations use a site administrator.

Before the exercise, enable the [SEWF taxonomy and its tags](https://www.circl.lu/doc/misp/taxonomy/#sewf-exercises) on the isolated instance.
Give the writer permission to attach global tags and keep synchronization off.
Check the saved event for `sewf:scope="exercise-only"` and `sewf:handover="hold"` after each write.
Use the same tags on manually created workshop events.

## Manual entry and pasted text

1. Create an unpublished event called **Intake workshop: manual observations**.
   Choose **Your organisation only**.
2. In **Attributes → Add attribute**, set type **domain**, category **Network activity**,
   and value **manual-intake.example**. Add a comment identifying the fictional
   source, inherit distribution, and turn **For IDS** off.
3. Choose **Import → Freetext Import**. Paste [indicators.txt](indicators.txt)
   and run the importer. If it reports that **TLDs as known by IANA** is
   missing, have a site administrator open **Data models → Filters & Lists →
   Warninglists** and choose **Update Warninglists**, then retry the import.
   Review the proposed domain and IPv4 address. Confirm their records belong in
   this event, inherit distribution, and turn **IDS**
   off. If **Suggested objects** appears, leave **Import as object** unchecked.
   Choose **Create attributes** to save both as standalone attributes.
4. Inspect the event. Expect three attributes with no detection flags. Record
   the source and uncertainty in an event report or in the relevant attribute
   comment. The names and addresses are reserved for use in examples.

For an input with structure, compare the native MISP JSON and enabled module
options in **Import**. Inspect the selected module's required input and preview
the conversion before saving. For the input-to-output mapping, compare
[Populating an event](https://www.circl.lu/doc/misp/using-the-system/#populating-an-event-with-data)
and [Import, export and workflows](https://www.circl.lu/doc/misp/modules/#modules-misp-exchange).

## Create, add and verify with cURL

From this examples directory, set the instance URL without a trailing slash and
load the training user's API key. Use the instance's trusted certificate chain.
The UTC date and event title in [event.json](event.json) are fictional.

```bash
export MISP_URL='https://misp.training.example'
read -rsp 'MISP API key: ' MISP_KEY
printf '\n'
```

Save or run the following in a Bash session. The first request creates a fresh
event for this run. Keep its returned UUID to resume after a partial run.

```bash
set -euo pipefail

misp() {
  curl --silent --show-error --fail-with-body \
    --header "Authorization: ${MISP_KEY:?Set MISP_KEY}" \
    --header 'Accept: application/json' \
    --header 'Content-Type: application/json' "$@"
}

event_uuid=$(
  misp --data-binary @event.json "$MISP_URL/events/add" |
    jq -er '.Event.uuid | select(type == "string" and length > 0)'
)

attribute_uuid=$(
  misp --data-binary @attribute.json \
    "$MISP_URL/attributes/add/$event_uuid" |
    jq -er '.Attribute.uuid | select(type == "string" and length > 0)'
)

printf 'Event %s\nAttribute %s\n' "$event_uuid" "$attribute_uuid"
misp "$MISP_URL/events/view/$event_uuid" |
  jq -e --arg uuid "$attribute_uuid" '
    .Event |
    select((.distribution | tonumber) == 0 and
           (.published == false or .published == 0 or .published == "0")) |
    .Attribute[] |
    select(.uuid == $uuid and .value == "api-intake.example" and
           (.distribution | tonumber) == 5 and
           (.to_ids == false or .to_ids == 0 or .to_ids == "0")) |
    {uuid, type, value, distribution, to_ids}
  '
```

Expected result is the UUID of an unpublished, organization-only event and
its domain attribute with inherited distribution and **For IDS** off. After a
timeout or partial response, inspect the saved event before repeating a write.
For recurring intake, map a stable source identifier to MISP UUIDs, reconcile
ambiguous responses, and update reviewed records rather than recreating the
event every time. See [REST event management](https://www.circl.lu/doc/misp/automation/#api-event-management).

## Pilot a feed and a peer pull

1. Serve [indicators.csv](indicators.csv) from an approved training source
   reachable by MISP. For a local feed installation, use a server-side path
   allowed by instance policy.
2. Register a **CSV** feed with comma delimiter and value column **1**. Choose
   organization-only destination distribution, disable **Auto publish**,
   enable **Override IDS flag**, and keep **Delta merge** off. Leave **Enabled**
   and **Lookup visible** off. Turn on **Caching enabled** for the first check.
3. Preview the source, then use **Cache feed** from the row menu. In **Search
   Feed Caches**, look up **feed-intake.example**. A feed hit is expected before
   any event is fetched. Check that the source has created no event.
4. Enable ingestion for this training feed and fetch it once. Inspect the job,
   event count, two parsed values, publication and IDS flags. If you are teaching
   a fixed event, confirm the target and compare a second fetch for stable
   results before scheduling it. In the verified pilot, the CSV parser classified
   the reserved name as a filename and the address as an IP destination. Check
   the inferred types before reusing the imported data.
5. For a MISP peer, use a separate pilot with an approved test event. Confirm
   the connection, remote audience, and saved pull rules. Test the rules before
   pulling, compare the source and destination UUIDs, then check the next run
   and job result in **Scheduled Tasks** if you schedule a pull.

See [Managing Feeds](https://www.circl.lu/doc/misp/managing-feeds/) and
[First Synchronization](https://www.circl.lu/doc/misp/first-synchronization/).

## Rehearse a workflow policy on a disabled trigger

Use **Administration → Workflows → Triggers**. Confirm that **Event Before
Save** is disabled on the training instance. Set up a small graph with
**Event Before Save → IF :: Generic**. Set the hash path to
**Event.distribution**, operator **Equals**, and value **0**. Connect
**else** to **Stop execution**, leaving **then** open. This models a
private intake policy for the isolated exercise.

Use **Test module** on the IF node with **{"Event":{"distribution":"0"}}** and
then substitute **"3"**. Inspect what happens with **{"Event":{}}** as well.
Confirm the expected branches and inspect the actual trigger's input before
using this condition in an enabled graph. The fixture models organization-only
intake. An instance-wide hook can affect other ingestion routes and must be
scoped and tested separately before any rollout.

Save the graph and confirm the trigger remains disabled. **Test module** runs
the selected node, so use the logic node for this exercise. Schedules decide
when a task runs, and workflows react to a trigger or an ad-hoc invocation.
See the [Workflows chapter](https://www.circl.lu/doc/misp/workflows/).
