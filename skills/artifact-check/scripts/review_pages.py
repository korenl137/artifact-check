#!/usr/bin/env python3
"""Check a findings file, draw numbered marks on page images and write the per-page Markdown.

Usage: python review_pages.py FINDINGS.json OUTDIR     (needs Pillow 10.1 or later)
       python review_pages.py --self-test

FINDINGS.json (image paths are relative to that file; range is the first and last page in scope):
{"range": [1, 104],
 "labels": {"high": "Fix first", "mid": "Should fix", "low": "Polish", "page": "Page {n}", "fix": "Fix", "none": "No problem found"},
 "pages": [{"n": 1, "title": "...", "image": "pages/1.png", "good": "",
            "issues": [{"severity": "high|mid|low", "type": "legibility", "where": "...", "what": "...", "fix": "...",
                        "boxes": [[x, y, w, h]]}]}]}
Boxes are fractions of the page (0 to 1), so they hold at any render size. labels and boxes are optional.
A page that was read and is fine needs "issues": []; leaving issues out is an error, because it means nobody read the page.
Writes OUTDIR/img/pNNN.jpg, OUTDIR/pages.md and OUTDIR/findings.json with an id ("page-number") on every issue.
Low issues and issues without boxes get a number in the text but no mark on the image.
Heading ids in pages.md use Pandoc syntax ({#p12}). Ids follow severity order, so a rerun after a change can renumber them.
"""
import json, os, sys, tempfile
from pathlib import Path

LABELS = {"high": "Fix first", "mid": "Should fix", "low": "Polish", "page": "Page {n}", "fix": "Fix", "none": "No problem found"}
COLORS = {"high": (0xC4, 0x1E, 0x3A), "mid": (0x00, 0x6D, 0x77)}
RANK = ("high", "mid", "low")


def problems(data):
    """Everything that would make the report wrong or incomplete."""
    out, pages, scope = [], data.get("pages") or [], data.get("range")
    if not (isinstance(scope, list) and len(scope) == 2 and all(isinstance(v, int) for v in scope) and 1 <= scope[0] <= scope[1]):
        return ['range must be [first page, last page]']
    ns = [p.get("n") for p in pages]
    want = list(range(scope[0], scope[1] + 1))
    if ns != want:
        out.append(f"pages must cover {scope[0]}..{scope[1]} in order; missing {[n for n in want if n not in ns]}, got {ns}")
    for p in pages:
        if not isinstance(p.get("issues"), list):
            out.append(f"page {p.get('n')}: issues must be a list, empty when the page was read and is fine")
            continue
        for i in p["issues"]:
            at = f"page {p.get('n')}: {str(i.get('what'))[:40]!r}"
            if i.get("severity") not in RANK:
                out.append(f"{at}: severity must be high, mid or low")
            out += [f"{at}: missing {k}" for k in ("type", "where", "what", "fix") if not str(i.get(k) or "").strip()]
            for b in i.get("boxes") or []:
                if len(b) != 4 or not all(isinstance(v, (int, float)) for v in b) or min(b) < 0 or b[2] <= 0 or b[3] <= 0 or b[0] + b[2] > 1.001 or b[1] + b[3] > 1.001:
                    out.append(f"{at}: box {b} is not inside the page (fractions x, y, w, h)")
    return out


def mark(src, issues, out, width=1280):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(src).convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    d, used, font = ImageDraw.Draw(im), [], ImageFont.load_default(24)
    for i in issues:
        if i["severity"] == "low" or not i.get("boxes"):
            continue
        c = COLORS[i["severity"]]
        px = [(x * im.width, y * im.height, w * im.width, h * im.height) for x, y, w, h in i["boxes"]]
        for x, y, w, h in px:
            d.rounded_rectangle((max(x - 5, 1), max(y - 4, 1), min(x + w + 5, im.width - 2), min(y + h + 4, im.height - 2)), 6, outline=c, width=4)
        cx, cy = max(16, px[0][0] - 5), max(16, px[0][1] - 4)
        while any(abs(cx - a) < 32 and abs(cy - b) < 32 for a, b in used):
            cx += 34
            if cx > im.width - 16:
                cx, cy = 16, cy + 34
        used.append((cx, cy))
        d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=c, outline="white", width=2)
        d.text((cx, cy), str(i["num"]), fill="white", font=font, anchor="mm")
    im.save(out, quality=80)


