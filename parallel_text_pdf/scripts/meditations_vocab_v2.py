"""Marcus Aurelius, Meditations: Greek (Perseus) and George Long's English, side by side.

Greek: text_lines for tlg0562.tlg001 in the full DB (opened read-only), grouped
into chapters by the [chapter.section] markers.
English: aligned/tlg0562.tlg001.perseus-eng80.xml. Each <p> is preceded by a
<milestone n="book.chapter.section"/> giving the Greek reference it is aligned
to; paragraphs are grouped under that Greek chapter. Long's footnotes (<note>
with text) are printed in small type under the passage; empty <note n="X"/>
markers become [X] when that note's text exists.

Each Greek chapter is one row: Greek lines on the left, English on the right,
starting at the same height. Every page has a single-line border.
"""
import json
import re
import sqlite3
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict, Counter

from reportlab.lib.colors import black, HexColor
from reportlab.lib.pagesizes import letter, landscape
from nltk.stem.snowball import SnowballStemmer
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

DB, XML, HTML, OUT, PAJSON = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
WORK = "tlg0562.tlg001"
T = "{http://www.tei-c.org/ns/1.0}"

FD = "/System/Library/Fonts/Supplemental/"
pdfmetrics.registerFont(TTFont("TNR", FD + "Times New Roman.ttf"))
pdfmetrics.registerFont(TTFont("TNR-B", FD + "Times New Roman Bold.ttf"))
pdfmetrics.registerFont(TTFont("TNR-I", FD + "Times New Roman Italic.ttf"))

PAGE_W, PAGE_H = landscape(letter)
BORDER = 0.5 * inch
PAD = 0.3 * inch
LEFT = BORDER + PAD
RIGHT = PAGE_W - BORDER - PAD
TOP = PAGE_H - BORDER - PAD
BOTTOM = BORDER + PAD + 14
GUTTER = 14
_W = RIGHT - LEFT - 2 * GUTTER
GR_W, VOC_W, EN_W = _W * 0.36, _W * 0.25, _W * 0.39
GR_X = LEFT
VOC_X = GR_X + GR_W + GUTTER
EN_X = VOC_X + VOC_W + GUTTER
COL_W = GR_W            # kept for code paths that still refer to it
GR = ("TNR", 11)
EN = ("TNR", 10.5)
VOC = ("TNR", 8.5)
VOC_LEAD = 10.5
NOTE = ("TNR", 9.5)
LEAD = 14
NOTE_LEAD = 12.5
ROW_GAP = 10
INDENT = 10
GREY = HexColor("#666666")

MARK = re.compile(r"^\[(\d+)\.(\d+)\]\s*")
WS = re.compile(r"\s+")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def clean(s):
    s = re.sub(r"_([^_]+)_", r"\1", s)   # Gutenberg _italic_ markers
    return WS.sub(" ", nfc(s)).strip()


NOTE_STATS = {"markers": 0, "bodies": 0, "matched": 0, "body_without_marker": 0,
              "tail_bodies": 0, "cross_refs": 0}
# A parenthesised reference by book (Roman) and section, optionally to Epictetus:
# "(vi. 28)", "(i. c. 19)", "(vii. 75, note)", "(Epictetus, iii. 22, 105)".
CROSS_REF = re.compile(r"\s*\(((?:Epictetus,\s*)?[ivx]{1,5}\.\s*(?:c\.\s*)?\d[\divx.,;\s]*(?:note)?)\)")


def load_english(path):
    """-> {book: {chapter: [(text, [(letter, note_text)])]}}

    In the XML a note's text often sits a few paragraphs after its marker (e.g. the
    notes for 1.1-1.3 are all inside 1.4). Each note body is attached to the most
    recent unmatched marker with the same letter at or before its paragraph; markers
    with no body are dropped, bodies with no marker stay with their own paragraph.
    """
    root = ET.parse(path).getroot()
    out = defaultdict(lambda: defaultdict(list))
    for book in root.iter(T + "div"):
        if book.get("subtype") != "book":
            continue
        bno = int(book.get("n"))
        ms = None
        paras = []   # [chapter, parts(list of str or ("M", letter, id)), bodies[(letter,text)]]
        mid = 0
        for el in book:
            if el.tag == T + "milestone":
                ms = el.get("n")
                continue
            if el.tag != T + "p":
                raise SystemExit(f"unexpected element {el.tag} in book {bno}")
            b, ch, _ = ms.split(".")
            if int(b) != bno:
                raise SystemExit(f"milestone {ms} inside book {bno}")
            parts, bodies = [el.text or ""], []
            kids = list(el)
            for i, child in enumerate(kids):
                txt = "".join(child.itertext())
                prev = parts[-1] if isinstance(parts[-1], str) else ""
                if (child.tag == T + "note" and not txt.strip()
                        and (child.tail or "").strip() and prev[-1:].isspace()
                        and all(k.tag == T + "note" for k in kids[i + 1:])):
                    # A note body written as an empty <note n="X"/> with the note
                    # text after it (e.g. 1.16, 7.45). Told apart from a marker by
                    # position: it follows a space, not a word, and only notes come
                    # after it in the paragraph.
                    bodies.append((child.get("n"), clean(child.tail)))
                    NOTE_STATS["tail_bodies"] += 1
                    continue
                if child.tag == T + "note" and not txt.strip():
                    parts.append(("M", child.get("n"), mid))
                    mid += 1
                elif child.tag == T + "note":
                    bodies.append((child.get("n"), clean(txt)))
                else:
                    parts.append(txt)
                parts.append(child.tail or "")
            paras.append([int(ch), parts, bodies])
        # resolve bodies to markers
        open_markers = []          # (para_idx, letter, id), in document order
        notes_for = defaultdict(list)   # para_idx -> [(letter, text)]
        keep = set()
        for k, (_, parts, bodies) in enumerate(paras):
            open_markers += [(k, x[1], x[2]) for x in parts if isinstance(x, tuple)]
            NOTE_STATS["markers"] += sum(isinstance(x, tuple) for x in parts)
            for letter_, text in bodies:
                NOTE_STATS["bodies"] += 1
                hit = next((m for m in reversed(open_markers) if m[1] == letter_), None)
                if hit:
                    open_markers.remove(hit)
                    keep.add(hit[2])
                    notes_for[hit[0]].append((letter_, text))
                    NOTE_STATS["matched"] += 1
                else:
                    notes_for[k].append((letter_, text))
                    NOTE_STATS["body_without_marker"] += 1
        ref_no = Counter()   # chapter -> cross-references numbered so far
        for k, (ch, parts, _) in enumerate(paras):
            txt = "".join((f"[{x[1]}]" if x[2] in keep else "") if isinstance(x, tuple) else x
                          for x in parts)
            txt, notes = clean(txt), list(notes_for[k])

            def to_note(m):
                # Long's cross-references, e.g. "(vi. 28)", "(Epictetus, iii. 24, 87)":
                # moved to the notes as [1], [2], ... (numbered per chapter, so they
                # are not confused with Long's lettered notes).
                ref_no[ch] += 1
                notes.append((str(ref_no[ch]), m.group(1).strip()))
                NOTE_STATS["cross_refs"] += 1
                return f"[{ref_no[ch]}]"
            txt = CROSS_REF.sub(to_note, txt)
            # notes in the order their markers appear in the text
            notes.sort(key=lambda x: txt.find(f"[{x[0]}]") if f"[{x[0]}]" in txt else 10 ** 9)
            out[bno][ch].append((txt, notes))
    return out


