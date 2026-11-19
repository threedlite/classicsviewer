"""Run pyaegean (grc-joint) over the Meditations interlinear tokens, one text line
per call, and save per-token UPOS / lemma / provenance to JSON. Reads the DB read-only."""
import json, re, sqlite3, sys, time, unicodedata
from aegean.greek import use_neural_pipeline
from aegean.greek.joint import analyze_sentences
use_neural_pipeline()

DB, OUT = sys.argv[1], sys.argv[2]
CELL = re.compile(r"\|\s*(.*?)\s*\|")
nfc = lambda s: unicodedata.normalize("NFC", s)
con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
keys, sents = [], []
for bid, ln, t in con.execute(
        "SELECT book_id, start_line, translation_text FROM translation_segments "
        "WHERE book_id LIKE 'tlg0562.tlg001.%' AND translator LIKE 'Interlinear%' "
        "ORDER BY book_id, start_line"):
    forms = []
    for chunk in t.split("  "):
        rows = [m.group(1).strip() for m in (CELL.search(l.strip()) for l in chunk.strip().split("\n")) if m]
        if len(rows) != 3:
            continue
        form, gloss, morph = (nfc(r) for r in rows)
        if form.isdigit() and gloss == "**???**" and morph == "?":
            continue
        forms.append(form)
    keys.append(f"{bid}|{ln}")
    sents.append(forms)
t0 = time.time()
res = analyze_sentences(sents, long_input="partial")
out = {}
for k, forms, r in zip(keys, sents, res):
    assert list(r.tokens) == forms, k
    src = [getattr(x, "value", str(x)) for x in r.lemma_source] or [""] * len(forms)
    out[k] = [[f, u, nfc(l), bool(res_), s] for f, u, l, res_, s in
              zip(forms, r.upos, r.lemma, r.lemma_resolved or [False] * len(forms), src)]
json.dump(out, open(OUT, "w"), ensure_ascii=False)
print(f"lines={len(out)} tokens={sum(len(v) for v in out.values())} seconds={time.time()-t0:.0f}")
