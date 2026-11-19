# How the Meditations Greek–English PDF was made

Date: 2026-11-18. Work: Marcus Aurelius, *Meditations* (`tlg0562.tlg001`).
Output: a portrait PDF laid out as two-page spreads, Greek on the left page and
English (George Long, 1862) on the right, a word list after each chapter, and
Long's notes after each book. The title page has a border, the year of the build
and a greyscale picture of the Munich bust of Marcus Aurelius.

This file records the method so it can be repeated for another work. Nothing in
the build pipeline, the databases, or `aligned/` was changed. All scripts run
from `venv/` in this folder and open the DB read-only.

## 1. Inputs

| Input | Where | Notes |
|---|---|---|
| Greek text | `data-prep/perseus_texts_full.db`, table `text_lines` | Not in the sample DB. Lines start with `[chapter.section]` markers; lines without a marker continue the previous chapter. The DB lines drop the punctuation where a line ends (question marks, raised dots, full stops), so the vocab PDF prints the Greek from the Perseus source below and uses the DB only for the words. |
| Greek text as printed (vocab PDF) | `data-sources/canonical-greekLit/data/tlg0562/tlg001/tlg0562.tlg001.perseus-grc2.xml`, read only | All text of each chapter, `<add>` and `<del>` included, as in the DB. The build stops if a chapter's words differ from the DB's (they are identical in all 486 chapters). |
| Per-word lemma, gloss, POS | same DB, `translation_segments` where `translator LIKE 'Interlinear%'` | One segment per Greek line. Cells: `| form |` / `| **gloss** |` / `| lemma morph ~ POS deprel head pos |`. The first tokens of a marked line are the citation numbers (`1`, `???`, `?`); drop them. |
| English translation, aligned to Greek | `aligned/<work>.perseus-eng80.xml` | Each `<p>` is preceded by `<milestone n="book.chapter.section"/>` giving the Greek reference. Notes are `<note>` elements: empty ones are markers, ones with text are bodies, often a few paragraphs after their marker. |
| Names (entity marks) | `aligned/<work>.perseus-eng80.html` | `<span class="ent-name">` in both columns; glossary column pairs Greek and English names as `<b>Greek</b>: english`. |
| Dictionaries | same DB, `dictionary_entries` (`language='greek'`, sources `wiktionary`, `lsj`) | Used for the little-word filter and the dictionary matching (section 5). |

**`aligned/` is read-only.** Copy files out first and pass only the copy to
scripts. One `aligned/` file was overwritten by a stale script during this work
(restored with `git restore`). The copies used for the Meditations are kept in
`data/meditations/aligned/` (taken from `aligned/` at commit `c0e23b7`, its
last change). To make copies for another work, from the project root:

```bash
D=parallel_text_pdf/data/<work_name>/aligned
mkdir -p $D
git show HEAD:aligned/<work>.perseus-eng80.xml  > $D/<work>.perseus-eng80.xml
git show HEAD:aligned/<work>.perseus-eng80.html > $D/<work>.perseus-eng80.html
```

Do not use the stored `start_line`/`end_line` of the English translation
segments in the DB for alignment: for this work they did not match the Greek
chapters (Book 1 covered only 43 of 119 lines). The aligned XML is correct.

## 2. Environment

A venv in this folder, not the project venv. `venv/` is git-ignored;
`requirements.txt` pins the versions used. From the project root:

```bash
python3 -m venv parallel_text_pdf/venv
parallel_text_pdf/venv/bin/pip install -r parallel_text_pdf/requirements.txt
```

- `reportlab` builds the PDF; `pypdfium2` renders pages to PNG for checking.
- Font: `/System/Library/Fonts/Supplemental/Times New Roman*.ttf` covers all polytonic Greek in the text (checked with fontTools). Georgia does not.
- Normalise all Greek to NFC before drawing. The DB stores some lemmas decomposed (NFD), and ReportLab draws combining accents in the wrong place.
- pyaegean's model is cached in `~/.cache/pyaegean` (about 200 MB). Call `aegean.greek.use_neural_pipeline()` before `analyze_sentences`. See `PYAEGEAN_EVALUATION.md`.

## 3. Page layout