# ---------------------------------------------------------------- names
SENT_END = set(".;·?!:")
OPENERS = set("\"'“‘([«ʽ")
TAG = re.compile(r"<[^>]+>")


def strip_accents(w):
    return "".join(ch for ch in unicodedata.normalize("NFD", w)
                   if not unicodedata.combining(ch))


def core(tok):
    """Token without surrounding punctuation, NFC."""
    t = re.sub(r"\[[A-Z]\]", "", nfc(tok))   # footnote markers like [A]
    i, j = 0, len(t)
    while i < j and not t[i].isalpha():
        i += 1
    while j > i and not t[j - 1].isalpha():
        j -= 1
    return t[i:j]


def stem(w):
    return strip_accents(w).lower()[:5]


def cell_tokens(cell_html):
    """-> list of (token, is_marked, sentence_initial). Footnote starts count as
    sentence starts; footnote markers like [A] are dropped."""
    h = re.sub(r'<span class="fn-marker">[^<]*</span>', " ", cell_html)
    h = re.sub(r'<span class="score">[^<]*</span>', " ", h)
    h = re.sub(r'<p class="fn">', " \x03 ", h)
    h = re.sub(r'<span class="ent-name">([^<]*)</span>', lambda m: "\x01" + m.group(1) + "\x02", h)
    h = TAG.sub(" ", h)
    h = h.replace("&quot;", '"').replace("&amp;", "&").replace("&#x27;", "'").replace("&lt;", "<").replace("&gt;", ">")
    out, initial = [], True
    for raw in h.split():
        if raw == "\x03":
            initial = True
            continue
        marked = "\x01" in raw
        tok = raw.replace("\x01", "").replace("\x02", "")
        w = core(tok)
        if w:
            out.append((w, marked, initial))
        # next token is sentence-initial if this one ends a sentence
        tail = tok.rstrip("\"'”’)]»ʼ")
        if w:
            initial = bool(tail) and tail[-1] in SENT_END
        elif tok and tok[-1] in SENT_END:
            initial = True
    return out


def load_names(path):
    """-> ({(book, ch): set(greek names)}, {(book, ch): set(english names)}, stats)"""
    h = nfc(open(path, encoding="utf-8").read())
    rows = re.findall(r'<tr class="[^"]*" id="s(\d+)-(\d+)-(\d+)">(.*?)</tr>', h, re.S)
    cells = {"source": [], "english": []}
    gloss_pairs = []   # ((book, ch), greek_name, english_lower) from the glossary column
    for b, c, _, body in rows:
        g = re.search(r'<td class="glossary">(.*?)</td>', body, re.S)
        if g:
            for gr, en in re.findall(r"<b>([^<]+)</b>:\s*([^<]+)", g.group(1)):
                gloss_pairs.append(((int(b), int(c)), gr.strip(), en.strip().lower()))
        for col in cells:
            m = re.search(r'<td class="%s">(.*?)</td>' % col, body, re.S)
            if m:
                cells[col].append(((int(b), int(c)), cell_tokens(m.group(1))))
    result, stats, lowers = {}, {}, {}
    for col, items in cells.items():
        # evidence: stems seen capitalised in mid-sentence anywhere in this column
        mid_caps = {stem(w) for _, toks in items for w, _, ini in toks
                    if not ini and w[0].isupper() and len(strip_accents(w)) >= 5}
        mid_caps_exact = {w for _, toks in items for w, _, ini in toks
                          if not ini and w[0].isupper()}
        # exact lowercase forms (accents kept) that occur anywhere in the column
        lower_forms = {w for _, toks in items for w, _, _ in toks if w[0].islower()}
        names = defaultdict(set)
        kept = dropped_lower = dropped_initial = dropped_lowerform = 0
        for key, toks in items:
            for w, marked, ini in toks:
                if not marked:
                    continue
                if not w[0].isupper():
                    dropped_lower += 1
                elif w.lower() in lower_forms:
                    dropped_lowerform += 1
                elif ini and w not in mid_caps_exact and stem(w) not in mid_caps:
                    dropped_initial += 1
                else:
                    kept += 1
                    names[key].add(w)
        result[col] = names
        stats[col] = (kept, dropped_lower, dropped_initial, dropped_lowerform)
        lowers[col] = lower_forms
    # Rescue sentence-initial names: the glossary pairs a Greek name with an English
    # one; keep both when the English name is marked in the same row and neither
    # form is ever seen in lowercase.
    marked_en = defaultdict(set)
    for key, toks in cells["english"]:
        for w, marked, _ in toks:
            if marked and w[0].isupper():
                marked_en[key].add(w)
    rescued = []
    for key, gr, en in gloss_pairs:
        if not gr[0].isupper() or gr.lower() in lowers["source"]:
            continue
        hits = [w for w in marked_en[key] if w.lower() == en and en not in lowers["english"]]
        if hits:
            if gr not in result["source"][key]:
                rescued.append(gr)
            result["source"][key].add(gr)
            for w in hits:
                if w not in result["english"][key]:
                    rescued.append(w)
                result["english"][key].add(w)
    stats["rescued"] = sorted(set(rescued))
    return result["source"], result["english"], stats


