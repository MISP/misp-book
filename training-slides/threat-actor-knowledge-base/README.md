# Managing a Threat Actor Knowledge Base

Allow 60–65 minutes for this MISP 3.0 workshop. The trainer edition pairs each slide with presenter notes. Teach from the screenshots and the review exercise below, or use an isolated MISP 3.0 instance. The names, reports and URLs in the exercise are fictional. The excerpt text below stands in for the referenced reports.

## Prepare the exercise

1. Ask a Galaxy editor to open **Data models → Galaxies → Threat Actor**, choose **Add cluster**, and create the parent below. Select **Your organisation only** and leave it unpublished.
2. Open **Cedar Lantern** and select **Fork**. Name the fork **Cedar Lantern - Local Research**. Keep the parent reference, add the local review reference and select **Your organisation only**. Save the draft and record both UUIDs and the parent revision. Use the local value and the stored UUID to double-check which record you are editing.
3. Edit the parent after creating the fork. Retain the original reference, add the new reference and include **Paper Quay** as a proposed synonym in this fictional parent. Capture the updated parent revision.
4. Give the analyst and reviewer the evidence below. They should compare the parent and fork, agree which new elements to adopt and record their decision before applying it.

| Record | Entry or evidence for this exercise |
| --- | --- |
| Parent | **Cedar Lantern**, source **Fictional Training Bulletin**. The base report labels a set of cases as Cedar Lantern and describes the evidence used to group them. Add `https://research.example/cedar-lantern/base` as a `refs` element. |
| Local fork | The local team reviewed how the source grouped these cases and records the scope and limits of its assessment. Add `https://research.example/cedar-lantern/local-review` as a second `refs` element. |
| Parent update | `https://research.example/cedar-lantern/update` is an original follow-up that clarifies the documented cases with supporting observations. A separate analyst claims **Paper Quay** is a synonym. The claim rests on a shared hostname and contains no evidence that the infrastructure was under the same control. |
| Case observation | An organisation-only MISP event called **Training case: Cedar Lantern review** holds the domain `checkin.cedar-lantern.example`. The initial case observation alone offers insufficient evidence to attach an actor. |

## Run the review

In the MISP 3.0 development build used for the screenshots (`40b5a0dca`), **Update this cluster** on the fork immediately advances the recorded parent revision without opening the comparison. To review first, open `/galaxy_clusters/updateCluster/<fork-id>` directly in the browser with a GET request. Use the fork's ID from its view URL. Clear the proposed elements you want to exclude, then select **Update** in the comparison. Choose this workflow on the affected build before clicking the shortcut.

Record the editor and reviewer, the fork UUID, prior and proposed parent revisions, the change accepted or deferred, the reason and the target audience. Decide what new evidence could change the decision.

- Accept the supported reference. Defer the synonym until evidence links the two identities. Record a provisional case hypothesis in Analyst Data if the context warrants it.
- Reopen the fork after applying the selected update. Confirm its UUID, parent revision and unpublished status. Check that the local review reference remains and **Paper Quay** is absent.
- For the optional attachment demonstration, give learners an independent case assessment for **Cedar Lantern**. In the fictional assessment, two response teams corroborate a distinctive set of case artifacts and their observation windows. Limit the attachment to that case and record why the evidence supports it. The Paper Quay claim remains open. Have an authorized publisher publish the approved organization-only fork in the isolated lab. On the event, open **Context → Galaxy → Edit Galaxy Clusters**. Select the fork, move it to **Local Clusters** with **Make it local**, and save. Verify the exact cluster and the local scope. Leave the event unpublished.
- For the maintenance discussion, decide who monitors the next parent revision and what happens if its source withdraws a reference or changes permitted use. Review those changes explicitly, including any affected case assessments or attachments.

Use the [Galaxies chapter](https://www.circl.lu/doc/misp/galaxy/) for field definitions and the [misp-galaxy contribution guide](https://github.com/MISP/misp-galaxy/blob/main/CONTRIBUTE.md) for public contributions.
