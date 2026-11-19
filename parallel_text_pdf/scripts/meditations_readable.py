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
import re
import sqlite3
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict, Counter

from reportlab.lib.colors import black, HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

DB, XML, HTML, OUT = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
WORK = "tlg0562.tlg001"
T = "{http://www.tei-c.org/ns/1.0}"

FD = "/System/Library/Fonts/Supplemental/"
pdfmetrics.registerFont(TTFont("TNR", FD + "Times New Roman.ttf"))
pdfmetrics.registerFont(TTFont("TNR-B", FD + "Times New Roman Bold.ttf"))
pdfmetrics.registerFont(TTFont("TNR-I", FD + "Times New Roman Italic.ttf"))

PAGE_W, PAGE_H = letter
BORDER = 0.5 * inch
PAD = 0.3 * inch
LEFT = BORDER + PAD
RIGHT = PAGE_W - BORDER - PAD
TOP = PAGE_H - BORDER - PAD
BOTTOM = BORDER + PAD + 14
GUTTER = 18
COL_W = (RIGHT - LEFT - GUTTER) / 2
GR_X, EN_X = LEFT, LEFT + COL_W + GUTTER
GR = ("TNR", 11.5)
EN = ("TNR", 11)
NOTE = ("TNR", 9.5)
LEAD = 15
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
    for word, b in runs:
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


class Doc:
    def __init__(self, path):
        self.c = canvas.Canvas(path, pagesize=letter)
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

    def row(self, heading, left, right):
        """left/right: lists of (text, indent, (font,size), lead, colour)."""
        if self.y - LEAD * 3 < BOTTOM:
            self.new_page()
        self.y -= LEAD
        self.c.setFont("TNR-B", 8.5)
        self.c.setFillColor(GREY)
        self.c.drawString(GR_X, self.y, heading)
        li = ri = 0
        while li < len(left) or ri < len(right):
            lead = max(left[li][3] if li < len(left) else 0,
                       right[ri][3] if ri < len(right) else 0)
            if self.y - lead < BOTTOM:
                self.new_page()
            self.y -= lead
            for col, i, x in ((left, li, GR_X), (right, ri, EN_X)):
                if i < len(col):
                    runs, ind, (f, sz), _, colour = col[i]
                    self.c.setFillColor(colour)
                    draw_runs(self.c, runs, x + ind, self.y, f, sz)
            li += 1
            ri += 1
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
                "TNR", 10, 14)

    n_gr_lines = n_en_paras = n_notes = 0
    gr_only, en_unplaced = [], []
    for book_id, label in books:
        bno = int(label.split()[-1])
        chapters = []
        for (text,) in con.execute(
                "SELECT line_text FROM text_lines WHERE book_id=? "
                "ORDER BY sequence_number, line_number", (book_id,)):
            text = nfc(text)
            n_gr_lines += 1
            m = MARK.match(text)
            if m and (not chapters or chapters[-1][0] != int(m.group(1))):
                chapters.append([int(m.group(1)), []])
            if not chapters:
                raise SystemExit(f"{book_id}: text before first chapter marker")
            chapters[-1][1].append(text)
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
            left = [(s, i, GR, LEAD, black) for s, i in
                    wrap(greek, *GR, COL_W, 0, gr_names.get((bno, ch), set()))]
            right = []
            paras = en.get(ch, [])
            if not paras:
                gr_only.append(f"{bno}.{ch}")
            for k, (text, notes) in enumerate(paras):
                n_en_paras += 1
                if k:
                    right.append(([], 0, EN, 5, black))
                enb = en_names.get((bno, ch), set())
                right += [(s, i, EN, LEAD, black) for s, i in wrap(text, *EN, COL_W, 0, enb)]
                for letter_, body in notes:
                    n_notes += 1
                    book_notes.append((f"{bno}.{ch}", letter_, body, enb))
            doc.row(ref, left, right)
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
    print("rescued via glossary:", " ".join(name_stats.pop("rescued")))
    for col, (k, dl, di, dlf) in name_stats.items():
        print(f"names {col}: kept={k} dropped_lowercase={dl} dropped_sentence_initial={di} "
              f"dropped_also_seen_lowercase={dlf}")
    allg = sorted({w for v in gr_names.values() for w in v})
    alle = sorted({w for v in en_names.values() for w in v})
    open(OUT + ".names.txt", "w").write("GREEK\n" + "\n".join(allg) + "\n\nENGLISH\n" + "\n".join(alle) + "\n")
    print("English chapters with no Greek chapter:", en_unplaced)


main()