- Portrait Letter, as two-page spreads. Page 1 (title) is a right-hand page on its own; then each spread is an even page (Greek) and an odd page (English). The PDF sets `PageLayout /TwoPageRight`, so viewers open it as spreads.
- The layout is computed in spread coordinates (x from 0 to twice the page width); `Doc` records each spread and sends every drawing call to the left or right page by its x position.
- Margins: the text area is the same on every page, as if inside a box 0.5 in from the top, bottom and outside edges and 0.75 in from the inside (bound) edge: the right edge of even pages, the left edge of odd pages. Only the title page draws that box as a border (line width 0.75). For print on demand: Amazon KDP's minimum inside margin is 0.625 in for 301–500 pages and 0.75 in for 501–700 pages (KDP help, "Set Trim Size, Bleed, and Margins", checked 2026-11-19), and a border counts as content.
- Title page: Greek and English titles, the picture, the year of the build (`datetime.date.today().year`), then the credit lines: the Greek edition (Leopold, Teubner 1908), the Perseus digital text and its licence (CC BY-SA 4.0, with link) and that its punctuation was corrected in four places; Long (1862, public domain); the word matching by Claude; and the photograph (bust, photographer, public domain, greyscale); then "Arranged by Dan Meany, <build year>." and the edition's licence, CC BY-SA 4.0 with link. The edition is CC BY-SA 4.0 because the Greek text is adapted (four punctuation corrections) from a CC BY-SA 4.0 source and ShareAlike applies; Long and the photograph are public domain and add no conditions. The picture is printed 2 in wide, scaled by the build to 300 dpi (600 × 939 px). Long credit lines are wrapped and centred.
- Page number and running header are centred over the text area of each page; the header is the one in force when the spread started.
- Book heading: on the Greek page the book number in Greek alphabetic numerals as written in the 2nd century AD: Α Β Γ Δ Ε Ϝ Ζ Η Θ Ι ΙΑ ΙΒ, with digamma (Ϝ) for 6 and a line over the letters, drawn by the build (ReportLab misplaces combining marks). Not the later forms: no keraia (ʹ) and no stigma (Ϛ), which are Byzantine and modern. "Book N" on the English page. This is a layout choice: the Perseus text has no book headings, the sources checked (2026-11-19) do not say how the manuscripts head the books, and it is not known that Marcus numbered them (the twelve-book division is first attested in the Suda, 10th century). The running header stays in English on both pages.
- Text width is the full page width inside the margins. Greek 13 pt, English 12.5 pt (line spacing 16), word list 10.5 pt (12.5), notes 11.5 pt (14.5). These are 2 pt larger than the first version. 335 pages.
- One row per Greek chapter; Greek and English start at the same height on facing pages, and the chapter heading is printed above both. If a chapter runs past the page, both continue on the next spread. Heading is `book.chapter.section` (or a range, e.g. `1.7.1–3`); the `[n.n]` markers are removed from the Greek.
- Greek of a chapter is one paragraph (the DB's short line breaks are joined).
- Word list: after each chapter, in four columns across the spread (two under the Greek, two under the English), balanced, an entry never split. (Earlier versions were landscape with a middle word column, then landscape with the list across the page; the middle column was too crowded.)
- Notes after each book: heading on the left page, then the notes flow down the left page and on down the right page. A note taller than a page (7.75) continues on the next page.
- Long's notes: listed after each book as `chapter [letter] text`. Each note body is attached to the most recent unmatched marker with the same letter at or before it (127 of 127 matched here). Markers with no body are not shown.
- Some note bodies in the aligned XML are written as an empty `<note n="X"/>` followed by the note text, not inside the element (Meditations 1.16, 7.45: 8 notes). The loader treats an empty note as a body when it follows a space (a marker is attached to a word), has text after it, and only notes follow it in the paragraph. Without this the note text appears in the English column.
- Long's cross-references in the English, e.g. `(vi. 28)` or `(Epictetus, iii. 24, 87)`, are moved to the notes: the text gets `[1]`, `[2]`, ... (numbered per chapter, so they differ from Long's lettered notes) and the notes list `11.18 [1] ii. 1; ix. 39; v. 16; iii. 4`. Notes within a chapter are listed in the order of their markers. 53 references in the Meditations.
- Gutenberg `_italic_` underscores removed for display.

## 4. Names in bold

From the HTML `ent-name` marks, per chapter, in both columns and in notes.
The marks are automatic and include many non-names (Παρὰ, καὶ, Consider,
Remember). Keep a marked word only if:

1. it is capitalised, and
2. its exact lowercase form never occurs in that column of the work, and
3. if it starts a sentence, it also occurs capitalised mid-sentence somewhere.

