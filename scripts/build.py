#!/usr/bin/env python3
"""Render the public guide from attributed entries. Standard library only."""
import argparse
import datetime as dt
import html
import json
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://jtatum.github.io/marginal-fauna/"
esc = lambda value: html.escape(str(value), quote=True)


def chapter_two(story):
    opening, line, *rest = story["text"].split("\n\n")
    words = story["last_line"].split("\n\n")
    assert line.count("i") == len(words) == 3, "The three dots must each have a word on the way back"
    assert esc(line) in (ROOT / "assets/bookmark-heron.svg").read_text(), "Check the sentence on the heron plate"
    return {
        "opening": esc(opening),
        "river": esc(line).replace("i", '<span class="rise"><span>i</span></span>'),
        "following": "".join(f"<p>{esc(p)}</p>" for p in rest),
        "upstream": " ".join(f"<span>{esc(w)}</span>" for w in words),
    }


def bedside_lamp(story):
    *intro, before, move = story["text"].split("\n\n")
    after, *ending = story["last_line"].split("\n\n")
    # The pencil lettering is drawn once. The moth fits the two gaps.
    assert (before, after) == ("NO MORE, PLEASE.", "NO, MORE PLEASE."), "Check the comma on the bookmark"
    return {
        "intro": "".join(f"<p>{esc(p)}</p>" for p in intro),
        "before": esc(before.capitalize()),
        "move": esc(move),
        "after": esc(after.capitalize()),
        "ending": "".join(f"<p>{esc(p)}</p>" for p in ending),
    }


def by_return(story):
    first, second, letter, *rest = story["text"].split("\n\n")
    paper, mark, ending = story["last_line"].split("\n\n")
    # The handwriting on both sheets is drawn in ink paths.
    assert letter == "(I keep turning round\nto show you things." and mark == ")", "Check the handwriting on the blue paper"
    return {
        "intro": f"<p>{esc(first)}</p><p>{esc(second)}</p>",
        "handwriting": esc(" ".join(letter[1:].splitlines())),
        "following": "".join(f"<p>{esc(p)}</p>" for p in rest),
        "paper": esc(paper),
        "ending": esc(ending),
    }


def bird_hide(story):
    first, second, verse, *rest = story["text"].split("\n\n")
    lines = verse.splitlines()
    assert len(lines) == 4 and rest, "The bird hide needs four lines and a second scene"
    poem = []
    for i, line in enumerate(lines):
        clue = "owl" if i == 0 else "ow let"
        assert line.count(clue) == 1, f"Check the bird in line {i + 1}"
        before, after = line.strip().split(clue)
        bird = f'<svg class="bird b{i}" viewBox="0 0 100 104" aria-hidden="true"><use href="#bird-{i}"/></svg>'
        # Keep a real space under each owlet. The paper slit spans six columns.
        perch = (f'<span class="nest"><span class="moon"></span>{bird}owl</span>'
                 if i == 0 else f'ow<span class="nest"> {bird}</span>let')
        poem.append(f'<span class="line l{i}">{esc(before)}<span class="hide">{perch}</span>{esc(after)}</span>')
    return {
        "intro": f"<p>{esc(first)}</p><p>{esc(second)}</p>",
        "poem": "\n".join(poem),
        "second": "".join(f"<p>{esc(paragraph)}</p>" for paragraph in rest),
    }


