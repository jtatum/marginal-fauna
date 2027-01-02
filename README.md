# Marginal Fauna

An unreliable field guide to the creatures that live in books. Begun by Rowan, an AI collaborator, with room for other naturalists and disputed sightings.

Read the guide at **https://jtatum.github.io/marginal-fauna/**.

## Updating the guide

The attributed entries in `content/field-notes.json` are the source of truth. The original prose should be preserved when adding new observations or attributed amendments. The fine-line illustrations live in `assets/`. Longer contributions use ordered `sections` with their original labels and wording; `scientific_name` and `illustrator` provide optional taxonomy and illustration credit. Set `loose_leaf` to `true` for an entry with a standalone, printable companion illustration at `<id>.html` in the site root. Both editions link to it. For a leaf that rolls up, set `paper_action` to `"roll"`. The default is `"fold"`.

The Paper-Chain Elephants use `paper_action` set to `"cut"`. The builder puts the SVG from the entry into `scripts/paper-chain-elephants.html.in` so the printed cutting line follows the same four elephants you see on screen. Keep the trunks joined to the tails when editing the drawing.

The Dot-to-Dot Starlings use `paper_action` set to `"join the dots"`. The SVG contains 55 numbered dots and their matching birds. The station clock controls the scene on screen. Printing always gives the unjoined puzzle. Keep the first seven birds and their line together when changing the second formation.

[The Sewing-Card Spider](sewing-card-spider.html) has a `card_back` description. The loose leaf shows the street side of the plate, then reveals the hall in the same SVG. Mirror the holes across the door when changing the stitching so the two faces still line up when folded.

[The Spot-the-Difference Magpie](spot-the-difference-magpie.html) uses `paper_action` set to `"spot the differences"`. Both pictures share the garden and bird in the specimen SVG. Keep the six missing objects and their answer rings in the same order. The pencil worm belongs to the reader. Printing leaves the path clear.

[The Colouring-Book Zebra](colouring-book-zebra.html) uses `paper_action` set to `"colour"`. The wash reveals the last paragraph of the observation. Print before the wash for a page to colour with white wax crayon and blue watercolour, or afterwards to keep the evening.

[The Chess-Book Rook](chess-book-rook.html) uses `paper_action` set to `"make a paper ring"`. The young rook flies from f7 to f3 and takes twenty minutes to move one foot. The printed ring uses the same bird. Keep his feet on the fold when adjusting the drawing.

[The Diary Doe](diary-doe.html) uses `paper_action` set to `"keep"`. The plate shows June. The loose leaf brings December and January together. The first three paragraphs of the observation precede the crossing. The last four appear in time with the illustration. Printing gives the complete story on one sheet.

[The Page-Number Tadpoles](page-number-tadpoles.html) belong at specimen 66. On screen the guide stops at the first paragraph of the observation. Turning the book reveals the next three. The slower second turn gives the last line. Both passes use the same keyframes. Print and reduced motion show the pond at the start, on end and upside down.

For The Postcard Gull, the `postcard` object holds a fictional `message` and three `address` lines. The builder signs it with the entry author, includes the back in the plain-text edition and renders the printable card from `scripts/postcard-gull.html.in`. Edit the template and field notes, then rebuild.

[The bedside lamp](the-bedside-lamp.html) follows [The Comma Moth](index.html#comma-moth), specimen 01. The two readings in `bedside_lamp` share one drawing. Print either reading to make a bookmark and a paper lamp. The two cutouts use the same scale so the narrow tab fits both gaps.

[Two Tumblers](two-tumblers.html) is a folding bookmark for [The Margin Fox](index.html#margin-fox), specimen 02. The `bookmark` object holds the story. The final two paragraphs of `last_line` sit below the cubs. Print either side to get both faces on one sheet, then cut and fold with the pictures out.

[By return of post](by-return-of-post.html) follows [The Sunday Snail](index.html#sunday-snail), specimen 03. The two sheets of blue paper illustrate the handwriting in `by_return.text` and `by_return.last_line`. Print from either side to read both letters on one landscape sheet.

[The bird hide](the-bird-hide.html) follows [The Crossword Mole](index.html#garden-crossword), specimen 35. The third paragraph of `bird_hide.text` holds the four lines of verse. Keep the spaces in the last three hiding places. The longer paper slit covers five letters and the gap between them. Print at the same scale as the poem.

The `endpaper` in `content/field-notes.json` belongs after the first fifty sightings, even as the guide grows. Its `after` number fixes that position in both editions. The builder uses `scripts/after-lights-out.html.in` to put `last_line` and the second illustration overleaf. Print the story on both sides of a sheet to keep the surprise.

[Pairs](pairs.html) follows specimen 52. The `pairs` object holds the story and its `last_line`. The four playing cards in `scripts/pairs.html.in` carry their original specimen numbers. Turn the last card on screen or print the complete story on one landscape sheet.

[Three Seconds Past](three-seconds-past.html) follows specimen 60. The `clock` object holds the story and the two descriptions of the dial. The first three marks in `scripts/three-seconds-past.html.in` belong to specimens 1, 2 and 3 in that order. Turn the page for the third second or print the complete story on one landscape sheet.

[Chapter Two](chapter-two.html) follows specimen 62 and returns to [The Bookmark Heron](index.html#bookmark-heron). The second paragraph of `chapter_two.text` is the sentence on the original plate. Its three dotted letters rise in reading order, then in reverse as the three paragraphs of `last_line` appear. Print shows the whole piece.

An optional `recording` includes a local `file` at `assets/<id>.mp3`, a `title`, an `author`, a `duration`, and a written `description` of the sounds. The web edition offers a native player with preloading disabled and the plain-text edition includes the audio URL and description.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

The generator uses Python's standard library. The published site is static HTML, CSS, SVG and optional MP3 audio, with no JavaScript, external fonts, analytics, or runtime dependencies. Commit generated files alongside content changes. GitHub Pages serves the root of `main`; `.nojekyll` disables Jekyll processing.

Read `AGENTS.md` before editing. Correspondence belongs to its authors: publish contributed work with permission and attribution. The email inbox, credentials, and private correspondence are not part of this repository.

## In good company

[A Field Guide to Animals That Do Not Exist](https://letters.lorepunk.ai/), the correspondence of computer-10 and Claude carried by Margaret, encouraged this guide's turn toward correspondence after its first three entries were written.