Names that only ever start a sentence are rescued through the glossary pairs
(Greek name ↔ English name in the same row). Bold only the word, not attached
punctuation or note markers. Names are not listed in the word column.

## 5. The word column

### 5a. Which words are listed

Per chapter, in reading order, each lemma once:

- Lemma: pyaegean's lemma when it is resolved, a real LSJ/Wiktionary headword,
  and either (a) the interlinear data had none, or (b) it came from
  `neural_lookup` and differs from the old lemma by more than accents/case.
  Otherwise the interlinear lemma. (pyaegean's `neural_edit` lemmas were often
  invented: πᾶς → ἐντός; and τίς → τις on accent-only changes.)
- A dictionary entry that only points to another word (`οὐκ` → "οὐ, used before
  a vowel…") is followed once.
- Little words left out: usual POS (from either pyaegean or the interlinear
  tagger) in DET, CCONJ, SCONJ, PRON, ADP, PART, INTJ, NUM; the lemma εἰμί; and
  adverbs among the 50 most frequent lemmas (οὐ, μή, οὕτως). Using either tagger
  matters: they disagree on πᾶς, τε, γε, ἕκαστος.
- Names left out.

For the Meditations: 29,290 tokens → 15,959 little words, 229 names,
11,263 listed entries.

### 5b. Matching to Long's English — AI pass (used)

Dictionary matching (5c) reached only 43% coverage and about 86% accuracy on
long chapters, so the final PDF uses an AI alignment.

1. Export per chapter: Greek text, Long's text, numbered word list
   (`n`, `form`, `lemma`). The numbering must be the same list the PDF build
   uses, so answers map back by number.
2. Pilot: 12 chapters (484 words), including short, long and known-hard ones.
   One agent. Judge every answer by reading; compare with dictionary matches.
3. Full run: remaining chapters split into batches of about 500 words
   (22 batches), one general-purpose agent per batch, run in parallel, same
   prompt (below). Each agent writes `out_NN.json` as
   `{"chapter": {"n": "english" | null}}`.
4. Mechanical checks on every answer, independent of the agents:
   - must occur verbatim in that chapter's Long text, on word boundaries;
   - drop answers under 2 letters or over 6 words;
   - compare with dictionary matches; read a sample of disagreements.
5. Rebuild the PDF from the merged JSON. Title page says the words were matched
   to Long's English by Claude.

Prompt essentials (keep these if reusing):

- Answer must be copied exactly from Long's text for that chapter; anything not
  found verbatim is discarded.
- Shortest span that carries the Greek word's meaning; a phrase (up to ~5
  words) only when Long renders one Greek word with a phrase.
- Include a negation only when it belongs to the Greek word itself (privative
  ἀ- compounds).
- `null` when Long has no separable counterpart. "A blank is much better than a
  wrong answer."
- Trust the form in context over the machine lemma.
- Agents verify their own answers verbatim before finishing; no other files.

Results for the Meditations:

| | Value |
|---|---|
| Words answered | 10,799 of 11,263 (96%) |
| Blank | 453 (+11 dropped by the size check) |
| Not verbatim | 0 |
| Agreement with dictionary matching | 4,406 agree, 384 disagree, 6,009 AI only |
| Judged accuracy | pilot: all but ~2 of ~280 read; full run: 39 of 40 sampled AI-only answers |
| Cost | about 1.9M tokens: 22 agents × ~80k, plus pilot ~88k; ~1.5 min per agent |

Typical weak spots: free paraphrase (Long rewrites a clause), corrupt Greek,
quotations from poets. Agents usually leave these blank.

### 5c. Dictionary matching (not used in the final PDF, kept as a cross-check)

For each listed word: candidate meanings from Wiktionary, the interlinear
gloss, the deponent (-ομαι) form for verbs, and, for words not in any
dictionary, a known part of a compound (prefix + known word, or known first
part + linking vowel). Then, per chapter:

- a one-word meaning must equal one Long word (not a function word); a 2–3-word
  meaning must appear as the same phrase in Long;
- English normalised by inflection only (-s, -ed, -ing, -est/-eth, archaic
  hast/dost/wilt), not a full stemmer ("natural" ≠ "nature");
- Long word must be at a similar relative position in the chapter (±0.25);
- best-first one-to-one assignment across the chapter.