def build(src, out):
    src, out = Path(src), Path(out)
    data = json.loads(src.read_text(encoding="utf-8"))
    bad = problems(data)
    bad += [f"page {p.get('n')}: image not found: {p.get('image')}" for p in data.get("pages") or [] if not (src.parent / str(p.get("image"))).is_file()]
    if (out / "findings.json").resolve() == src.resolve():
        bad.append("OUTDIR would overwrite the input file")
    if bad:
        raise SystemExit("\n".join(bad))
    L = {**LABELS, **(data.get("labels") or {})}
    (out / "img").mkdir(parents=True, exist_ok=True)
    md, total = [], dict.fromkeys(RANK, 0)
    for p in data["pages"]:
        p["issues"] = sorted(p["issues"], key=lambda i: RANK.index(i["severity"]))
        for k, i in enumerate(p["issues"], 1):
            i["num"], i["id"] = k, f"{p['n']}-{k}"
            total[i["severity"]] += 1
        name = f"img/p{p['n']:03d}.jpg"
        mark(src.parent / p["image"], p["issues"], out / name)
        p["image"] = os.path.relpath(src.parent / p["image"], out)
        head = L["page"].format(n=p["n"])
        md += [f"### {head}. {p.get('title', '')} {{#p{p['n']}}}", "", f"![{head}]({name})", ""]
        for s in RANK:
            rows = [i for i in p["issues"] if i["severity"] == s]
            if rows:
                md += [f"**{L[s]} ({len(rows)})**", ""] + [f"- **{i['num']}.** ({i['where']}) {i['what']} **{L['fix']}:** {i['fix']}" for i in rows] + [""]
        if p.get("good") or not p["issues"]:
            md += [p.get("good") or L["none"], ""]
    (out / "pages.md").write_text("\n".join(md), encoding="utf-8")
    (out / "findings.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"pages {len(data['pages'])}, issues {sum(total.values())}: " + ", ".join(f"{k} {v}" for k, v in total.items()))
    return total


def self_test():
    from PIL import Image
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        Image.new("RGB", (400, 225), "white").save(t / "1.png")
        issue = {"type": "legibility", "where": "chart", "what": "axis text is small", "fix": "enlarge it"}
        ok = {"range": [1, 2], "pages": [{"n": 1, "title": "A", "image": "1.png", "issues": [{**issue, "severity": "low"}, {**issue, "severity": "high", "boxes": [[0, 0, 1, 1]]}]},
                        {"n": 2, "title": "B", "image": "1.png", "issues": []}]}
        (t / "f.json").write_text(json.dumps(ok))
        assert build(t / "f.json", t / "o") == {"high": 1, "mid": 0, "low": 1}
        text = (t / "o/pages.md").read_text()
        assert text.index("Fix first (1)") < text.index("Polish (1)") and "No problem found" in text
        assert (t / "o/img/p002.jpg").is_file()
        build(t / "o/findings.json", t / "o2")  # the output is a valid input
        one = lambda issues, scope=(1, 1): problems({"range": list(scope), "pages": [{"n": 1, "issues": issues}]})
        assert one([]) == [] and problems({"pages": [{"n": 1, "issues": []}]})
        assert "missing [2]" in one([], (1, 2))[0]  # an unread last page is reported
        assert one(None)
        assert one([{**issue, "severity": "high", "boxes": [[40, 50, 100, 20]]}])
        assert len(one([{**issue, "severity": "urgent", "fix": ""}])) == 2
    print("self-test passed")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif len(sys.argv) == 3:
        build(*sys.argv[1:])
    else:
        raise SystemExit(__doc__)
