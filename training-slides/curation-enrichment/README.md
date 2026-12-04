# Curation and Enrichment

Allow 60–65 minutes for this MISP 3.0 workshop. The trainer edition pairs the slides with timings and presenter notes. Teach from the screenshots, or prepare the fictional exercise on an isolated instance with Overmind and the local URL Components Extractor module enabled.

## Prepare the scenario

Create two unpublished events with **Your organisation only** distribution. Use the same fictional ticket reference, **NB-021**, on both. Leave **For IDS** off for every attribute.

| Event | Type | Value | Source context |
|---|---|---|---|
| Northbridge invoice review - Original ticket | url | https://billing.northbridge.example/invoice | Original helpdesk observation. Use 24 November 2026, 09:10–09:16 UTC for the observation window. |
| Northbridge invoice review - Original ticket | domain | billing.northbridge.example | Hostname quoted in the same ticket. |
| Northbridge invoice review - Original ticket | domain | example.org | Quoted documentation link. Enable the **List of RFC 6761 Special-Use Domain Names** for the exercise. |
| Northbridge invoice review - Forwarded ticket | url | https://billing.northbridge.example/invoice | Forwarded copy of NB-021. Use the same reported observation window as the original. |

## Run the review

1. Compare both URL occurrences in Value Intelligence. Ask for the originating source and one way to find independent evidence.
2. Review the warninglist match for **example.org**. Keep the link as context and leave its detection flag off.
3. Run **extract_url_components** against the URL. Ask learners to compare the original string with the returned host and path. The parser needs no request to the destination.
4. Ask each pair to write a handover Note with a decision, a limitation and a next check. Keep both events unpublished. Discuss what would justify allowing a detection consumer to use the value.
5. Present a hypothetical withdrawal by the source. Ask pairs what they would remove from a detection export, who to inform and how to verify the change.

Use the [Curation and Enrichment chapter](https://www.circl.lu/doc/misp/curation-enrichment/) for the full walkthrough.