def wrap(text, font, size, width, indent=0, bold=frozenset(), bold_font="TNR-B"):
    """Word wrap. Returns [(runs, indent)] where runs = [(word, is_bold)]."""
    space = pdfmetrics.stringWidth(" ", font, size)
    out, cur, cur_w, first = [], [], 0.0, True
    for tok in text.split():
        b = core(tok) in bold
        tw = pdfmetrics.stringWidth(tok, bold_font if b else font, size)
        w = width - (0 if first else indent)
        if cur and cur_w + space + tw > w:
            out.append((cur, 0 if first else indent))
            first, cur, cur_w = False, [], 0.0
        cur_w += (space if cur else 0) + tw
        cur.append((tok, b))
    if cur:
        out.append((cur, 0 if first else indent))
    return out


def _unused_wrap(text, font, size, width, indent=0):
    out, cur, first = [], "", True
    for tok in text.split():
        w = width - (0 if first else indent)
        trial = tok if not cur else cur + " " + tok
        if not cur or pdfmetrics.stringWidth(trial, font, size) <= w:
            cur = trial
        else:
            out.append((cur, 0 if first else indent))
            first, cur = False, tok
    if cur:
        out.append((cur, 0 if first else indent))
    return out


def split_core(tok):
    """-> (prefix, core, suffix) where core is the word without punctuation/markers."""
    c = core(tok)
    i = nfc(tok).find(c) if c else -1
    if i < 0:
        return tok, "", ""
    t = nfc(tok)
    return t[:i], c, t[i + len(c):]


def draw_runs(c, runs, x, y, font, size):
    space = pdfmetrics.stringWidth(" ", font, size)
    for run in runs:
        if len(run) == 3:                       # vocabulary run: (word, font, colour)
            word, f, colour = run
            c.setFillColor(colour)
            c.setFont(f, size)
            c.drawString(x, y, word)
            x += pdfmetrics.stringWidth(word, f, size) + space
            continue
        word, b = run
        pieces = [(word, font)]
        if b:
            pre, cr, suf = split_core(word)
            pieces = [(pre, font), (cr, "TNR-B"), (suf, font)]
        for txt, f in pieces:
            if txt:
                c.setFont(f, size)
                c.drawString(x, y, txt)
                x += pdfmetrics.stringWidth(txt, f, size)
        x += space
    return x



# ---------------------------------------------------------------- vocabulary
DUMP = []
EXPORT = {}
STEM = SnowballStemmer("english").stem
LITTLE_POS = {"DET", "CCONJ", "SCONJ", "PRON", "ADP", "PART", "INTJ", "NUM"}
TOP_ADV_RANK = 50          # adverbs among the 50 most frequent lemmas count as little words
EN_STOP = set("""a an the and or but nor not no if then than so as that this these those which
what who whom whose when where why how all any some such very much more most well also too
of to in on at by for with from into upon up out off over under about through against
be is are was were been being am it its he him his she her they them their i me my we us our
you your thou thee thy thine one ones oneself himself herself itself themselves myself
self thing things make makes made do does did done have has had way etc gen dat acc id cf
c e g sg pl i ii iii iv v""".split())
CELL_RE = re.compile(r"\|\s*(.*?)\s*\|")
PAREN = re.compile(r"\([^)]*\)")
NUMBERING = re.compile(r"^\s*(?:[IVX]+\.|\d+\.|[a-z]\.)\s*")


def parse_interlinear(text):
    """-> [(form, gloss, lemma, pos)] in order; citation tokens dropped."""
    out = []
    for chunk in text.split("  "):
        rows = [m.group(1).strip() for m in
                (CELL_RE.search(l.strip()) for l in chunk.strip().split("\n")) if m]
        if len(rows) != 3:
            continue
        form, gloss, morph = (nfc(r) for r in rows)
        gloss = re.sub(r"\*\*(.*?)\*\*", r"\1", gloss)
        if form.isdigit() and gloss == "???" and morph == "?":
            continue
        pos = None
        for delim in (" ~* ", " ~ "):
            if delim in morph:
                morph, tree = morph.split(delim, 1)
                pos = tree.split()[0] if tree.split() else None
                break
        lemma = morph.split()[0] if morph.split() and morph.split()[0] != "?" else None
        out.append((form, None if gloss == "???" else gloss, lemma, pos))
    return out


def load_dictionary(con):
    """-> {source: {headword: entry_plain}}, {source: {ultra: [headwords]}}"""
    exact, ultra = defaultdict(dict), defaultdict(lambda: defaultdict(list))
    for src, hw, hu, plain in con.execute(
            "SELECT source, headword, headword_normalized_ultra, entry_plain "
            "FROM dictionary_entries WHERE language='greek' AND source IN ('wiktionary','lsj')"):
        if not plain:
            continue
        hw = nfc(hw)
        exact[src].setdefault(hw, plain)
        if hu:
            ultra[src][hu].append(hw)
    return exact, ultra


