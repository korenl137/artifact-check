# Page-by-page review

Read every page, report where each problem is and how to fix it, and correct from that list when asked.
The report changes nothing in the artifact.

**Short artifact** (about 10 pages or fewer): give the findings in the reply, without a findings file, the script or a report file, unless the user asks for a file or marked pages.
**Longer artifact**: use the findings file and the script below, because a list kept only in the conversation loses pages and cannot be tracked through corrections.

## Read

Render the final file with the program its audience will use, one image per page, and open every image at full size; a contact sheet hides small text.
Judge each page by how it will be used, such as read from the back of a room or looked up later.
Besides overlap, clipping and alignment, look for what is easy to miss:

- Text inside screenshots, figures and video stills. Its effective size is the source size times shown width divided by source width; without the source, call the size an estimate.
- One color with several meanings, or emphasis on the bad example instead of the point to take away.
- A title, picture or number that contradicts the text beside it, and what a first-time reader would wrongly conclude.
- Numbering, terms and words such as "above" or "next page" that no longer hold.
- Names, accounts, private data, or statements about people who will be present.

## Record

Give each finding a location that quotes the page, the effect on the reader, a concrete fix and a severity:

- **high**: the reader will misread the page or cannot read its key point.
- **mid**: worth fixing before use.
- **low**: polish.

Return to the page for each high finding and try to refute it.
Say which problems your own earlier edits introduced.

For a longer artifact, save findings after each batch of pages in the JSON form described at the top of [review_pages.py](../scripts/review_pages.py), then run it by its full path with a Python that has Pillow 10.1 or later:

```bash
python scripts/review_pages.py findings.json out
```

It rejects missing pages and incomplete findings, marks the page images, and writes `pages.md` and an id for each finding.
Look at several marked pages, because a valid box can still point at the wrong place.
Do not rerun it after delivering the report, because ids can change.
Without Python or Pillow, write the same list without marks.

## Report

Use this order, because most readers stop early; leave out parts that are empty:

1. The criteria, the overall result and the number of findings by severity.
2. What to fix first.
3. Problems that repeat across pages, with their pages.
4. Decisions only the user can make, with your recommendation.
5. What was estimated or not checked.
6. For a longer artifact, every page in order from `pages.md`, in one file with the images that the user can open.

If the user asked only for a report, say that the artifact is unchanged and offer the corrections by severity.
Otherwise correct the high and mid findings.

## Correct from the findings

Correct the severities the user chose, shared causes first, and move or remove pages last with a map from old to new page numbers.
Check each finding on a new render, then read the changed pages for problems the corrections caused, such as a cut line, a wrong direction word, or a lost caveat or number.
Report each finding as fixed, partly fixed or skipped with the reason.