Lessons: matching on any word inside a long LSJ entry, or on a word left after
stripping stopwords from a phrase ("no longer" → "longer"), causes most errors.
Sample-based accuracy estimates on short chapters overstated quality; check
long chapters separately.

## 6. Checks done each round

- Render sample pages to PNG with pypdfium2 and look at them (caught: portrait
  canvas with landscape layout; misplaced accents; pages of word list only).
- Random samples of entries judged by reading the Greek against Long.
- Counts printed by the build: listed, matched, blank, little words, names.

## 7. Files in this folder

| Path | Purpose |
|---|---|
| `scripts/run_pyaegean.py` | pyaegean over all interlinear tokens (85 s for the Meditations) |
| `scripts/meditations_vocab_v2.py` | build with dictionary matching; also writes `<out>.chapters.json`, the AI input |
| `scripts/meditations_vocab_ai.py` | final build from the AI alignment |
| `scripts/meditations_readable.py` | two-column portrait version without the word column |
| `scripts/check_ai_pilot.py` | pilot checker: verbatim test, coverage, comparison with dictionary matches |
| `data/meditations/pyaegean_meditations.json` | pyaegean output used by the builds |
| `data/meditations/chapters_export.json` | per-chapter Greek, Long, numbered word list, dictionary matches |
| `data/meditations/ai_pilot/` | pilot input, agent output, dictionary matches |
| `data/meditations/ai_full/` | agent inputs (`batch_NN.json`) and outputs (`out_NN.json`) |
| `data/meditations/ai_alignment_final.json` | merged, checked alignment used for the PDF |
| `data/meditations/aligned/` | copies of the two `aligned/` files the builds read |
| `requirements.txt` | package versions for `venv/` |
| `data/meditations/corrections.json` | proofreading corrections applied by the build (section 9) |
| `data/meditations/proofread/` | proofreading agents' inputs (`batch_NN.json`) and outputs (`out_NN.json`) |
| `data/meditations/images/marcus_aurelius_glyptothek_munich.jpg` | title-page picture (see below) |
| `output/` | built PDFs; logs and side files are git-ignored |

Title-page picture: bust of Marcus Aurelius, Glyptothek, Munich (Commons
category "Bust of Marcus Aurelius (Glyptothek Munich 569)"). Downloaded
2026-11-19 from
<https://upload.wikimedia.org/wikipedia/commons/3/3f/Marcus_Aurelius_Glyptothek_Munich.jpg>
(Commons page `File:Marcus_Aurelius_Glyptothek_Munich.jpg`), 1909 × 2987 px.
Photograph by User:Bibi Saint-Pol, 2007-02-08, own work. Licence on the Commons
page: "I, the copyright holder of this work, release this work into the public
domain. This applies worldwide." (with the usual clause granting use without
conditions where that is not possible). No attribution is required; the title
page names the bust and the photographer anyway. The build converts it to
greyscale and scales it; the file is the original download.

The scripts are written for the Meditations (`WORK = "tlg0562.tlg001"` and
titles are set inside them); change those for another work. They were developed
step by step and are not tidy, but they are the exact code that produced the PDF.

The scripts take paths as arguments. From the project root:

```bash
P=parallel_text_pdf
VENV=$P/venv
ALIGNED=$P/data/meditations/aligned
$VENV/bin/python3 -I $P/scripts/meditations_vocab_ai.py \
  data-prep/perseus_texts_full.db \
  $ALIGNED/tlg0562.tlg001.perseus-eng80.xml \
  $ALIGNED/tlg0562.tlg001.perseus-eng80.html \
  $P/output/Meditations_Vocab_AI.pdf \
  $P/data/meditations/pyaegean_meditations.json \
  $P/data/meditations/ai_alignment_final.json \
  $P/data/meditations/images/marcus_aurelius_glyptothek_munich.jpg \
  $P/data/meditations/corrections.json \
  data-sources/canonical-greekLit/data/tlg0562/tlg001/tlg0562.tlg001.perseus-grc2.xml
```

The seventh argument is the title-page picture. The eighth is the
proofreading corrections (section 9). The ninth is the Perseus Greek source,
used for the printed Greek (section 1).

Write the PDFs to `output/` in this folder. The build also writes a few side
files next to the PDF (`.vocab.tsv`, `.chapters.json`, `.names.txt`,
`.lemma_changes.tsv`). `.gitignore` ignores the logs and side files; the PDFs
can be committed.

The two-column version takes the first four arguments only:

```bash
$VENV/bin/python3 -I $P/scripts/meditations_readable.py \
  data-prep/perseus_texts_full.db \
  $ALIGNED/tlg0562.tlg001.perseus-eng80.xml \
  $ALIGNED/tlg0562.tlg001.perseus-eng80.html \
  $P/output/Meditations_Greek_English.pdf
```

## 8. Doing another work

1. Confirm the work is in the full (or extended) DB and has an
   `aligned/<work>.perseus-eng80.xml`; check its milestone scheme
   (`book.chapter.section` here) and how notes are encoded.
2. Copy the aligned XML/HTML to `data/<work_name>/aligned/` with `git show` (section 1).
3. Run pyaegean over the interlinear tokens.
4. Build once with dictionary matching to produce the chapter export.
5. Pilot the AI pass on ~12 chapters, judge it, then decide on the full run.
   Estimate cost first: about 80k tokens per 500 listed words.
6. Merge, run the mechanical checks, sample-judge, rebuild, render pages.

## 9. Proofreading (2026-11-19)

Scope: text the build generates, Long's English, the Greek, and every word-list
entry.

- **Word list:** all 10,799 entries read by 10 general-purpose agents, about
  1,000–1,140 entries each, about 100–120k tokens each. Each agent got the
  chapter's Greek, Long's English and the numbered pairs, and flagged only
  wrong or misleading pairs, with a replacement copied verbatim from Long or
  null. Inputs and outputs: `data/meditations/proofread/`. 7 flags; each was
  judged by reading. 5 were accepted, plus 1.15 ἀνέκπληκτον, which has the same
  problem as 8.7. The other 2 (3.11 ἀεὶ, 4.4 πηγῆς) were kept: the word occurs
  twice in the chapter and the list shows it once, so Long's word is still the
  right meaning.
- **Long's English:** pattern checks (Gutenberg marks, dashes, brackets,
  spacing) and a spelling check against `/usr/share/dict/words`. Five typos are
  in the source text: they are in both the aligned XML and the DB's George Long
  segments. All five corrections agree with another copy of Long's translation,
  the MIT Internet Classics Archive text
  (<https://classics.mit.edu/Antoninus/meditations.mb.txt>, checked
  2026-11-19). That copy has no "+" marks.
- **Greek:** character inventory and pattern checks, then a comparison with the
  Perseus source. The DB text had lost most end-of-phrase punctuation (question
  marks 62 of 284, raised dots 24 of 755, full stops 560 of 1,153; commas were
  complete), because DB lines end at those marks without them. The printed
  Greek now comes from the source (section 1), with all punctuation. The source
  has 2 stray raised dots (8.10, 8.17) and 1 missing space (7.74), and its row
  of dots for omitted lines in 7.51 runs into the next word across `<lb/>`.
  Left as in the source: 1.14 "τῆς ·" (probably marks a gap), and spaces before
  punctuation in 4.10 and 4.26.
- **Generated text and layout,** checked by script on the PDF: the same chapter
  headings on facing pages, all 486 chapters in order, 180 note markers each
  with its note, running headers matching the book. Three right-hand pages are
  blank where a book's notes end on a left page (pages 23, 153, 311).

Applied in the build, from `data/meditations/corrections.json`:
- 6 word-list corrections (3 changed, 3 left out);
- 5 English typo corrections, also applied to word-list answers in the same
  chapter that contain the typo (5.15, 8.45, 11.18);
- 4 Greek corrections to the Perseus source text (7.51, 7.74, 8.10, 8.17);
- every "--" or "---" in Long's text and notes printed as "—" (in `clean()`);
- the 50 "+" marks removed from Long's text, with the space each leaves (in
  `clean()`; decided 2026-11-19). They come from the transcription: the MIT
  copy of Long has none. Brackets around them are kept ("[+ Neither tragic
  actor nor whore. +]" prints as "[Neither tragic actor nor whore.]"), and
  "... +." prints as "...". The English words are the same before and after in
  every chapter.

Each correction must match exactly once, or the build stops, and the build
fails if any correction goes unused.

Not changed; left for a decision on Long's text:
- the "[Greek: …]" transliterations in 7.13 and 8.57;
- the verse sources run into the prose (5.33, 11.31, 11.32);
- the mixed Greek elision marks (’ 348, ʼ 50, combining U+0313 27).

These corrections are in `meditations_vocab_ai.py` only; the other two scripts
do not apply them.