SHOW_DICTIONARY = False   # only Long's own words are shown
LEMMA_CHANGES = Counter()
COMPOUND_USED = defaultdict(list)
LITTLE_LEMMA = lambda hw: False   # replaced in main once POS counts exist
OLD_POS = defaultdict(Counter)
PA_STATS = Counter()


def in_dictionary(dic, lemma):
    exact, ultra = dic
    return any(lemma in exact[src] for src in ("wiktionary", "lsj"))


def lookup(dic, lemma):
    exact, ultra = dic
    out = {}
    for src in ("wiktionary", "lsj"):
        if lemma in exact[src]:
            out[src] = exact[src][lemma]
        else:
            key = strip_accents(lemma).lower()
            hws = set(ultra[src].get(key, []))
            if len(hws) == 1:                      # only when unambiguous
                out[src] = exact[src][hws.pop()]
    return out


GREEK_CH = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")
GRAMMAR_LABELS = {"adverb", "adjective", "noun", "verb", "particle", "preposition",
                  "conjunction", "pronoun", "interjection", "article", "numeral",
                  "morphological entry", "enclitic", "proclitic"}


def resolve(dic, lemma):
    """Follow a dictionary entry that is only a pointer to another Greek headword
    (e.g. οὐκ -> οὐ), once."""
    for src in ("wiktionary", "lsj"):
        plain = dic[0][src].get(lemma)
        if plain:
            t = plain.strip()
            if GREEK_CH.search(t) and not re.search(r"[A-Za-z]", t) and len(t.split()) == 1:
                return nfc(t.strip(".,;"))
            m = re.match(r"^(\S+),\s*(used before|form of|variant of|alternative form)", t)
            if m and GREEK_CH.search(m.group(1)):
                return nfc(m.group(1))
            return lemma
    return lemma


def senses(src, plain):
    """Short meaning phrases, in dictionary order."""
    phrases = []
    for line in plain.split("\n"):
        line = line.strip()
        if not line or line.startswith("Etymology"):
            continue
        line = NUMBERING.sub("", PAREN.sub("", line))
        for ph in re.split(r"[;,/]", line):
            ph = WS.sub(" ", ph).strip(" .:")
            if (ph and len(ph) < 60 and not GREEK_CH.search(ph)
                    and ph.lower() not in GRAMMAR_LABELS):
                phrases.append(ph)
    return phrases


def short_meaning(dentry):
    if "wiktionary" in dentry:
        ph = senses("wiktionary", dentry["wiktionary"])
    elif "lsj" in dentry:
        ph = senses("lsj", dentry["lsj"])
    else:
        return None
    out = ""
    for p_ in ph:
        cand = p_ if not out else out + ", " + p_
        if len(cand) > 38 and out:
            break
        out = cand
    return out or None


IRREG = {"feet": "foot", "teeth": "tooth", "men": "man", "women": "woman",
         "children": "child", "mice": "mouse", "geese": "goose", "oxen": "ox",
         "lives": "life", "wives": "wife", "knives": "knife", "leaves": "leaf",
         "selves": "self", "thieves": "thief", "wolves": "wolf", "halves": "half"}


def en_stem(w):
    w = w.lower()
    return STEM(IRREG.get(w, w))


def en_tokens(text):
    """Long's words with stems: [(word_as_written, stem)]"""
    out = []
    for raw in re.sub(r"\[[A-Z]\]", " ", text).split():
        w = re.sub(r"^[^A-Za-z]+|[^A-Za-z]+$", "", raw)
        if w and w.lower() not in EN_STOP:
            out.append((w, en_stem(w)))
    return out


POS_WINDOW = 0.25   # max difference in relative position (0..1) within the chapter


def match_long(cands, long_toks, used, rel):
    """Match a Greek word to a word in Long's English for the chapter.

    Only single-word meanings are used ("paw of an animal" is skipped), and the Long
    word must sit at a similar relative position in the chapter (|rel - k/M| <=
    POS_WINDOW), since Long mostly follows Marcus's order. Among the allowed pairs the
    closest wins, with a small preference for earlier (more central) meanings."""
    m = len(long_toks)
    best = None
    for r, ph in enumerate(cands):
        content = [w for w in re.findall(r"[A-Za-z]+", ph) if w.lower() not in EN_STOP]
        if len(content) != 1 or len(content[0]) < 3:
            continue
        st = en_stem(content[0])
        for k, (word, stem_) in enumerate(long_toks):
            if k in used or stem_ != st:
                continue
            d = abs(rel - (k + 0.5) / m)
            if d > POS_WINDOW:
                continue
            score = d + 0.02 * r
            if best is None or score < best[0]:
                best = (score, k, word)
    if best:
        used.add(best[1])
        return best[2]
    return None


def name_pairs(path):
    """Glossary column: bold Greek name -> English (lowercase), per (book, chapter)."""
    h = nfc(open(path, encoding="utf-8").read())
    out = defaultdict(dict)
    for b, c, _, body in re.findall(r'<tr class="[^"]*" id="s(\d+)-(\d+)-(\d+)">(.*?)</tr>', h, re.S):
        g = re.search(r'<td class="glossary">(.*?)</td>', body, re.S)
        if g:
            for gr, en in re.findall(r"<b>([^<]+)</b>:\s*([^<]+)", g.group(1)):
                out[(int(b), int(c))][gr.strip()] = en.strip().lower()
    return out


def wrap_entry(segs, width, indent):
    """segs: [(text, font, colour)] -> [(runs, indent)] with runs [(word, font, colour)]."""
    toks = [(t, f, col) for text, f, col in segs for t in text.split()]
    space = pdfmetrics.stringWidth(" ", VOC[0], VOC[1])
    out, cur, cur_w, first = [], [], 0.0, True
    for t, f, col in toks:
        tw = pdfmetrics.stringWidth(t, f, VOC[1])
        w = width - (0 if first else indent)
        if cur and cur_w + space + tw > w:
            out.append((cur, 0 if first else indent))
            first, cur, cur_w = False, [], 0.0
        cur_w += (space if cur else 0) + tw
        cur.append((t, f, col))
    if cur:
        out.append((cur, 0 if first else indent))
    return out


