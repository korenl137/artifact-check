---
name: artifact-check
description: >-
  Checks and fixes a user-facing artifact against the original request and applicable
  instructions, then verifies the changes and reports the outcome; or reviews it page by
  page and reports each problem with its location and fix. Use for
  "check this deliverable", "verify it matches the request and fix it",
  "read every slide and report what is wrong", "list the problems in this PDF page by page",
  "fix the findings from that review", or
  equivalent artifact review and refinement requests. Formats are open; code correctness review alone
  belongs to the existing code review workflow.
metadata:
  version: "0.4.0"
---

# Artifact Check

Treat invocation as a request to inspect and fix the artifact, then report the result.
Do not stop at a list of issues when corrections are possible within the authorized scope.
The exception is a request that asks only for a report or list of problems, or says not to change the artifact: then report the problems and leave the artifact unchanged.
"Check" or "review" without that limit still means correct.

An artifact is a deliverable the user directly reads, views, interacts with or uses.
Documents, slides, images, tables and webpages are examples, not a supported-format whitelist.
For an interactive artifact, implementation changes may be needed to correct its visible behavior.
Code correctness or architecture review alone uses the appropriate existing workflow.

## Tools

Use the available reader, renderer, viewer or execution tool appropriate to the artifact.
Use relevant format-specific skills for inspection and editing when available; their files are not dependencies of this skill.
Inspect the actual deliverable, including rendered appearance or interactions where relevant.
If a required modality or tool is unavailable, do the supported checks and name the remaining inspection or correction blocker.
Source text, a generation prompt or an earlier success claim does not prove the rendered result is correct.

## Select the target and criteria

Use the artifact the user identifies; otherwise use the unambiguous artifact just created or edited in the current conversation.
Inspect accessible conversation context and artifact locations before asking the user to repeat them.
If several targets remain plausible, ask which one rather than reviewing everything.

Recover the original request, later accepted changes and applicable instructions.
Look for the standard the artifact is meant to follow, such as a design system, template or style guide, in the request, the conversation, project documents and the artifact itself.
Read its rules in full at their source, and apply it only when the artifact was meant to follow it.
Compare measurable rules, such as font sizes, colors and spacing, with the values in the file as well as the rendered output.
Treat a departure as a defect unless the user or project accepted that specific departure; approval of the draft as a whole is not acceptance.
Ask once only when it is unclear which standard applies, or whether one does, and the answer would change the corrections; if none applies, continue without one.
A standard adds to the original request and intended use and replaces neither; check all three.
Turn these criteria into a short internal checklist focused on content, presentation and intended use.
Respect the approved direction and preserve unrelated user work.
Distinguish a requirement failure or usability problem from an optional taste preference.
Do not invent requirements or reopen settled design choices.

## Review page by page

Read [Page-by-page review](references/page-review.md) when the user asks for a report of problems, asks to go through every page, or asks to correct the findings of such a report.
It covers reading and recording every page, the report, and correcting from the findings, and for longer artifacts it uses a bundled script that marks the pages.
The target, criteria, current-agent default and authorization limits in this file still apply; keeping the earlier state and the before-and-after comparison apply when you correct.

## Inspect, correct and recheck

Use the current agent for the review by default.
Inspect the target against the checklist and fix supported problems within the requested artifact scope.
Before the first visible correction, keep the pre-correction state: a copy of the file or a render of the affected regions.
Use the appropriate editing tool rather than giving the user instructions to make the correction themselves.
An independent reviewer is optional when the user requests one; invocation alone does not request extra agents.

Recheck the changed content and any affected appearance or interaction, using the actual output where accessible.
If a focused recheck reveals a remaining defect from the correction, resolve it when practical.
Stop when the requested requirements and relevant use checks are satisfied, or when a concrete blocker prevents further progress.
Do not keep redesigning, expanding scope or repeating broad reviews for marginal polish.

The request authorizes artifact corrections, not additional publication, sending, deployment,
destructive replacement, or separately cost-incurring operations outside existing authorization.
Ask only when such an operation is needed or an unresolved choice would change the intended direction.
Continue independent permitted corrections while a separate decision is pending.

## Compare before and after

When a correction changed what the user sees, make a before-and-after comparison from the kept state and the rechecked output if the user asks for it or the changes are too many to describe in the report; otherwise list each change in the report.
Show each changed region before and after at the same scale and render settings, with one line per change naming the defect and the correction.
Deliver it in a form the user can open, such as a side-by-side image or page beside the artifact.
Making the comparison does not authorize publishing or sending it; follow the existing authorization for the artifact.
Skip the comparison when no visible correction was made, and say so.

## Report

Name the criteria used in the first line, including any standard found and where, or that none applied.
Then briefly state what was corrected, what was actually checked, and any unresolved issue or verification limit.
Point to the before-and-after comparison when one was made.
Link the updated artifact when applicable.
If no correction was needed, say which relevant checks passed rather than inventing improvements.
Keep optional redesign ideas separate from defects, and omit them when they do not help the user.
