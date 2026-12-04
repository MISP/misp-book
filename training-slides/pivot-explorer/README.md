# Pivot Explorer

This MISP 3.0 workshop follows the Portal triage exercise in
[Using the System](../../using-the-system/index.qmd#pivot-explorer). Allow
40–45 minutes for the deck and 15–20 minutes for the lab. Participants should
know events, attributes, and distribution.

[Classroom PDF](misp-pivot-explorer.pdf) · [Trainer PDF](misp-pivot-explorer-trainer.pdf) · [Shared slide build](../README.md)

## Prepare the lab

Use an isolated MISP 3.0 instance. Participants need permission to add and
modify their exercise event, run the enabled module, and save Analyst Data
graphs. Enable `extract_url_components` in [misp-modules](../../modules/index.qmd).
This module parses the URL string locally. You can teach the exercise from
the screenshots when a live instance or module is unavailable.

Create an unpublished event named **Pivot Explorer exercise - Portal triage**.
Choose **Your organisation only**. Add three **Network activity** attributes and
leave **For IDS** off.

| Type | Value |
|---|---|
| `url` | `https://portal.pivot-training.example/status` |
| `domain` | `mail.pivot-training.example` |
| `ip-dst` | `192.0.2.27` |

## Check the result

1. Narrow the Event elements pivot to the portal URL. Fetch it, check the
   Review table, and ingest it. Add the other two attributes. Filter for
   attribute type `url`, confirm that two nodes are hidden, and reset the filter.
2. Run the local parser on the URL. Confirm that one URL object is offered
   in Review. Ingest it, inspect the enrichment edge, and check the host
   `portal.pivot-training.example` and path `/status`.
3. Save **Portal triage - URL enrichment review** with **Your organisation
   only** and **Keep in the graph**. Reopen it and verify the source event
   and retained answer. Move the address node, save, and reopen to check the
   layout. The source event should still have its three original attributes
   and no objects.

The Portal triage screenshots come from the [checked MISP 3.0
walkthrough](../../assets/pivot-explorer-using-system-screenshots.json). The
slide about correlations uses the screenshot from the separate
[favicon exercise](../../pivoting/index.qmd#pivot-graph).