# ---------------------------------------------------------------- matching v2
ARCHAIC = {"hast": "have", "hath": "have", "hadst": "have", "dost": "do", "doth": "do",
           "didst": "do", "wilt": "will", "shalt": "shall", "canst": "can", "art": "be",
           "wast": "be", "wert": "be", "mayest": "may", "mightest": "might",
           "couldst": "could", "wouldst": "would", "shouldst": "should"}
LEAD_STRIP = re.compile(r"^(?:to be |to |a |an |the |one who |that which )")
TARGET_STOP = EN_STOP | {"have", "do", "be", "will", "shall", "can", "may", "might",
                         "could", "would", "should", "let", "must", "ought"}


def light_stem(w):
    """Remove inflection only (-s, -es, -ies, -ed, -ing, -est, -eth, -ly is kept), so
    'natural' and 'nature' or 'appears' and 'appearance' stay different words."""
    for suf, rep_ in (("ies", "y"), ("ied", "y"), ("ying", "y"), ("sses", "ss"), ("shes", "sh"),
                      ("ches", "ch"), ("xes", "x"), ("ing", ""), ("est", ""), ("eth", ""),
                      ("ed", ""), ("es", "e"), ("s", "")):
        if w.endswith(suf) and len(w) - len(suf) >= 2 and not w.endswith("ss") or (suf == "sses" and w.endswith(suf)):
            w = w[: len(w) - len(suf)] + rep_
            break
    # undo a doubled final consonant (stopped -> stopp -> stop) and restore a dropped e
    if len(w) > 3 and w[-1] == w[-2] and w[-1] not in "lsz":
        w = w[:-1]
    return w.rstrip("e")


def norm_en(w):
    """Normalise one English word: archaic forms (hast, dost, wishest), irregular
    plurals, then inflection-only stemming."""
    w = w.lower().replace("'s", "")
    w = ARCHAIC.get(w, w)
    w = IRREG.get(w, w)
    return light_stem(w)


def long_words(text):
    """[(word_as_written, normalised)] for every word in Long's text, in order."""
    out = []
    for raw in re.sub(r"\[[A-Z]\]", " ", text).split():
        for w in re.findall(r"[A-Za-z]+(?:'[a-z]+)?", raw):
            out.append((w, norm_en(w)))
    return out


def sense_alternatives(ph):
    """'to be still or quiet' -> [['still'], ['quiet']]; 'unripe grape' -> [['unripe','grape']]"""
    out = []
    for alt in re.split(r"\s+or\s+", ph.lower()):
        alt = LEAD_STRIP.sub("", alt.strip())
        alt = LEAD_STRIP.sub("", alt)
        words = re.findall(r"[a-z]+", alt)
        if 1 <= len(words) <= 3:
            out.append(words)
    return out


_STEMS = None
PREFIXES = ("προσ", "προ", "συν", "συμ", "συλ", "συγ", "συ", "επι", "επ", "εφ", "απο", "απ", "αφ",
            "κατα", "κατ", "καθ", "δια", "δι", "εν", "εμ", "εγ", "εκ", "εξ", "ανα", "αν", "μετα",
            "μετ", "μεθ", "παρα", "παρ", "περι", "υπο", "υπ", "υφ", "υπερ", "αντι", "αντ", "ανθ",
            "δυσ", "ευ")
NOUN_ADJ_END = ("ομαι", "ος", "ης", "ον", "ις", "υς", "ω", "η", "α", "ν")


def compound_parts(dic, lem):
    """For a word with no dictionary entry: dictionary words whose stem (headword minus
    its ending, at least 4 letters) occurs inside it, e.g. φερέπονος -> πόνος,
    ὀλιγοδεής -> ὀλίγος. Longest stems first; little words are never used."""
    global _STEMS
    if _STEMS is None:
        _STEMS = {}
        for hw in dic[0]["wiktionary"]:
            if " " in hw or hw[:1].isupper():
                continue
            b = strip_accents(hw).lower()
            for e in NOUN_ADJ_END:
                if b.endswith(e):
                    b = b[: -len(e)]
                    break
            if len(b) >= 4:
                _STEMS.setdefault(b, hw)
    w = strip_accents(lem).lower()
    found = []
    # (a) prefix(es) + a known word: strip up to three prefixes, the rest must begin
    #     with a dictionary stem
    rests = {w}
    for _ in range(3):
        rests |= {r[len(px):] for r in rests for px in PREFIXES if r.startswith(px) and len(r) - len(px) >= 4}
    for r in rests - {w}:
        for j in range(len(r), 3, -1):
            if r[:j] in _STEMS:
                found.append((j, _STEMS[r[:j]]))
                break
    # (b) a known first part joined by a linking vowel (ὀλιγ-ο-δεής, κοιν-ω-φελής)
    for j in range(len(w) - 3, 3, -1):
        if w[:j] in _STEMS and w[j] in "οωι":
            found.append((j, _STEMS[w[:j]]))
            break
    found.sort(reverse=True)
    out, seen = [], set()
    for _, hw in found:
        if hw not in seen and not LITTLE_LEMMA(hw):
            seen.add(hw)
            out.append(hw)
    return out[:3]


def candidate_meanings(dic, lem, gloss):
    """Ordered meaning phrases: Wiktionary, the interlinear gloss, then the deponent
    (-ομαι) form of a verb if the dictionary has it."""
    cands = []
    d = lookup(dic, lem)
    if "wiktionary" in d:
        cands += senses("wiktionary", d["wiktionary"])
    if gloss:
        cands += [g.strip() for g in re.split(r"[;,]", gloss)]
    if lem.endswith("ω"):
        dep = lem[:-1] + "ομαι"
        dd = lookup(dic, dep)
        if "wiktionary" in dd:
            cands += senses("wiktionary", dd["wiktionary"])
    if not d:                                    # not in any dictionary: try its parts
        for part in compound_parts(dic, lem):
            COMPOUND_USED[lem].append(part)
            cands += senses("wiktionary", dic[0]["wiktionary"][part])
    return cands


