# Page-by-page review

A page-by-page review reads every page, slide or screen of an artifact and reports where each problem is and how to fix it.
Use it when the user asks for a report of problems, asks to go through every page, or asks to correct the findings of such a report.
It has two parts: the report, which changes nothing in the artifact, and the corrections, which follow unless the user asked only for the report.

## Contents

- [Prepare the pages](#prepare-the-pages)
- [Read every page](#read-every-page)
- [Record findings](#record-findings)
- [Merge and check](#merge-and-check)
- [Write the report](#write-the-report)
- [Correct from the findings](#correct-from-the-findings)

## Prepare the pages

Render the final file with the program its audience will use, one image per page, and note the file name and version reviewed.
Another renderer can move text or replace fonts, so name the renderer when it is not the intended one.
If someone may have the file open or may have edited it, compare it with the version you know before going on.

Settle what the reader must be able to do with a page: read it from the back of a room, follow along, or look something up later.
That decides which problems matter.

## Read every page

Open every page image at full size.
A contact sheet shows rhythm and consistency but hides small text, so it does not replace opening the page.
On each page, check these:

- **Legibility**: text size on the page, including text inside screenshots, figures and video stills; contrast; line breaks that leave one word alone.
- **Collision**: overlap, clipping, marks cut at an edge, content touching logos or footers.
- **Color**: whether one color keeps one meaning across pages, and whether emphasis falls on what the reader should take away rather than on the bad example.
- **Layout**: alignment, grouping, table rows that run together, start heights that jump between pages, large empty areas.
- **Meaning**: whether the title matches the content, whether a picture contradicts the text beside it, and what a first-time reader would wrongly conclude.
- **Sequence**: numbering, terms and references such as "above", "left" or "next page".
- **Exposure**: names, accounts, private data, or statements about people who will be present.

The effective size of text in a scaled picture is its source size multiplied by the shown width divided by the source width.
Compute it when the source is available; otherwise mark the size as an estimate.

## Record findings

Give each finding a severity, a type, a location the reader can recognize, what is wrong for the reader, and a concrete fix.
Quote the words on the page in the location, so the finding stays findable after pages move.

- **high**: the reader will misread the page or cannot read its key point.
- **mid**: worth fixing before use.
- **low**: polish.

Record pages without a problem too, so that a missing page is visible as an omission.
Save the findings after each batch of pages, so that a long review survives an interruption.
Store them as JSON in the form described at the top of [review_pages.py](../scripts/review_pages.py).
Structured findings let the same list drive the report, the corrections and the recheck.

## Merge and check

Read the findings against each other before reporting:

- Keep a repeated problem on each page, and add one cross-page item to the report that lists the ids it covers.
- Return to the page for each high finding and try to refute it; correct or drop the weak ones.
- Check any statement about facts against the source, and any size or position against the file.
- Separate problems that your own earlier edits introduced, and say so.

When the user requested independent readers, divide the pages among them and give them the audience and the rules but not your findings.
Then merge the results yourself.

Run the script by its full path, with a Python that has Pillow 10.1 or later:

```bash
python scripts/review_pages.py findings.json out
```

It rejects pages missing from the stated range, incomplete findings and boxes outside the page, draws numbered marks on the page images, writes `pages.md`, and gives each finding an id.
Look at several marked pages, because a valid box can still point at the wrong place.
Low findings and findings without a box get no mark on the image, so say that in the report.
Ids are final once the report is delivered: record later statuses beside them instead of running the script again.
Without Python or Pillow, write the same sections by hand and describe locations in words.

## Write the report

Follow the user's format and language; otherwise make one file with the page images that the user can open and search.
`pages.md` is only a part of it: convert it and embed the images, or deliver the image folder with it, and check that the page links work.
Put the parts in this order, because most readers stop early:

1. The criteria used, one sentence with the overall result, and the number of findings by severity.
2. The pages to fix first, each with the problem and the fix, linked to its page.
3. Cross-page problems with their pages.
4. Decisions only the user can make, each with options and your recommendation.
5. What was checked, what was estimated and what was not checked, such as video playback, the real room or cited facts.
6. The pages in order, from `pages.md`.

When the user asked only for a report, leave the artifact unchanged, say so, and offer the corrections by severity so the user can choose the scope.
Otherwise go on to the corrections for the high and mid findings.

## Correct from the findings

Work from the ids and return a status for each one in scope: fixed, partly fixed, or skipped with the reason.
The suggested fix is a suggestion; solve the problem it names.

1. Save the corrected artifact under a new name when the reviewed file may be open elsewhere, and keep the earlier version.
2. Correct shared causes first, such as a style, template or color rule, then single pages.
3. Move, add or remove pages last, and keep a map from old to new page numbers so the ids still resolve.
4. Render again and check each id on the new page image. A fixer's note is a claim, not evidence.
5. Read the changed pages for new problems. Corrections often create their own: a crop that cuts a line, a direction word that is no longer true, a caveat that was lost.
6. Compare text and notes with the earlier version for changed numbers, quotations and hedges.

Report the counts by status, the items left and why, and anything the corrections added that the user should confirm.
