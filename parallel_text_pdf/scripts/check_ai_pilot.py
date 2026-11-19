"""Check the AI alignment pilot: verbatim test against Long's text, coverage, and
comparison with the dictionary matching. Prints a review list."""
import json, re, sys
D = sys.argv[1]
inp = json.load(open(f"{D}/input.json"))
ai = json.load(open(f"{D}/ai_output.json"))
dm = json.load(open(f"{D}/dictionary_match.json"))
tot = ans = nul = bad = agree = disagree = ai_only = dict_only = missing = 0
rows = []
for ch, c in inp.items():
    long = c["long"]
    a = ai.get(ch, {})
    for w in c["words"]:
        n = str(w["n"]); tot += 1
        if n not in a:
            missing += 1; continue
        e = a[n]
        d = dm[ch].get(n)
        if e is None:
            nul += 1
            if d: dict_only += 1
            rows.append((ch, n, w["form"], w["lemma"], None, d, "null"))
            continue
        if not re.search(r"(?<![A-Za-z])" + re.escape(e) + r"(?![A-Za-z])", long):
            bad += 1
            rows.append((ch, n, w["form"], w["lemma"], e, d, "NOT-VERBATIM"))
            continue
        ans += 1
        if d is None: ai_only += 1; tag = "ai-only"
        elif d.lower() in e.lower() or e.lower() in d.lower(): agree += 1; tag = "agree"
        else: disagree += 1; tag = "DISAGREE"
        rows.append((ch, n, w["form"], w["lemma"], e, d, tag))
print(f"words={tot} answered={ans} null={nul} not_verbatim={bad} missing={missing}")
print(f"vs dictionary: agree={agree} disagree={disagree} ai_only={ai_only} dictionary_only(ai null)={dict_only}")
for r in rows:
    print("\t".join(str(x) for x in r))