def assign_chapter(items, n_greek, ltoks, window=0.25):
    """Best-first one-to-one assignment of Greek words to words/phrases in Long.

    A one-word meaning must equal one Long word (not a function word); a 2-3 word
    meaning must appear as the same consecutive phrase in Long. The Long word must be
    at a similar relative position in the chapter. Pairs are taken in order of
    position distance (phrases and earlier meanings preferred), each Long word used once.
    """
    m = len(ltoks)
    if not m:
        return {}
    norm = [t[1] for t in ltoks]
    pairs = []
    for ti, form, lem, cands in items:
        rel = (ti + 0.5) / n_greek
        for r, ph in enumerate(cands[:40]):
            for words in sense_alternatives(ph):
                if len(words) == 1 and (words[0] in TARGET_STOP or len(words[0]) < 3):
                    continue
                if len(words) > 1 and all(w in TARGET_STOP for w in words):
                    continue
                nw = [norm_en(w) for w in words]
                L = len(nw)
                for k in range(m - L + 1):
                    if norm[k:k + L] != nw:
                        continue
                    d = abs(rel - (k + L / 2) / m)
                    if d > window:
                        continue
                    score = d + 0.015 * r - 0.04 * (L - 1)
                    pairs.append((score, ti, k, L))
    pairs.sort()
    hits, used = {}, set()
    for score, ti, k, L in pairs:
        if ti in hits or any(j in used for j in range(k, k + L)):
            continue
        hits[ti] = " ".join(ltoks[j][0] for j in range(k, k + L))
        used.update(range(k, k + L))
    return hits


class Doc:
    def __init__(self, path):
        self.c = canvas.Canvas(path, pagesize=(PAGE_W, PAGE_H))
        self.c.setTitle("Marcus Aurelius, Meditations — Greek and English")
        self.c.setAuthor("Classics Viewer")
        self.page = 0
        self.new_page()

    def new_page(self):
        if self.page:
            self.c.showPage()
        self.page += 1
        c = self.c
        c.setStrokeColor(black)
        c.setLineWidth(0.75)
        c.rect(BORDER, BORDER, PAGE_W - 2 * BORDER, PAGE_H - 2 * BORDER)
        c.setFont("TNR", 9)
        c.setFillColor(black)
        c.drawCentredString(PAGE_W / 2, BORDER + PAD - 4, str(self.page))
        if getattr(self, "header", None):
            c.setFont("TNR-I", 9)
            c.setFillColor(GREY)
            c.drawCentredString(PAGE_W / 2, PAGE_H - BORDER - PAD + 6, self.header)
        self.y = TOP - (10 if getattr(self, "header", None) else 0)

    def centred(self, s, font, size, lead, gap_after=0):
        if self.y - lead < BOTTOM:
            self.new_page()
        self.y -= lead
        self.c.setFont(font, size)
        self.c.setFillColor(black)
        self.c.drawCentredString(PAGE_W / 2, self.y, s)
        self.y -= gap_after

    def row(self, heading, cols):
        """cols: [(x, lines)], lines = [(runs, indent, (font,size), lead, colour)].
        Each column advances by its own leading; all start at the same height."""
        if self.y - LEAD * 3 < BOTTOM:
            self.new_page()
        self.y -= LEAD
        self.c.setFont("TNR-B", 8.5)
        self.c.setFillColor(GREY)
        self.c.drawString(GR_X, self.y, heading)
        ys = [self.y] * len(cols)
        idx = [0] * len(cols)
        while any(idx[k] < len(cols[k][1]) for k in range(len(cols))):
            # draw the column that is highest on the page next
            k = max((k for k in range(len(cols)) if idx[k] < len(cols[k][1])),
                    key=lambda k: ys[k])
            runs, ind, (f, sz), lead, colour = cols[k][1][idx[k]]
            if ys[k] - lead < BOTTOM:
                # page break: every column continues at the top of the next page
                self.new_page()
                ys = [self.y] * len(cols)
                continue
            ys[k] -= lead
            self.c.setFillColor(colour)
            draw_runs(self.c, runs, cols[k][0] + ind, ys[k], f, sz)
            idx[k] += 1
        self.y = min(ys) - ROW_GAP

    def multicol(self, entries, ncols=4, gutter=14):
        """Flow vocabulary entries in ncols columns across the page, column by column,
        balanced on each page; an entry is never split across columns."""
        colw = (RIGHT - LEFT - (ncols - 1) * gutter) / ncols
        wrapped = [wrap_entry(e, colw, 8) for e in entries]
        self.y += ROW_GAP - 4          # sit just under the chapter
        i = 0
        while i < len(wrapped):
            avail = self.y - BOTTOM
            if avail < VOC_LEAD * 3:
                self.new_page()
                continue
            remaining = sum(len(w) for w in wrapped[i:]) * VOC_LEAD
            target = min(avail, max(VOC_LEAD, remaining / ncols + VOC_LEAD))
            top = self.y
            lowest = top
            for col in range(ncols):
                y = top
                x = LEFT + col * (colw + gutter)
                while i < len(wrapped):
                    eh = len(wrapped[i]) * VOC_LEAD
                    if y - eh < top - target and y != top:
                        break
                    if y - eh < BOTTOM:
                        break
                    for runs, ind in wrapped[i]:
                        y -= VOC_LEAD
                        draw_runs(self.c, runs, x + ind, y, VOC[0], VOC[1])
                    i += 1
                lowest = min(lowest, y)
            self.y = lowest
            if i < len(wrapped):
                self.new_page()
        self.y -= ROW_GAP

    def full(self, lines):
        """Full-width block: lines = [(runs, indent, (font,size), lead, colour)]."""
        for runs, ind, (f, sz), lead, colour in lines:
            if self.y - lead < BOTTOM:
                self.new_page()
            self.y -= lead
            self.c.setFillColor(colour)
            xx = LEFT + ind
            space = pdfmetrics.stringWidth(" ", f, sz)
            xx = draw_runs(self.c, runs, xx, self.y, f, sz)

    def save(self):
        self.c.save()


