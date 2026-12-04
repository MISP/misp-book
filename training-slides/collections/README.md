# Collections and Workspaces

Allow 50–55 minutes for the deck and another 15–20 minutes for a live exercise.
Participants should know events, attributes, and distribution. The screenshots
also support a tabletop exercise.

[Classroom PDF](misp-collections.pdf) · [Trainer PDF](misp-collections-trainer.pdf) · [Shared slide build](../README.md)

## Prepare the Harbourview exercise

Use an isolated MISP 3.0 instance in the light theme. Learners need permission
to create and modify their own data. Keep exercise records unpublished and
choose **Your organisation only**. Add the following fictional records.

| Event | Type | Value |
|---|---|---|
| Harbourview DNS triage - Helpdesk report | domain | `dns-relay.harbourview.example` |
| Harbourview DNS triage - Network observations | domain | `dns-relay.harbourview.example` |
| Harbourview DNS triage - Network observations | url | `https://dns-relay.harbourview.example/status` |

Keep **For IDS** off for all three attributes. Introduce
`followup.harbourview.example` as a lead from a fictional ticket. Leave it
without an attribute until learners create the follow-up event. Enable
`extract_url_components` in misp-modules to demonstrate local enrichment.

## Check the result

1. Ask learners to show the two event references, the selected URL occurrence,
   and each member's reason. The second domain occurrence stays in its source
   event unless learners choose to add it separately.
2. Open the saved handover graph. Ask learners which changes were saved to the
   collection and which were saved to the graph.
3. Convert the ticket lead before retaining the parser output. Check that the
   new event is unpublished, has organization-only distribution, and contains
   one domain with **For IDS** off. Check that the collection now references the
   new occurrence.
4. Review the parser answer on the graph. Retain the standalone object and
   verify its host, path and module provenance.
5. For a partner handover, have learners decide what would go into a separate
   shared collection. Check the recipient's access to the collection, the
   referenced records and the graph. Use the screenshot for publication review.

The [investigation walkthrough](../../collections/index.qmd#workspace-investigation)
follows the same fixture. The deck reuses the chapter's screenshots. The
[capture manifest](../../assets/workspace-investigation-screenshots.json)
records their branch revision and capture details.