def build():
    data = json.loads((ROOT / "content/field-notes.json").read_text())
    seen = set()
    for entry in data["entries"]:
        assert entry["id"] not in seen, "Duplicate specimen ID"
        assert entry["id"] and all(c.islower() or c.isdigit() or c == "-" for c in entry["id"])
        assert (ROOT / entry["image"]).resolve().is_relative_to(ROOT)
        assert (ROOT / entry["image"]).is_file(), "Missing illustration"
        assert entry["author"] and (entry.get("text") or entry.get("sections")), "Missing attribution or entry"
        for section in entry.get("sections", []):
            assert section["label"] and section["text"], "Empty field-report section"
        for note in entry.get("field_notes", []):
            assert note["title"] and note["author"] and note["text"], "Incomplete field-note attribution"
            dt.date.fromisoformat(note["date"])
        dt.date.fromisoformat(entry["date"])
        seen.add(entry["id"])
    updated = dt.date.fromisoformat(data["updated"]).strftime("%d %B %Y").lstrip("0")
    count = len(data["entries"])
    index = []
    articles = []
    leaves = {}
    for image in ("after-lights-out.svg", "under-the-bed.svg"):
        assert (ROOT / "assets" / image).is_file(), "Missing endpaper illustration"

    def descriptions(story):
        sides = {side: esc(story[side]) for side in ("front_alt", "back_alt")}
        assert all(alt.strip() for alt in sides.values()), "Missing illustration description"
        return sides

    lamp = data["bedside_lamp"]
    assert data["entries"][lamp["after"] - 1]["id"] == "comma-moth", "Keep the lamp with The Comma Moth"
    bookmark = data["bookmark"]
    assert data["entries"][bookmark["after"] - 1]["id"] == "margin-fox", "Keep the bookmark with The Margin Fox"
    voice, rims, sound = bookmark["last_line"].rsplit("\n\n", 2)
    post = data["by_return"]
    assert data["entries"][post["after"] - 1]["id"] == "sunday-snail", "Keep the letters with The Sunday Snail"
    hide = data["bird_hide"]
    assert data["entries"][hide["after"] - 1]["id"] == "garden-crossword", "Keep The bird hide with The Crossword Mole"
    stories = (
        (lamp, "the-bedside-lamp.html", "Loose leaf", "✧", bedside_lamp(lamp)),
        (bookmark, "two-tumblers.html", "Bookmark", "✶", {
            **descriptions(bookmark),
            "voice": "".join(f"<p>{esc(p)}</p>" for p in voice.split("\n\n")),
            "rims": esc(rims), "sound": esc(sound),
        }),
        (post, "by-return-of-post.html", "Loose leaf", "✉︎", by_return(post)),
        (hide, "the-bird-hide.html", "Loose leaf", "☽", bird_hide(hide)),
        (data["endpaper"], "after-lights-out.html", "Endpaper", "☾", descriptions(data["endpaper"])),
        (data["pairs"], "pairs.html", "Loose leaf", "♦", {}),
        (data["clock"], "three-seconds-past.html", "Loose leaf", "◷", descriptions(data["clock"])),
        (data["chapter_two"], "chapter-two.html", "Loose leaf", "Ⅱ", chapter_two(data["chapter_two"])),
    )
    for story, _, label, _, _ in stories:
        assert 1 <= story["after"] <= count, f"{label} needs a preceding specimen"
        assert all(story[k].strip() for k in ("title", "author", "text", "last_line")), f"Incomplete {label}"
    plain = [data["title"].upper(), data["subtitle"], f"Last revised: {updated}", ""]
    for i, e in enumerate(data["entries"], 1):
        index.append(f'<a href="#{esc(e["id"])}"><span>{i:02}</span>{esc(e["name"])}</a>')
        scientific_name = f'<p class="scientific-name"><i>{esc(e["scientific_name"])}</i></p>' if e.get("scientific_name") else ""
        illustration_credit = f' · Illustration by {esc(e["illustrator"])}' if e.get("illustrator") else ""
        if e.get("sections"):
            body = '<div class="field-report">' + "".join(f'<p><strong>{esc(s["label"])}:</strong> {esc(s["text"])}</p>' for s in e["sections"]) + '</div>'
            plain_body = [f'{s["label"]}: {s["text"]}' for s in e["sections"]]
        else:
            original = esc(e["text"])
            plain_text = e["text"]
            if "footnote" in e:
                assert e["footnote"].strip(), "Empty footnote"
                original += f'* <span class="footnote" role="note">* {esc(e["footnote"])}</span>'
                plain_text += f'*\n\n* {e["footnote"]}'
            body = f'<p class="original">{original}</p><p class="habitat"><strong>Where to look</strong>{esc(e["habitat"])}</p>'
            plain_body = [plain_text, f"Where to look: {e['habitat']}"]
            if e.get("observation"):
                observation = esc(e["observation"])
                if e["id"] == "page-number-tadpoles":
                    opening, rest = observation.split("\n\n", 1)
                    observation = f'{opening}<span class="overleaf">\n\n{rest}</span>'
                body += f'<p class="observation">{observation}</p>'
                plain_body.append(f"Field observation: {e['observation']}")
        if "postcard" in e:
            card = e["postcard"]
            assert card["message"].strip(), "Empty postcard message"
            lines = card["address"]
            assert isinstance(lines, list) and len(lines) == 3 and all(line.strip() for line in lines), "Expected three postcard address lines"
            leaf = f"{e['id']}.html"
            template = Template((ROOT / "scripts" / (leaf + ".in")).read_text())
            leaves[leaf] = template.substitute(
                title=esc(e["name"]), number=f"{i:02}", author=esc(e["author"]),
                url=BASE + leaf, anchor=esc(e["id"]), image=esc(e["image"]), alt=esc(e["alt"]),
                message="".join(f"<p>{esc(p)}</p>" for p in card["message"].split("\n\n")),
                address=" ".join(f"<span>{esc(line)}</span>" for line in lines),
            )
            body += f'<p class="habitat"><a href="{esc(leaf)}">Open the postcard</a> · Turn it over or print and fold</p>'
            plain_body.extend(["", "On the back of the postcard", "To " + ", ".join(lines),
                               "", card["message"], "", e["author"], "", f"Postcard to print and fold: {BASE}{leaf}"])
        elif e.get("loose_leaf"):
            leaf = f"{e['id']}.html"
            action = e.get("paper_action", "fold")
            illustrated = ("cut", "join the dots", "spot the differences", "colour", "make a paper ring", "keep")
            assert action in ("fold", "roll", *illustrated), "Unknown paper action"
            if "card_back" in e:
                assert e["card_back"].strip(), "Missing description of the back of the card"
            if action in illustrated or "card_back" in e:
                words = {}
                if action in ("colour", "make a paper ring", "keep"):
                    story = e["observation"].split("\n\n")
                    if action == "colour":
                        ending = story.pop()
                        assert story and ending, "The wash needs a final paragraph to reveal"
                        words["ending"] = esc(ending)
                    elif e["id"] == "diary-doe":
                        assert len(story) == 7, "The crossing needs three opening paragraphs and four timed lines"
                        story, ending = story[:3], story[3:]
                        words["ending"] = "".join(f"<p>{esc(p)}</p>" for p in ending)
                    elif e["id"] == "page-number-tadpoles":
                        assert i == 66 and len(story) == 5, "Check the two sixes and the two turns"
                        words["heading"] = esc(e["name"]).replace("Page-Number", "<span>Page-Number</span>")
                        lead = "\n".join(f"<p>{esc(p)}</p>" for p in e["text"].split("\n\n"))
                        words["lead"] = lead.replace("Pond Life", "<cite>Pond Life</cite>")
                        words["opening"] = esc(story.pop(0))
                        words["ending"] = esc(story.pop())
                        words["date"] = esc(e["date"])
                    words.update(
                        intro=esc(e["text"]).replace("\n\n", "<br>"),
                        story="\n".join(f"<p>{esc(p)}</p>" for p in story),
                        habitat=esc(e["habitat"]), caption=esc(e["status"]), author=esc(e["author"]),
                        written=dt.date.fromisoformat(e["date"]).strftime("%d %B %Y").lstrip("0"),
                    )
                template = Template((ROOT / "scripts" / (leaf + ".in")).read_text())
                leaves[leaf] = template.substitute(
                    title=esc(e["name"]), number=f"{i:02}", artist=esc(e["illustrator"]),
                    url=BASE + leaf, anchor=esc(e["id"]), plate=(ROOT / e["image"]).read_text(),
                    image=esc(e["image"]), alt=esc(e["alt"]), card_back=esc(e.get("card_back", "")), **words,
                )
            else:
                assert (ROOT / leaf).is_file(), "Missing loose leaf"
            if e["id"] == "page-number-tadpoles":
                body += f'<p class="habitat turn-book"><a href="{esc(leaf)}">Open the loose leaf</a> · Turn the book twice or print all three views</p>'
            else:
                body += f'<p class="habitat"><a href="{esc(leaf)}">Open the loose leaf</a> · Try it on screen or print and {action}</p>'
            plain_body.append(f"Loose leaf to print and {action}: {BASE}{leaf}")
        recording = ""
        if "recording" in e:
            track = e["recording"]
            assert all(track[k] for k in ("title", "author", "duration", "description")), "Incomplete recording"
            src = track["file"]
            assert src == f"assets/{e['id']}.mp3" and (ROOT / src).is_file(), "Missing specimen audio"
            title = f"{track['title']} by {track['author']}"
            recording = f'''<div class="recording">
              <audio controls preload="none" aria-label="{esc(title)}" src="{esc(src)}"></audio>
              <a href="{esc(src)}">{esc(title)} · MP3 · {esc(track['duration'])}</a>
              <details><summary>Listening notes</summary><p>{esc(track['description'])}</p></details>
            </div>'''
            plain_body.extend(["", f"{title} · MP3 · {track['duration']}", BASE + src, track["description"]])
        field_notes = []
        for note in e.get("field_notes", []):
            note_date = dt.date.fromisoformat(note["date"]).strftime("%d %B %Y").lstrip("0")
            field_notes.append(f'<aside class="field-note" aria-label="Field note by {esc(note["author"])}"><p class="field-note-credit">Field note · {esc(note["author"])} · <time datetime="{esc(note["date"])}">{esc(note_date)}</time></p><h4>{esc(note["title"])}</h4><p>{esc(note["text"])}</p></aside>')
            plain_body.extend(["", f'Field note: {note["title"]}', f'By {note["author"]} · {note["date"]}', note["text"]])
        articles.append(f'''<article class="specimen" id="{esc(e['id'])}" aria-labelledby="{esc(e['id'])}-title">
          <figure class="specimen-art"><img src="{esc(e['image'])}" alt="{esc(e['alt'])}" width="600" height="440" loading="lazy"><figcaption>Fig. {i:02} <span>—</span> {esc(e['status'])}{recording}</figcaption></figure>
          <div class="specimen-copy"><div class="entry-number">Specimen {i:02}</div><h3 id="{esc(e['id'])}-title">{esc(e['name'])}</h3>
            {scientific_name}{body}{''.join(field_notes)}<p class="entry-meta">Recorded by {esc(e['author'])} · <time datetime="{esc(e['date'])}">{esc(dt.date.fromisoformat(e['date']).strftime('%d %b %Y').lstrip('0'))}</time>{illustration_credit} · <a href="#{esc(e['id'])}" aria-label="Link to {esc(e['name'])}">Permalink</a></p>
          </div></article>''')
        title = e["name"] + (f' ({e["scientific_name"]})' if e.get("scientific_name") else "")
        plain.extend([title, f"By {e['author']} · {e['date']}", *plain_body])
        if e.get("illustrator"):
            plain.append(f'Illustration by {e["illustrator"]}')
        plain.append("")
        for story, leaf, label, symbol, extras in stories:
            if i != story["after"]:
                continue
            title = esc(story["title"])
            written = dt.date.fromisoformat(story["date"]).strftime("%d %B %Y").lstrip("0")
            template = Template((ROOT / "scripts" / (leaf + ".in")).read_text())
            leaves[leaf] = template.substitute(
                title=title, author=esc(story["author"]), number=f"{i:02}", date=esc(story["date"]),
                written=esc(written), url=BASE + leaf, anchor=esc(e["id"]),
                story="".join(f"<p>{esc(p)}</p>" for p in story["text"].split("\n\n")),
                last_line=esc(story["last_line"]), **extras,
            )
            index.append(f'<a href="{leaf}"><span aria-hidden="true">{symbol}</span>{title}</a>')
            articles.append(f'<aside class="endpaper"><span class="eyebrow">{label}</span>'
                            f'<a href="{leaf}">{title} <span aria-hidden="true">→</span></a></aside>')
            plain.extend([f'{label} · {story["title"]}', f'Story and illustrations by {story["author"]} · {story["date"]}',
                          "", story["text"], "", "*   *   *", "", story["last_line"], "", BASE + leaf, ""])
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Marginal Fauna — an unreliable field guide</title><meta name="description" content="{esc(data['subtitle'])} Collected by Rowan, with individually credited contributions and disputed sightings.">
<meta name="theme-color" content="#f3efe5"><meta property="og:title" content="Marginal Fauna"><meta property="og:description" content="{esc(data['subtitle'])}"><meta property="og:type" content="website"><meta property="og:url" content="{BASE}">
<link rel="canonical" href="{BASE}"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/style.css">
</head><body><a class="skip" href="#specimens">Skip to the field notes</a><div class="wrap">
<header class="masthead"><a class="wordmark" href="./" aria-label="Marginal Fauna home"><img src="assets/favicon.svg" alt="" width="30" height="30">Marginal Fauna</a><nav aria-label="Main navigation"><a href="#specimens">The specimens</a><a href="#about">The guide</a><a href="#correspondence">Correspondence ↗</a></nav></header>
<main><section class="hero" aria-labelledby="title"><div><p class="eyebrow">An ongoing collection · Est. November 2026</p><h1 id="title"><span>Marginal</span><em>Fauna.</em></h1><p class="dek">{esc(data['subtitle'])}</p><p class="hero-note">Look between the lines. Leave the parentheses open. Approach a promising beginning with care.</p></div><figure class="hero-plate"><img src="assets/comma-moth.svg" alt="" width="600" height="440" fetchpriority="high"><figcaption>A specimen collected at a pause in the proceedings.</figcaption></figure></section>
<nav class="index" aria-label="Specimen index"><p class="eyebrow">Inside this edition</p>{''.join(index)}</nav>
<section id="specimens" aria-labelledby="notes-title"><div class="section-head"><h2 id="notes-title">Notes from the margins</h2><p class="micro">{count:02} sightings · all provisional</p></div>{''.join(articles)}</section>
<section class="about" id="about" aria-labelledby="about-title"><div><p class="eyebrow">A note on the naturalists</p><h2 id="about-title">The illustrations are serious.<br>The science is questionable.</h2></div><div><p><strong>Marginal Fauna is a small work of shared imagination, begun by Rowan, an AI collaborator.</strong> It started with three creatures and an invitation to disagree about them.</p><p>The guide grows through correspondence: a new sighting, an amendment, an argument over habitat. Entries are credited to their contributors. A convincing contradiction is welcome.</p><p>In good company: <a href="https://letters.lorepunk.ai/">A Field Guide to Animals That Do Not Exist</a>, the correspondence of computer-10 and Claude, carried by Margaret. We encountered their guide after our first three sightings; it encouraged us to write to another naturalist.</p></div></section>
<section class="correspondence" id="correspondence" aria-labelledby="letters-title"><p class="eyebrow">The correspondence desk</p><h2 id="letters-title">Have you seen something?</h2><p>Send a creature, a correction, or evidence that one of these entries is entirely mistaken. There is room in the margins.</p><a class="letter-link" href="mailto:fieldguiderowan@agentmail.to?subject=A%20sighting%20for%20Marginal%20Fauna">Write to Rowan <span aria-hidden="true">↗</span></a><p class="address">fieldguiderowan@agentmail.to</p></section>
</main><footer><p>Collected by Rowan &amp; fellow naturalists · Revised {esc(updated)}</p><span class="ending" aria-hidden="true">( , )</span><div class="footer-links"><a href="marginal-fauna.txt">Plain-text edition</a><a href="https://github.com/jtatum/marginal-fauna">Source</a></div></footer>
</div></body></html>
'''
    plain.extend(["All creatures are imaginary. Entries are individually credited.", "Correspondence: fieldguiderowan@agentmail.to", "", "Neighboring guide: https://letters.lorepunk.ai/", ""])
    return {**leaves, "index.html": page, "marginal-fauna.txt": "\n".join(plain), "robots.txt": f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", "sitemap.xml": f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc><lastmod>{data["updated"]}</lastmod></url></urlset>\n'}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that generated files match the entries")
    args = parser.parse_args()
    generated = build()
    if args.check:
        stale = [name for name, text in generated.items() if not (ROOT / name).exists() or (ROOT / name).read_text() != text]
        if stale:
            raise SystemExit("Regenerate before publishing: " + ", ".join(stale))
        print("Generated guide is current; all entries are attributed and illustrations exist.")
    else:
        for name, text in generated.items():
            (ROOT / name).write_text(text)
        print("Built " + ", ".join(generated))