def main():
    english = load_english(XML)
    gr_names, en_names, name_stats = load_names(HTML)
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    dic = load_dictionary(con)
    PA = json.load(open(PAJSON, encoding="utf-8"))
    npairs = name_pairs(HTML)
    # interlinear tokens per (book_id, line_number), and each lemma's usual POS
    toks_by_line = {}
    lemma_pos, lemma_freq = defaultdict(Counter), Counter()
    for bid, ln, t in con.execute(
            "SELECT book_id, start_line, translation_text FROM translation_segments "
            "WHERE book_id LIKE ? AND translator LIKE 'Interlinear%'", (WORK + ".%",)):
        toks = parse_interlinear(t)
        pa = PA.get(f"{bid}|{ln}")
        if pa is None or [x[0] for x in pa] != [x[0] for x in toks]:
            raise SystemExit(f"pyaegean tokens do not line up for {bid} line {ln}")
        merged = []
        for (form, gloss, lem, pos), (_, upos, plem, resolved, src) in zip(toks, pa):
            # pyaegean's lemma is used only when it is a real dictionary headword and:
            #  - the interlinear data had no lemma, or
            #  - it came from the model's attested-form lookup (not a generated edit)
            #    and differs from the old lemma by more than accents/case.
            use_pa = bool(resolved and plem and in_dictionary(dic, plem) and (
                lem is None or plem == lem or
                (src == "neural_lookup" and
                 strip_accents(plem).lower() != strip_accents(lem).lower())))
            if use_pa and plem != lem:
                LEMMA_CHANGES[(lem, plem)] += 1
            final = plem if use_pa else lem
            if final and pos:
                OLD_POS[final][pos] += 1          # interlinear (Stanza/CLTK) tag
            merged.append((form, gloss, final, upos or pos))
            PA_STATS["pa_lemma" if use_pa else "old_lemma"] += 1
        toks = merged
        toks_by_line[(bid, ln)] = toks
        for _, _, lem, pos in toks:
            if lem:
                lemma_freq[lem] += 1
                if pos:
                    lemma_pos[lem][pos] += 1
    top_lemmas = {l for l, _ in lemma_freq.most_common(TOP_ADV_RANK)}

    def usual_pos(lem, pos):
        return lemma_pos[lem].most_common(1)[0][0] if lem and lemma_pos[lem] else pos

    def is_little(lem, pos):
        """Little word if either tagger's usual tag for the lemma is a little-word
        class (pyaegean and the interlinear tagger disagree on words like πᾶς, τε)."""
        up = usual_pos(lem, pos)
        old = OLD_POS[lem].most_common(1)[0][0] if lem and OLD_POS[lem] else None
        return (up in LITTLE_POS or old in LITTLE_POS or lem == "εἰμί"
                or ("ADV" in (up, old) and lem in top_lemmas))
    global LITTLE_LEMMA
    LITTLE_LEMMA = lambda hw: is_little(hw, None)
    vs = Counter()
    little_seen = Counter()
    books = con.execute("SELECT id, label FROM books WHERE work_id=? ORDER BY id",
                        (WORK,)).fetchall()

    doc = Doc(OUT)
    doc.y -= 1.5 * inch
    doc.centred("ΜΑΡΚΟΥ ΑΝΤΩΝΙΝΟΥ ΤΑ ΕΙΣ ΕΑΥΤΟΝ", "TNR-B", 20, 26)
    doc.centred("Marcus Aurelius, Meditations", "TNR", 15, 22)
    doc.centred("Greek text with the English translation of George Long (1862)",
                "TNR-I", 12, 18, gap_after=24)
    doc.centred("Greek: Perseus Digital Library (CC BY-SA 4.0).", "TNR", 10, 14)
    doc.centred("English: George Long, public domain. Long's notes follow each book.",
                "TNR", 10, 14, gap_after=16)
    doc.centred("The middle column lists the Greek words of each chapter in reading order.",
                "TNR", 10, 14)
    doc.centred("After the dash is the word George Long uses for it in the English column.",
                "TNR", 10, 14)
    doc.centred("Words for which no matching word was found in Long's English are not listed.",
                "TNR", 10, 14)
    doc.centred("Names (in bold in the text) and small common words (the, and, but, of, he, this, not, to be, ...) are not listed.",
                "TNR", 10, 14)
    doc.centred("The matching is done automatically, so an occasional entry may be wrong.",
                "TNR", 10, 14)

    n_gr_lines = n_en_paras = n_notes = 0
    gr_only, en_unplaced = [], []
    for book_id, label in books:
        bno = int(label.split()[-1])
        chapters = []
        line_nos = {}
        for ln, text in con.execute(
                "SELECT line_number, line_text FROM text_lines WHERE book_id=? "
                "ORDER BY sequence_number, line_number", (book_id,)):
            text = nfc(text)
            n_gr_lines += 1
            m = MARK.match(text)
            if m and (not chapters or chapters[-1][0] != int(m.group(1))):
                chapters.append([int(m.group(1)), []])
            if not chapters:
                raise SystemExit(f"{book_id}: text before first chapter marker")
            chapters[-1][1].append(text)
            line_nos.setdefault(chapters[-1][0], []).append(ln)
        greek_chs = {c for c, _ in chapters}
        en = english.get(bno, {})
        en_unplaced += [(bno, c) for c in en if c not in greek_chs]

        doc.header = f"Marcus Aurelius, Meditations — {label}"
        doc.new_page()
        doc.centred(label, "TNR-B", 16, 20, gap_after=6)
        book_notes = []
        for ch, lines in chapters:
            secs = [int(m.group(2)) for m in (MARK.match(l) for l in lines) if m]
            ref = f"{bno}.{ch}.{secs[0]}" + (f"–{secs[-1]}" if secs[-1] != secs[0] else "")
            greek = " ".join(MARK.sub("", l) for l in lines)   # one paragraph per chapter
            gnames = gr_names.get((bno, ch), set())
            left = [(s, i, GR, LEAD, black) for s, i in wrap(greek, *GR, GR_W, 0, gnames)]
            right = []
            paras = en.get(ch, [])
            if not paras:
                gr_only.append(f"{bno}.{ch}")
            for k, (text, notes) in enumerate(paras):
                n_en_paras += 1
                if k:
                    right.append(([], 0, EN, 5, black))
                enb = en_names.get((bno, ch), set())
                right += [(s, i, EN, LEAD, black) for s, i in wrap(text, *EN, EN_W, 0, enb)]
                for letter_, body in notes:
                    n_notes += 1
                    book_notes.append((f"{bno}.{ch}", letter_, body, enb))
            # ---- vocabulary column: Greek word -> the word(s) Long uses for it
            long_text = " ".join(t for t, _ in paras)
            ltoks = long_words(long_text)
            ch_toks = [t for ln in line_nos[ch] for t in toks_by_line.get((book_id, ln), [])]
            seen, items = set(), []          # items: (ti, form, candidates)
            for ti, (form, gloss, lem, pos) in enumerate(ch_toks):
                vs["tokens"] += 1
                if form in gnames:            # names are bold in the text; not listed
                    vs["names_skipped"] += 1
                    continue
                if not lem:
                    vs["no_lemma"] += 1
                    continue
                lem = resolve(dic, lem)
                if is_little(lem, pos):
                    vs["little"] += 1
                    continue
                if lem in seen:
                    vs["repeat_in_chapter"] += 1
                    continue
                seen.add(lem)
                vs["entries"] += 1
                items.append((ti, form, lem, candidate_meanings(dic, lem, gloss)))
            hits = assign_chapter(items, len(ch_toks), ltoks)
            EXPORT[f"{bno}.{ch}"] = {
                "greek": greek,
                "long": long_text,
                "words": [{"n": k + 1, "form": form, "lemma": lem} for k, (ti, form, lem, _) in enumerate(items)],
                "dictionary_match": {str(k + 1): hits[ti] for k, (ti, form, lem, _) in enumerate(items) if ti in hits},
            }
            vocab = []
            for ti, form, lem, _ in items:
                if ti in hits:
                    vs["matched_long"] += 1
                    DUMP.append((f"{bno}.{ch}", form, lem, hits[ti],
                                 "compound:" + "+".join(COMPOUND_USED[lem]) if lem in COMPOUND_USED else "long"))
                    vocab.append([(form, "TNR", black), ("—", "TNR", GREY), (hits[ti], "TNR", black)])
                else:
                    vs["unmatched"] += 1
            # middle column holds as many entries as fit beside the text; the rest
            # flows across the full width below the chapter
            text_h = max(sum(x[3] for x in left), sum(x[3] for x in right))
            mid, h, k = [], 0.0, 0
            while k < len(vocab):
                lines = wrap_entry(vocab[k], VOC_W, 8)
                eh = len(lines) * VOC_LEAD
                if mid and h + eh > text_h:
                    break
                mid += [(r, i, VOC, VOC_LEAD, black) for r, i in lines]
                h += eh
                k += 1
            doc.row(ref, [(GR_X, left), (VOC_X, mid), (EN_X, right)])
            if k < len(vocab):
                doc.multicol(vocab[k:])
        if book_notes:
            if doc.y - 60 < BOTTOM:
                doc.new_page()
            doc.y -= 10
            doc.centred(f"Long's notes to {label}", "TNR-B", 12, 16, gap_after=4)
            for cref, letter_, body, enb in book_notes:
                doc.full([(r, i, NOTE, NOTE_LEAD, black) for r, i in
                          wrap(f"{cref} [{letter_}] {body}", *NOTE, RIGHT - LEFT, 18, enb)])
                doc.y -= 4
    doc.save()
    print(f"books={len(books)} greek_lines={n_gr_lines} english_paragraphs={n_en_paras} "
          f"notes={n_notes} pages={doc.page}")
    print("greek chapters with no English:", gr_only)
    print("notes:", NOTE_STATS)
    print("vocab:", dict(vs))
    json.dump(EXPORT, open(OUT + ".chapters.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("pyaegean:", dict(PA_STATS), "lemma changes:", sum(LEMMA_CHANGES.values()))
    open(OUT + ".lemma_changes.tsv", "w").write("\n".join(f"{c}\t{a}\t{b}" for (a, b), c in LEMMA_CHANGES.most_common()) + "\n")
    open(OUT + ".vocab.tsv", "w").write("\n".join("\t".join(r) for r in DUMP) + "\n")
    print("little words left out (top 60):", little_seen.most_common(60))
    print("rescued via glossary:", " ".join(name_stats.pop("rescued")))
    for col, (k, dl, di, dlf) in name_stats.items():
        print(f"names {col}: kept={k} dropped_lowercase={dl} dropped_sentence_initial={di} "
              f"dropped_also_seen_lowercase={dlf}")
    allg = sorted({w for v in gr_names.values() for w in v})
    alle = sorted({w for v in en_names.values() for w in v})
    open(OUT + ".names.txt", "w").write("GREEK\n" + "\n".join(allg) + "\n\nENGLISH\n" + "\n".join(alle) + "\n")
    print("English chapters with no Greek chapter:", en_unplaced)


main()
