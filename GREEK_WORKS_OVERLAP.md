# Greek works found in more than one source

Recorded 2026-11-04 from the local HEADs of `canonical-greekLit` (`c40e7a033ff4`), `First1KGreek` (`20aa7c8df3b6`) and `pta_data` (`fc6cee8ad983`), and from local OGA v0.2.0. No local repo was updated.

## Overlap matrix

Each cell is the number of works found in both sources. The diagonal is the number of distinct works in that source.

| | Perseus | First1K | PTA | OGA |
|---|---|---|---|---|
| **Perseus** | 826 | 92 | 66 | 822 |
| **First1K** | 92 | 1,100 | 65 | 1,085 |
| **PTA** | 66 | 65 | 208 | 183 |
| **OGA** | 822 | 1,085 | 183 | 1,906 |

### Greek text in both sources

The same matrix, counting a work only if both sources have Greek text for it.

| | Perseus | First1K | PTA | OGA |
|---|---|---|---|---|
| **Perseus** | 772 | 41 | 27 | 770 |
| **First1K** | 41 | 1,088 | 65 | 1,085 |
| **PTA** | 27 | 65 | 194 | 183 |
| **OGA** | 770 | 1,085 | 183 | 1,906 |

### Same work under different IDs

The number of works in each cell of the first matrix that share no ID between the two sources.

| | Perseus | First1K | PTA | OGA |
|---|---|---|---|---|
| **Perseus** | – | 0 | 66 | 1 |
| **First1K** | 0 | – | 65 | 0 |
| **PTA** | 66 | 65 | – | 1 |
| **OGA** | 1 | 0 | 1 | – |

### Perseus, First1KGreek and PTA combined

| Found in | Works |
|----------|-------|
| Perseus only | 707 |
| First1KGreek only | 982 |
| PTA only | 116 |
| Perseus and First1KGreek only | 53 |
| Perseus and PTA only | 27 |
| First1KGreek and PTA only | 26 |
| All three | 39 |
| **Distinct works** | **1,950** |

## What the numbers show

- **Different names only affect PTA:** every PTA overlap with Perseus (66) and First1KGreek (65) is under different IDs. Perseus and First1KGreek have no complete work under different IDs, only the partial matches listed below.
- **Perseus and First1KGreek:** they share 92 works but have Greek in both for only 41. In the other 51, Perseus has only English and First1KGreek has the Greek.
- **Perseus and PTA:** they share 66 works: 27 New Testament books, 38 Septuagint books and *The Shepherd of Hermas*. Greek is in both only for the New Testament books. The other 39 are English only in Perseus.
- **OGA is not independent:** it was built from snapshots of the other three, and every OGA ID exists in a current repo. Its large overlaps reflect that, not separate transmission of the texts.
- **OGA duplicates:** OGA has 1,999 files but 1,906 distinct works. It holds 90 works under both a TLG and a PTA ID, and three of those (*Daniel*, *Susanna*, *Bel et Draco*) also have two TLG recensions.

## How works were matched

Two works were treated as the same if any of these applied:

1. **Same ID** in both sources.
2. **PTA metadata:** the PTA work records a `TLG:` ID that exists in the other source. Each link was read against the target title, and text scores were checked where both sides have Greek.
3. **OGA list:** the pair is in `urn_cts/texts/duplicates_tlg_pta.xml`.
4. **Greek text:** at least 50% of the 5-word sequences in each text also occur in the other. This compares every Greek edition of each work, ignoring accents and case, and keeps the best-matching pair of editions.

The 50% threshold was set by reading the candidates. Same-work pairs from the first three rules mostly score above it in both directions, and quotations score high in one direction only. Rule 4 added one link that rules 1–3 did not give: `tlg0527.tlg054` to `pta9999.pta060` (*Susanna*).

Works linked through a shared partner count as one work. Three directories with no text file are left out: `tlg0032.tlg015` (Perseus), `tlg0086.tlg034` and `tlg0527.tlg030` (First1KGreek).

## Limits

- **No text check is possible** when one side has no Greek. Those links rely on the shared ID or on PTA metadata plus a title reading. This covers the 51 shared works where Perseus has only English, and PTA works in Syriac or Armenian.
- **Could be missed:** a same-work pair with different IDs and no metadata link, if its editions differ too much to reach 50% or it has under about 100 Greek words. As a guide, 5 of the 41 same-ID Perseus–First1KGreek pairs with Greek on both sides score under 50% in at least one direction. Matching titles were also checked to catch these, which found no further same-work pair.
- **Same ID is trusted.** Those 5 low-scoring pairs are `tlg0031.tlg002`, `tlg0627.tlg001`, `tlg0627.tlg006`, `tlg0627.tlg051` and `tlg3135.tlg001`. They are counted as the same work and marked in the list. For example, the First1KGreek Mark is a much shorter text than the Perseus one.
- **Septuagint recensions:** *Daniel*, *Susanna* and *Bel et Draco* each have two First1KGreek works, one per recension, and one PTA work. Each set counts as one work, so First1KGreek shows 1,100 distinct works from 1,103 with text.
- **Scores measure text similarity,** not whether the two editions are the same edition.

## PTA metadata links rejected

These PTA works are in Syriac and record a TLG ID belonging to a different book, so they were not linked.

| PTA work | PTA title | Recorded TLG ID | Title at that ID |
|----------|-----------|-----------------|------------------|
| pta9999.pta015 | Prayer of Manasseh B | tlg0527.tlg015 | Paralipomenon I sive Chronicon I |
| pta9999.pta018 | Esdras 3 | tlg0527.tlg018 | Esdras ii (Ezra et Nehemias in textu Masoretico) |
| pta9999.pta019 | Esdras 4 | tlg0527.tlg019 | Esther |
| pta9999.pta057 | Letter of Baruch A | tlg0527.tlg057 | Daniel (Theodotionis versio) |
| pta9999.pta058 | Apocalypse of Baruch | tlg0527.tlg058 | Bel et Draco (translatio Graeca) |

## All 145 works in two or more of Perseus, First1KGreek and PTA

Scores show the share of 5-word sequences matched, as the smaller text then the larger text. † marks a low-scoring same-ID pair from the limits above.

| Perseus ID | First1KGreek ID | PTA ID | In OGA as | Title | Author | Linked by | Text score |
|---|---|---|---|---|---|---|---|
| tlg0011.tlg003 | tlg0011.tlg003 |  | tlg0011.tlg003 | Ajax | Sophocles | same ID | First1K–Perseus 89%/89% |
| tlg0031.tlg001 |  | pta9999.pta063 | pta9999.pta063, tlg0031.tlg001 | Matthew | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 81%/75% |
| tlg0031.tlg002 | tlg0031.tlg002† | pta9999.pta064 | pta9999.pta064, tlg0031.tlg002 | Mark | New Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 14%/1%; First1K–Perseus 18%/1%; PTA–Perseus 69%/59% |
| tlg0031.tlg003 |  | pta9999.pta065 | pta9999.pta065, tlg0031.tlg003 | Luke | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 77%/70% |
| tlg0031.tlg004 |  | pta9999.pta066 | pta9999.pta066, tlg0031.tlg004 | John | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 80%/74% |
| tlg0031.tlg005 |  | pta9999.pta067 | pta9999.pta067, tlg0031.tlg005 | Acts | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 77%/71% |
| tlg0031.tlg006 |  | pta9999.pta068 | pta9999.pta068, tlg0031.tlg006 | Romans | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 86%/82% |
| tlg0031.tlg007 |  | pta9999.pta069 | pta9999.pta069, tlg0031.tlg007 | 1 Corinthians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 82%/76% |
| tlg0031.tlg008 |  | pta9999.pta070 | pta9999.pta070, tlg0031.tlg008 | 2 Corinthians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 85%/81% |
| tlg0031.tlg009 |  | pta9999.pta071 | pta9999.pta071, tlg0031.tlg009 | Galatians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 85%/80% |
| tlg0031.tlg010 |  | pta9999.pta072 | pta9999.pta072, tlg0031.tlg010 | Ephesians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 85%/80% |
| tlg0031.tlg011 |  | pta9999.pta073 | pta9999.pta073, tlg0031.tlg011 | Philippians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 88%/84% |
| tlg0031.tlg012 |  | pta9999.pta074 | pta9999.pta074, tlg0031.tlg012 | Colossians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 80%/75% |
| tlg0031.tlg013 |  | pta9999.pta075 | pta9999.pta075, tlg0031.tlg013 | 1 Thessalonians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 86%/82% |
| tlg0031.tlg014 |  | pta9999.pta076 | pta9999.pta076, tlg0031.tlg014 | 2 Thessalonians | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 86%/82% |
| tlg0031.tlg015 |  | pta9999.pta077 | pta9999.pta077, tlg0031.tlg015 | 1 Timothy | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 88%/85% |
| tlg0031.tlg016 |  | pta9999.pta078 | pta9999.pta078, tlg0031.tlg016 | 2 Timothy | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 84%/81% |
| tlg0031.tlg017 |  | pta9999.pta079 | pta9999.pta079, tlg0031.tlg017 | Titus | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 86%/82% |
| tlg0031.tlg018 |  | pta9999.pta080 | pta9999.pta080, tlg0031.tlg018 | Philemon | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 81%/75% |
| tlg0031.tlg019 |  | pta9999.pta081 | pta9999.pta081, tlg0031.tlg019 | Hebrews | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 86%/83% |
| tlg0031.tlg020 |  | pta9999.pta082 | pta9999.pta082, tlg0031.tlg020 | James | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 81%/76% |
| tlg0031.tlg021 |  | pta9999.pta083 | pta9999.pta083, tlg0031.tlg021 | 1 Peter | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 80%/75% |
| tlg0031.tlg022 |  | pta9999.pta084 | pta9999.pta084, tlg0031.tlg022 | 2 Peter | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 85%/80% |
| tlg0031.tlg023 |  | pta9999.pta085 | pta9999.pta085, tlg0031.tlg023 | 1 John | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 89%/85% |
| tlg0031.tlg024 |  | pta9999.pta086 | pta9999.pta086, tlg0031.tlg024 | 2 John | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 78%/72% |
| tlg0031.tlg025 |  | pta9999.pta087 | pta9999.pta087, tlg0031.tlg025 | 3 John | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 82%/78% |
| tlg0031.tlg026 |  | pta9999.pta088 | pta9999.pta088, tlg0031.tlg026 | Jude | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 83%/75% |
| tlg0031.tlg027 |  | pta9999.pta089 | pta9999.pta089, tlg0031.tlg027 | Revelation | New Testament | OGA duplicates list, PTA metadata, text match | PTA–Perseus 84%/78% |
| tlg0057.tlg010 | tlg0057.tlg010 |  | tlg0057.tlg010 | De naturalibus facultatibus | Galen | same ID | First1K–Perseus 78%/78% |
| tlg0061.tlg001 | tlg0061.tlg001 |  | tlg0061.tlg001 | Asinus | Pseudo-Lucian | same ID | No text comparison |
| tlg0061.tlg003 | tlg0061.tlg003 |  | tlg0061.tlg003 | Demosthenis encomium | Pseudo-Lucian | same ID | No text comparison |
| tlg0061.tlg004 | tlg0061.tlg004 |  | tlg0061.tlg004 | Halcyon | Pseudo-Lucian | same ID | No text comparison |
| tlg0061.tlg006 | tlg0061.tlg006 |  | tlg0061.tlg006 | Cynicus | Pseudo-Lucian | same ID | No text comparison |
| tlg0081.tlg006 | tlg0081.tlg006 |  | tlg0081.tlg006 | De Demosthene | Dionysius of Halicarnassus | same ID | First1K–Perseus 94%/93% |
| tlg0081.tlg007 | tlg0081.tlg007 |  | tlg0081.tlg007 | Libri secundi de antiquis oratoribus reliquiae | Dionysius of Halicarnassus | same ID | First1K–Perseus 77%/69% |
| tlg0085.tlg001 | tlg0085.tlg001 |  | tlg0085.tlg001 | Supplices | Aeschylus | same ID | First1K–Perseus 50%/50% |
| tlg0085.tlg002 | tlg0085.tlg002 |  | tlg0085.tlg002 | Persians | Aeschylus | same ID | First1K–Perseus 57%/56% |
| tlg0085.tlg003 | tlg0085.tlg003 |  | tlg0085.tlg003 | Prometheus Bound | Aeschylus | same ID | First1K–Perseus 58%/57% |
| tlg0085.tlg004 | tlg0085.tlg004 |  | tlg0085.tlg004 | Seven Against Thebes | Aeschylus | same ID | First1K–Perseus 52%/51% |
| tlg0085.tlg005 | tlg0085.tlg005 |  | tlg0085.tlg005 | Agamemnon | Aeschylus | same ID | First1K–Perseus 54%/52% |
| tlg0085.tlg006 | tlg0085.tlg006 |  | tlg0085.tlg006 | Libation Bearers | Aeschylus | same ID | First1K–Perseus 55%/55% |
| tlg0085.tlg007 | tlg0085.tlg007 |  | tlg0085.tlg007 | Eumenides | Aeschylus | same ID | First1K–Perseus 55%/54% |
| tlg0086.tlg003 | tlg0086.tlg003 |  | tlg0086.tlg003 | Constitution of the Athenians | Aristotle | same ID | First1K–Perseus 54%/51% |
| tlg0090.tlg001 | tlg0090.tlg001 |  | tlg0090.tlg001 | Geographiae informatio | Agathemerus | same ID | First1K–Perseus 56%/56% |
| tlg0094.tlg001 | tlg0094.tlg001 |  | tlg0094.tlg001 | De Fluviis | Pseudo-Plutarch | same ID | No text comparison |
| tlg0363.tlg007 | tlg0363.tlg007 |  | tlg0363.tlg007 | Tetrabiblos | Claudius Ptolemaeus | same ID | First1K–Perseus 72%/71% |
| tlg0527.tlg001 | tlg0527.tlg001 | pta9999.pta001 | pta9999.pta001, tlg0527.tlg001 | Genesis | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 64%/64% |
| tlg0527.tlg002 | tlg0527.tlg002 | pta9999.pta002 | pta9999.pta002, tlg0527.tlg002 | Exodus | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 71%/71% |
| tlg0527.tlg003 | tlg0527.tlg003 | pta9999.pta003 | pta9999.pta003, tlg0527.tlg003 | Leviticus | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 78%/78% |
| tlg0527.tlg004 | tlg0527.tlg004 | pta9999.pta004 | pta9999.pta004, tlg0527.tlg004 | Numbers | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 68%/66% |
| tlg0527.tlg005 | tlg0527.tlg005 | pta9999.pta005 | pta9999.pta005, tlg0527.tlg005 | Deuteronomy | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 68%/64% |
| tlg0527.tlg006 | tlg0527.tlg006 | pta9999.pta006 | pta9999.pta006, tlg0527.tlg006 | Joshua | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 61%/60% |
| tlg0527.tlg008 | tlg0527.tlg008 | pta9999.pta007 | pta9999.pta007, tlg0527.tlg008 | Judges | Old Testament | OGA duplicates list, same ID, text match | First1K–PTA 68%/53% |
| tlg0527.tlg010 | tlg0527.tlg010 | pta9999.pta008 | pta9999.pta008, tlg0527.tlg010 | Ruth | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 61%/60% |
| tlg0527.tlg011 | tlg0527.tlg011 | pta9999.pta009 | pta9999.pta009, tlg0527.tlg011 | I Samuel | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 64%/63% |
| tlg0527.tlg012 | tlg0527.tlg012 | pta9999.pta010 | pta9999.pta010, tlg0527.tlg012 | II Samuel | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 59%/59% |
| tlg0527.tlg013 | tlg0527.tlg013 | pta9999.pta011 | pta9999.pta011, tlg0527.tlg013 | I Kings | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 62%/61% |
| tlg0527.tlg014 | tlg0527.tlg014 | pta9999.pta012 | pta9999.pta012, tlg0527.tlg014 | II Kings | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 59%/57% |
| tlg0527.tlg015 | tlg0527.tlg015 | pta9999.pta013 | pta9999.pta013, tlg0527.tlg015 | I Chronicles | Old Testament | OGA duplicates list, PTA metadata, same ID | First1K–PTA 50%/44% |
| tlg0527.tlg016 | tlg0527.tlg016 | pta9999.pta014 | pta9999.pta014, tlg0527.tlg016 | II Chronicles | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 68%/64% |
|  | tlg0527.tlg017 | pta9999.pta016 | pta9999.pta016, tlg0527.tlg017 | Esdras i (liber apocryphus) | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 62%/56% |
| tlg0527.tlg018 | tlg0527.tlg018 | pta9999.pta017 | pta9999.pta017, tlg0527.tlg018 | 2 Ezra | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 59%/51% |
| tlg0527.tlg019 | tlg0527.tlg019 | pta9999.pta020 | pta9999.pta020, tlg0527.tlg019 | Esther | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 81%/64% |
|  | tlg0527.tlg020 | pta9999.pta021 | pta9999.pta021, tlg0527.tlg020 | Judith | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 76%/68% |
|  | tlg0527.tlg021 | pta9999.pta022 | pta9999.pta022, tlg0527.tlg021 | Tobias (Cod. Vaticanus + Cod. Alexandrinus) | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 71%/67% |
|  | tlg0527.tlg023 | pta9999.pta023 | pta9999.pta023, tlg0527.tlg023 | Machabaeorum i | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 66%/57% |
|  | tlg0527.tlg024 | pta9999.pta024 | pta9999.pta024, tlg0527.tlg024 | Machabaeorum ii | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 72%/65% |
|  | tlg0527.tlg025 | pta9999.pta025 | pta9999.pta025, tlg0527.tlg025 | Machabaeorum iii | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 76%/71% |
|  | tlg0527.tlg026 | pta9999.pta026 | pta9999.pta026, tlg0527.tlg026 | Machabaeorum iv | Septuaginta | OGA duplicates list, PTA metadata | First1K–PTA 58%/49% |
| tlg0527.tlg027 | tlg0527.tlg027 | pta9999.pta031 | pta9999.pta031, tlg0527.tlg027 | Psalms | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 69%/60% |
|  | tlg0527.tlg028 | pta9999.pta032 | pta9999.pta032, tlg0527.tlg028 | Odae | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 70%/65% |
| tlg0527.tlg029 | tlg0527.tlg029 | pta9999.pta033 | pta9999.pta033, tlg0527.tlg029 | Proverbs | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 79%/72% |
| tlg0527.tlg030 |  | pta9999.pta034 | pta9999.pta034 | Ecclesiastes | Old Testament | PTA metadata | No text comparison |
| tlg0527.tlg031 | tlg0527.tlg031 | pta9999.pta035 | pta9999.pta035, tlg0527.tlg031 | Canticle | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 65%/55% |
| tlg0527.tlg032 | tlg0527.tlg032 | pta9999.pta036 | pta9999.pta036, tlg0527.tlg032 | Job | Old Testament | OGA duplicates list, PTA metadata, same ID | First1K–PTA 61%/49% |
|  | tlg0527.tlg033 | pta9999.pta037 | pta9999.pta037, tlg0527.tlg033 | Sapientia Salomonis | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 68%/62% |
|  | tlg0527.tlg034 | pta9999.pta038 | pta9999.pta038, tlg0527.tlg034 | Ecclesiasticus sive Siracides (Sapientia Jesu filii Sirach) | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 66%/58% |
|  | tlg0527.tlg035 | pta9999.pta039 | pta9999.pta039, tlg0527.tlg035 | Psalmi Salomonis | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 66%/60% |
| tlg0527.tlg036 | tlg0527.tlg036 | pta9999.pta040 | pta9999.pta040, tlg0527.tlg036 | Hosea | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 67%/60% |
| tlg0527.tlg037 | tlg0527.tlg037 | pta9999.pta041 | pta9999.pta041, tlg0527.tlg037 | Amos | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 66%/58% |
| tlg0527.tlg038 | tlg0527.tlg038 | pta9999.pta042 | pta9999.pta042, tlg0527.tlg038 | Micah | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 63%/55% |
| tlg0527.tlg039 | tlg0527.tlg039 | pta9999.pta043 | pta9999.pta043, tlg0527.tlg039 | Joel | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 69%/59% |
| tlg0527.tlg040 | tlg0527.tlg040 | pta9999.pta044 | pta9999.pta044, tlg0527.tlg040 | Obadiah | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 65%/54% |
| tlg0527.tlg041 | tlg0527.tlg041 | pta9999.pta045 | pta9999.pta045, tlg0527.tlg041 | Jonah | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 78%/65% |
| tlg0527.tlg042 | tlg0527.tlg042 | pta9999.pta046 | pta9999.pta046, tlg0527.tlg042 | Nahum | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 70%/60% |
| tlg0527.tlg043 | tlg0527.tlg043 | pta9999.pta047 | pta9999.pta047, tlg0527.tlg043 | Habakkuk | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 71%/61% |
| tlg0527.tlg044 | tlg0527.tlg044 | pta9999.pta048 | pta9999.pta048, tlg0527.tlg044 | Zephaniah | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 76%/65% |
| tlg0527.tlg045 | tlg0527.tlg045 | pta9999.pta049 | pta9999.pta049, tlg0527.tlg045 | Haggai | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 78%/65% |
| tlg0527.tlg046 | tlg0527.tlg046 | pta9999.pta050 | pta9999.pta050, tlg0527.tlg046 | Zechariah | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 69%/58% |
| tlg0527.tlg047 | tlg0527.tlg047 | pta9999.pta051 | pta9999.pta051, tlg0527.tlg047 | Malachi | Old Testament | OGA duplicates list, PTA metadata, same ID | First1K–PTA 59%/49% |
| tlg0527.tlg048 | tlg0527.tlg048 | pta9999.pta052 | pta9999.pta052, tlg0527.tlg048 | Isaiah | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 73%/73% |
| tlg0527.tlg049 | tlg0527.tlg049 | pta9999.pta053 | pta9999.pta053, tlg0527.tlg049 | Jeremiah | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 75%/58% |
|  | tlg0527.tlg050 | pta9999.pta054 | pta9999.pta054, tlg0527.tlg050 | Baruch | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 77%/69% |
| tlg0527.tlg051 | tlg0527.tlg051 | pta9999.pta055 | pta9999.pta055, tlg0527.tlg051 | Lamentations | Old Testament | OGA duplicates list, PTA metadata, same ID | First1K–PTA 50%/39% |
|  | tlg0527.tlg052 | pta9999.pta056 | pta9999.pta056, tlg0527.tlg052 | Epistula Jeremiae | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 69%/58% |
| tlg0527.tlg053 | tlg0527.tlg053 | pta9999.pta059 | pta9999.pta059, tlg0527.tlg053 | Ezekiel | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 75%/61% |
|  | tlg0527.tlg054, tlg0527.tlg055 | pta9999.pta060 | pta9999.pta060, tlg0527.tlg054, tlg0527.tlg055 | Susanna (translatio Graeca) | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 78%/69%; First1K–PTA 73%/61% |
| tlg0527.tlg056 | tlg0527.tlg056, tlg0527.tlg057 | pta9999.pta061 | pta9999.pta061, tlg0527.tlg056, tlg0527.tlg057 | Daniel | Old Testament | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 83%/82%; First1K–PTA 72%/58% |
|  | tlg0527.tlg058, tlg0527.tlg059 | pta9999.pta062 | pta9999.pta062, tlg0527.tlg058, tlg0527.tlg059 | Bel et Draco (translatio Graeca) | Septuaginta | OGA duplicates list, PTA metadata, text match | First1K–PTA 93%/93%; First1K–PTA 76%/67% |
| tlg0555.tlg001 | tlg0555.tlg001 |  | tlg0555.tlg001 | Protrepticus | Clement of Alexandria | same ID | First1K–Perseus 81%/81% |
| tlg0555.tlg006 | tlg0555.tlg006 |  | tlg0555.tlg006 | Quis Dis Salvetur | Clement of Alexandria | same ID | First1K–Perseus 83%/83% |
| tlg0557.tlg004 | tlg0557.tlg004 |  | tlg0557.tlg004 | Gnomology (Books 1-2) | Epictetus | same ID | First1K–Perseus 85%/82% |
| tlg0557.tlg005 | tlg0557.tlg005 |  | tlg0557.tlg005 | Gnomology (Books 3-4) | Epictetus | same ID | First1K–Perseus 91%/89% |
| tlg0627.tlg001 | tlg0627.tlg001† |  | tlg0627.tlg001 | De prisca medicina | Hippocrates | same ID | First1K–Perseus 40%/40% |
| tlg0627.tlg002 | tlg0627.tlg002 |  | tlg0627.tlg002 | De aere, aquis, locis | Hippocrates | same ID | First1K–Perseus 52%/52% |
| tlg0627.tlg003 | tlg0627.tlg003 |  | tlg0627.tlg003 | Prognosticon | Hippocrates | same ID | First1K–Perseus 80%/80% |
| tlg0627.tlg004 | tlg0627.tlg004 |  | tlg0627.tlg004 | De diaeta in morbis acutis | Hippocrates | same ID | First1K–Perseus 75%/74% |
| tlg0627.tlg005 | tlg0627.tlg005 |  | tlg0627.tlg005 | De diaeta acutorum | Hippocrates | same ID | First1K–Perseus 72%/71% |
| tlg0627.tlg006 | tlg0627.tlg006† |  | tlg0627.tlg006 | De morbis popularibus | Hippocrates | same ID | First1K–Perseus 30%/8% |
| tlg0627.tlg007 | tlg0627.tlg007 |  | tlg0627.tlg007 | De capitis vulneribus | Hippocrates | same ID | First1K–Perseus 82%/82% |
| tlg0627.tlg008 | tlg0627.tlg008 |  | tlg0627.tlg008 | De officina medici | Hippocrates | same ID | First1K–Perseus 67%/67% |
| tlg0627.tlg009 | tlg0627.tlg009 |  | tlg0627.tlg009 | De fracturis | Hippocrates | same ID | First1K–Perseus 80%/80% |
| tlg0627.tlg010 | tlg0627.tlg010 |  | tlg0627.tlg010 | De articulis | Hippocrates | same ID | First1K–Perseus 78%/78% |
| tlg0627.tlg011 | tlg0627.tlg011 |  | tlg0627.tlg011 | Vectiarius | Hippocrates | same ID | First1K–Perseus 68%/67% |
| tlg0627.tlg012 | tlg0627.tlg012 |  | tlg0627.tlg012 | Aphorismi | Hippocrates | same ID | First1K–Perseus 79%/78% |
| tlg0627.tlg013 | tlg0627.tlg013 |  | tlg0627.tlg013 | Jusjurandum | Hippocrates | same ID | First1K–Perseus 62%/62% |
| tlg0627.tlg014 | tlg0627.tlg014 |  | tlg0627.tlg014 | Lex | Hippocrates | same ID | No text comparison |
| tlg0627.tlg027 | tlg0627.tlg027 |  | tlg0627.tlg027 | De morbo sacro | Hippocrates | same ID | First1K–Perseus 82%/81% |
| tlg0627.tlg028 | tlg0627.tlg028 |  | tlg0627.tlg028 | De ulceribus | Hippocrates | same ID | First1K–Perseus 78%/77% |
| tlg0627.tlg029 | tlg0627.tlg029 |  | tlg0627.tlg029 | De haemorrhoidibus | Hippocrates | same ID | First1K–Perseus 75%/74% |
| tlg0627.tlg030 | tlg0627.tlg030 |  | tlg0627.tlg030 | De fistulis | Hippocrates | same ID | First1K–Perseus 79%/78% |
| tlg0627.tlg046 | tlg0627.tlg046 |  | tlg0627.tlg046 | De alimento | Hippocrates | same ID | First1K–Perseus 56%/56% |
| tlg0627.tlg051 | tlg0627.tlg051† |  | tlg0627.tlg051 | Praeceptiones | Hippocrates | same ID | First1K–Perseus 48%/48% |
| tlg0646.tlg004 | tlg0646.tlg004 |  | tlg0646.tlg004 | The Epistle to Diogentus | Pseudo-Justinus Martyr | same ID | No text comparison |
| tlg1216.tlg001 | tlg1216.tlg001 |  | tlg1216.tlg001 | The Epistle of Barnabas | Barnabae Epistula | same ID | First1K–Perseus 100%/100% |
| tlg1271.tlg001 | tlg1271.tlg001 |  | tlg1271.tlg001 | The First Epistle of Clement to the Corinthians | Clemens Romanus (Clement of Rome) | same ID | No text comparison |
| tlg1271.tlg002 | tlg1271.tlg002 |  | tlg1271.tlg002 | The Second Epistle of Clement to the Corinthians | Clemens Romanus (Clement of Rome) | same ID | No text comparison |
| tlg1311.tlg001 | tlg1311.tlg001 |  | tlg1311.tlg001 | Didache | Didache | same ID | No text comparison |
| tlg1419.tlg001 | tlg1419.tlg001 | pta0038.pta001 | pta0038.pta001, tlg1419.tlg001 | The Shepherd of Hermas | Hermas, 2nd cent. | OGA duplicates list, PTA metadata, same ID, text match | First1K–PTA 84%/82% |
| tlg1443.tlg001 | tlg1443.tlg001 |  | tlg1443.tlg001 | Epistles | Ignatius of Antioch | same ID | No text comparison |
| tlg1484.tlg001 | tlg1484.tlg001 |  | tlg1484.tlg001 | The Martyrdom of Polycarp | Martyrium Polycarpi | same ID | No text comparison |
| tlg1622.tlg001 | tlg1622.tlg001 |  | tlg1622.tlg001 | Epistula ad Philippenses | Polycarp | same ID | No text comparison |
| tlg2018.tlg002 | tlg2018.tlg002 |  | tlg2018.tlg002 | Ecclesiastical History | Eusebius of Caesarea | same ID | First1K–Perseus 80%/79% |
|  | tlg2018.tlg007 | pta0003.pta007 | pta0003.pta007, tlg2018.tlg007 | Contra Marcellum | Eusebius of Caesarea | OGA duplicates list, PTA metadata, text match | First1K–PTA 100%/95% |
|  | tlg2018.tlg009 | pta0003.pta009 | pta0003.pta009, tlg2018.tlg009 | De Ecclesiastica Theologia | Eusebius of Caesarea | OGA duplicates list, PTA metadata, text match | First1K–PTA 100%/99% |
|  | tlg2035.tlg002 | pta0022.pta002 | pta0022.pta002, tlg2035.tlg002 | De Incarnatione Verbi | Athanasius | OGA duplicates list, PTA metadata, text match | First1K–PTA 80%/75% |
|  | tlg2035.tlg003 | pta0022.pta003 | pta0022.pta003, tlg2035.tlg003 | De decretis Nicaenae synodi | Athanasius | OGA duplicates list, PTA metadata | First1K–PTA 67%/4% |
|  | tlg2041.tlg001 | pta0023.pta001 | pta0023.pta001, tlg2041.tlg001 | Fragmenta | Marcellus of Ankara | OGA duplicates list, PTA metadata, text match | First1K–PTA 94%/94% |
|  | tlg2042.tlg007 | pta0007.pta007 | pta0007.pta007, tlg2042.tlg007 | Exhortatio ad martyrium | Origen | OGA duplicates list, PTA metadata, text match | First1K–PTA 82%/81% |
|  | tlg2042.tlg008 | pta0007.pta008 | pta0007.pta008, tlg2042.tlg008 | De oratione | Origen | OGA duplicates list, PTA metadata, text match | First1K–PTA 84%/84% |
|  | tlg2048.tlg001 | pta0012.pta001 | pta0012.pta001, tlg2048.tlg001 | Historia Ecclesiastica | Sozomenus | OGA duplicates list, PTA metadata, text match | First1K–PTA 85%/82% |
|  | tlg2768.tlg001 | pta0036.pta001 | pta0036.pta001, tlg2768.tlg001 | Historia Ecclesiastica | Gelasius | OGA duplicates list, PTA metadata, text match | First1K–PTA 73%/68% |
| tlg3135.tlg001 | tlg3135.tlg001† |  | tlg3135.tlg001 | Epitome historiarum (Vol. 1) | Zonaras | same ID | First1K–Perseus 98%/26% |
|  | tlg4089.tlg003 | pta0004.pta003 | pta0004.pta003, tlg4089.tlg003 | Historia Ecclesiastica | Theodoretus | OGA duplicates list, PTA metadata, text match | First1K–PTA 82%/81% |
|  | tlg4102.tlg022 | pta0099.pta074 | tlg4102.tlg022 | Catena In Epistulam Ad Colossenses (Typus Parisinus) (E Cod. Coislin. 204) | Catenae (Novum Testamentum) | PTA metadata, text match | First1K–PTA 62%/61% |

## Related texts not counted as the same work

### Partial overlap (6 pairs)

Both texts share a real portion, at least 20% of the larger text, but under 50% in at least one direction. Examples are an epitome and its full text, fragments preserved in another work, or a short biblical book inside its catena.

| Work A | Title A | Work B | Title B | Smaller text matched | Larger text matched |
|---|---|---|---|---|---|
| First1K:tlg0048.tlg001 | Epistulae | Perseus:tlg0014.tlg012 | Philip’s Letter | 67% | 39% |
| First1K:tlg2018.tlg007 | Contra Marcellum | PTA:pta0023.pta001 | Fragmenta | 60% | 38% |
| First1K:tlg2041.tlg001 | Fragmenta | PTA:pta0003.pta007 | Contra Marcellum | 57% | 34% |
| First1K:tlg0081.tlg013 | De compositione verborum (epitome) | Perseus:tlg0081.tlg012 | De Compositione Verborum | 61% | 29% |
| First1K:tlg4102.tlg044 | Catena in epistulam Joannis ii (catena Andreae) (e cod. Oxon. coll. nov. 58). | PTA:pta9999.pta086 | Epistula Ioannis II | 60% | 24% |
| First1K:tlg4102.tlg044 | Catena in epistulam Joannis ii (catena Andreae) (e cod. Oxon. coll. nov. 58). | Perseus:tlg0031.tlg024 | 2 John | 57% | 21% |

### One text contained in another (57 pairs)

At least 50% of the smaller text occurs in the larger, but under 20% of the larger is matched. These are quotations, commentary lemmata and catenae, such as Epicurus in Diogenes Laertius.

| Work A | Title A | Work B | Title B | Smaller text matched | Larger text matched |
|---|---|---|---|---|---|
| First1K:tlg0057.tlg100 | In Hippocratis De fracturis | Perseus:tlg0627.tlg009 | De fracturis | 56% | 15% |
| First1K:tlg4102.tlg042 | Catena in epistulam Petri ii (catena Andreae) (e cod. Oxon. coll. nov. 58) | PTA:pta9999.pta084 | Epistula Petri II | 54% | 12% |
| First1K:tlg4102.tlg042 | Catena in epistulam Petri ii (catena Andreae) (e cod. Oxon. coll. nov. 58) | Perseus:tlg0031.tlg022 | 2 Peter | 55% | 12% |
| First1K:tlg4102.tlg043 | Catena in epistulam Joannis i (catena Andreae) (e cod. Oxon. coll. nov. 58) | PTA:pta9999.pta085 | Epistula Ioannis I | 56% | 11% |
| First1K:tlg4102.tlg043 | Catena in epistulam Joannis i (catena Andreae) (e cod. Oxon. coll. nov. 58) | Perseus:tlg0031.tlg023 | 1 John | 56% | 10% |
| First1K:tlg1805.tlg001 | Vitae Herodotea | Perseus:tlg0012.tlg003 | Epigrams | 59% | 10% |
| First1K:tlg4102.tlg023 | Catena In Epistulam I Ad Thessalonicenses (Typus Parisinus) | PTA:pta9999.pta075 | Epistula Pauli ad Thessalonicenses I | 54% | 9% |
| First1K:tlg4102.tlg023 | Catena In Epistulam I Ad Thessalonicenses (Typus Parisinus) | Perseus:tlg0031.tlg013 | 1 Thessalonians | 51% | 8% |
| First1K:tlg4102.tlgX02 | Commentarius In Apocalypsin | PTA:pta9999.pta089 | Apocalypsis Ioannis | 59% | 7% |
| First1K:tlg4102.tlgX02 | Commentarius In Apocalypsin | Perseus:tlg0031.tlg027 | Revelation | 60% | 7% |
| First1K:tlg0057.tlg099 | In Hippocratis Prognosticum | Perseus:tlg0627.tlg003 | Prognosticon | 52% | 6% |
| First1K:tlg4102.tlg024 | Catena In Epistulam II Ad Thessalonicenses (Typus Parisinus) | PTA:pta9999.pta076 | Epistula Pauli ad Thessalonicenses II | 56% | 5% |
| First1K:tlg4102.tlg046 | Catena in epistulam Juda (catena Andreae) (e cod. Oxon. coll. nov. 58) | Perseus:tlg0031.tlg026 | Jude | 53% | 5% |
| First1K:tlg4102.tlg024 | Catena In Epistulam II Ad Thessalonicenses (Typus Parisinus) | Perseus:tlg0031.tlg014 | 2 Thessalonians | 58% | 5% |
| First1K:tlg0057.tlg087 | In Hippocratis De victu acutorum | Perseus:tlg0627.tlg004 | De diaeta in morbis acutis | 53% | 5% |
| First1K:tlg0057.tlg087 | In Hippocratis De victu acutorum | Perseus:tlg0627.tlg005 | De diaeta acutorum | 51% | 4% |
| First1K:tlg4102.tlg012 | Catena In Epistulam I Ad Corinthios (Typus Vaticanus) (e Cod. Paris. gr. 227) | PTA:pta9999.pta069 | Epistula Pauli ad Corinthios I | 55% | 4% |
| First1K:tlg0537.tlg010 | Epistula ad Herodotum | Perseus:tlg0004.tlg001 | Vitae philosophorum | 88% | 4% |
| First1K:tlg4102.tlg020 | Catena In Epistulam Ad Ephesios (Typus Parisinus) (E Cod. Coislin. 204) | PTA:pta9999.pta072 | Epistula Pauli ad Ephesios | 53% | 4% |
| First1K:tlg4102.tlg012 | Catena In Epistulam I Ad Corinthios (Typus Vaticanus) (e Cod. Paris. gr. 227) | Perseus:tlg0031.tlg007 | 1 Corinthians | 55% | 4% |
| First1K:tlg4102.tlg020 | Catena In Epistulam Ad Ephesios (Typus Parisinus) (E Cod. Coislin. 204) | Perseus:tlg0031.tlg010 | Ephesians | 54% | 4% |
| First1K:tlg0057.tlg101 | In Hippocratis De officina medici | Perseus:tlg0627.tlg008 | De officina medici | 51% | 3% |
| First1K:tlg0537.tlg011 | Epistula ad Pythoclem | Perseus:tlg0004.tlg001 | Vitae philosophorum | 79% | 2% |
| PTA:pta0002.pta161 | In epistulam ad Colossenses homiliae 1-12 | Perseus:tlg0031.tlg012 | Colossians | 55% | 2% |
| First1K:tlg2042.tlg058 | Selecta in Psalmos [Dub.] | PTA:pta0003.pta018 | Hypomnema de Psalmis | 53% | 2% |
| First1K:tlg4102.tlg038 | Catena In Epistulam Ad Hebraeos (E Cod. Paris. Coislin. 204) | PTA:pta9999.pta081 | Epistula Pauli ad Hebraeos | 51% | 2% |
| First1K:tlg4102.tlg038 | Catena In Epistulam Ad Hebraeos (E Cod. Paris. Coislin. 204) | Perseus:tlg0031.tlg019 | Hebrews | 51% | 2% |
| First1K:tlg0537.tlg012 | Epistula ad Menoeceum | Perseus:tlg0004.tlg001 | Vitae philosophorum | 85% | 1% |
| First1K:tlg2041.tlg001 | Fragmenta | PTA:pta0100.pta005 | Dok. 5: Referate eines | 66% | 1% |
| First1K:tlg1131.tlg001 | Ad Avircium Marcellum contra Cataphrygas | Perseus:tlg2018.tlg002 | Ecclesiastical History | 79% | 1% |
| First1K:tlg0537.tlg013 | Ratae Sententiae | Perseus:tlg0004.tlg001 | Vitae philosophorum | 74% | 1% |
| First1K:tlg2057.tlg002 | Ecclesiastical history | PTA:pta0100.pta002 | Dok. 2: Briefe des Alexander von Alexandrien | 56% | 1% |
| First1K:tlg4089.tlg003 | Historia Ecclesiastica | PTA:pta0022.pta016 | Epistula ad Jovianum | 71% | 1% |
| First1K:tlg2018.tlg007 | Contra Marcellum | PTA:pta0100.pta005 | Dok. 5: Referate eines | 84% | 1% |
| First1K:tlg0572.tlg001 | Fragmenta | Perseus:tlg2018.tlg002 | Ecclesiastical History | 74% | 1% |
| First1K:tlg4089.tlg003 | Historia Ecclesiastica | PTA:pta0100.pta004 | Dok. 4: Brief des Eusebius von Nikomedien an Paulinus von Tyrus | 85% | 1% |
| First1K:tlg4090.tlg001 | In XII Prophetas | PTA:pta9999.pta041 | Amos | 50% | 1% |
| First1K:tlg2018.tlg008 | Epistula ad Flacillum | PTA:pta0003.pta007 | Contra Marcellum | 52% | 1% |
| First1K:tlg2018.tlg008 | Epistula ad Flacillum | PTA:pta0003.pta009 | De ecclesiastica theologia | 100% | 0% |
| First1K:tlg1329.tlg001 | Fragmenta | Perseus:tlg2018.tlg002 | Ecclesiastical History | 77% | 0% |
| First1K:tlg1681.tlg001 | Epistulae | Perseus:tlg0004.tlg001 | Vitae philosophorum | 94% | 0% |
| First1K:tlg0046.tlg001 | Epistula | Perseus:tlg0003.tlg001 | History of the Peloponnesian War | 63% | 0% |
| First1K:tlg1447.tlg009 | Fragmenta Synodicae Epistulae. | Perseus:tlg2018.tlg002 | Ecclesiastical History | 81% | 0% |
| First1K:tlg1486.tlg001 | Convivium Atticum | Perseus:tlg0008.tlg001 | Deipnosophistae | 79% | 0% |
| First1K:tlg0074.tlg008 | Epistula ad Lucium Gellium | Perseus:tlg0557.tlg001 | Discourses | 95% | 0% |
| First1K:tlg1626.tlg001 | Fragmentum Synodicae Epistulae | Perseus:tlg2018.tlg002 | Ecclesiastical History | 75% | 0% |
| First1K:tlg0045.tlg001 | Epistulae | Perseus:tlg0526.tlg001 | Jewish Antiquities | 82% | 0% |
| First1K:tlg4090.tlg001 | In XII Prophetas | PTA:pta9999.pta049 | Aggaeus | 54% | 0% |
| First1K:tlg1705.tlg001 | Epistulae | Perseus:tlg0004.tlg001 | Vitae philosophorum | 88% | 0% |
| First1K:tlg0044.tlg001 | Epistulae | Perseus:tlg0526.tlg001 | Jewish Antiquities | 69% | 0% |
| First1K:tlg2048.tlg001 | Historia Ecclesiastica | PTA:pta0100.pta008 | Dok. 8: Regeste eines Briefes | 89% | 0% |
| First1K:tlg0618.tlg001 | Epistula | Perseus:tlg0004.tlg001 | Vitae philosophorum | 89% | 0% |
| First1K:tlg0629.tlg001 | Epistulae | Perseus:tlg0004.tlg001 | Vitae philosophorum | 75% | 0% |
| First1K:ogl0001.ogl001 | De Epistola Pinyti ad Dionysium | Perseus:tlg2018.tlg002 | Ecclesiastical History | 71% | 0% |
| First1K:tlg1486.tlg002 | Fragmenta | Perseus:tlg0008.tlg001 | Deipnosophistae | 63% | 0% |
| First1K:tlg2048.tlg001 | Historia Ecclesiastica | PTA:pta0100.pta003 | Dok. 3: Regest eines Rundbriefes einer Synode in Bithynien | 100% | 0% |
| First1K:tlg0639.tlg001 | Epistula | Perseus:tlg0008.tlg001 | Deipnosophistae | 50% | 0% |

## Possible duplicates inside one source (6 pairs)

These pairs have different IDs in the same repo and score at least 50% both ways. They are outside the matrix and were not merged.

| Source | Work A | Title A | Work B | Title B | Smaller text matched | Larger text matched |
|---|---|---|---|---|---|---|
| First1K | tlg0541.tlg042 | Sententiae (corresponds to version Men Ar I) (Greek) | tlg2022.tlg060 | Carmina moralia | 100% | 100% |
| First1K | stoa0033a.tlg043 | De spiritu | tlg0086.tlg043 | De spiritu | 84% | 84% |
| First1K | tlg0093.ogl002 | De signis tempestatum | tlg0093.tlg010x03 | De Signis Tempestatum | 81% | 81% |
| First1K | tlg0093.ogl001 | De odoribus | tlg0093.tlg010x01 | De Odoribus | 76% | 74% |
| First1K | tlg0610.perseus002 | Peri Sophiston | tlg0610.tlg001 | Odysseus | 100% | 58% |
| Perseus | tlg0533.tlg003 | Epigrams | tlg0533.tlg004 | Epigrams and Fragments | 69% | 67% |

## Works in a current repo but not in OGA (44)

| Source | Work ID | Title | Author | Greek text in repo |
|---|---|---|---|---|
| Perseus | tlg0551.tlg001 | Proemium | Appianus of Alexandria | No |
| Perseus | tlg0557.tlg003a | Fragments | Epictetus | No |
| Perseus | tlg0638.tlg007 | De Gymnastica | Philostratus the Athenian | Yes |
| Perseus | tlg7000.tlg001 | Greek Anthology | Greek Anthology | Yes |
| First1K | heb0001.heb010 | Isaias | Hebrew Bible | No |
| First1K | tlg0087.tlg035 | De Figuris | Aelius Herodianus | Yes |
| First1K | tlg0594.tlg002 | De Figuris | Alexander Numenius | Yes |
| First1K | tlg0643.opp001 | Preface to Anonymi Londinensis ex Aristotelis iatricis Menoniis et aliis medicis eclogae | Anonymus Londinensis | No |
| First1K | tlg0643.opp002 | Epimetrum to Anonymi Londinensis ex Aristotelis iatricis Menoniis et aliis medicis eclogae | Anonymus Londinensis | No |
| First1K | tlg1286.tlg019 | Asclepius (verba Graeca solum) | Hermetica | No |
| First1K | tlg1413.tlg001 | On Unbelievable Stories | Heraclitus Paradoxographus | No |
| First1K | tlg2001.tlg043 | In Libros Aristotelis De Caelo Paraphrasis | Themistius | No |
| First1K | tlg2001.tlg044 | In Aristotelis Metaphysicorum | Themistius | No |
| First1K | tlg2042.tlg028 | Commentariorum Series In Evangelium Matthaei (Mt. 22.34-27.63) | Origen | No |
| First1K | tlg2959.tlg003 | De Resurrectione | Methodius | No |
| First1K | tlg2959.tlg004 | De Lepra Ad Sistelium | Methodius | No |
| First1K | tlg2959.tlg011 | In Genesim (In Catenis) | Methodius | No |
| First1K | tlg2959.tlg012 | Sermo De Simeone Et Anna [Sp.] | Methodius | No |
| First1K | tlg5028.tlg001 | Scholia in Isocratem (scholia vetera) | Scholia in Isocratem | Yes |
| PTA | pta0001.pta035 | Homilia in caecum natum | Severian of Gabala | Yes |
| PTA | pta0001.pta063 | De incarnatione | Severian of Gabala | No |
| PTA | pta0001.pta064 | De dogmate baptismoque | Severian of Gabala | No |
| PTA | pta0001.pta065 | De apostolis | Severian of Gabala | No |
| PTA | pta0001.pta066 | De pascha, deque catharis | Severian of Gabala | No |
| PTA | pta0001.pta067 | In illud: Libri aperti sunt | Severian of Gabala | No |
| PTA | pta0001.pta068 | In sanctum martyrem Acacium | Severian of Gabala | No |
| PTA | pta0001.pta069 | De aduentu domini super pullum | Severian of Gabala | No |
| PTA | pta0001.pta072 | Fragmenta in epistulas Pauli | Severian of Gabala | Yes |
| PTA | pta0001.pta073 | Homilia de nativitate | Severian of Gabala | No |
| PTA | pta0002.pta161 | In epistulam ad Colossenses homiliae 1-12 |  | Yes |
| PTA | pta0003.pta018 | Hypomnema de Psalmis | Eusebius of Caesarea | Yes |
| PTA | pta0003.pta019 | Prologi varii | Eusebius of Caesarea | Yes |
| PTA | pta0003.pta020 | Commentarii in Psalmos | Eusebius of Caesarea | Yes |
| PTA | pta0004.pta001 | Interpretatio in Danielem | Theodoret of Cyrrhus | Yes |
| PTA | pta0007.pta010 | Catholica in Psalmos | Origen | Yes |
| PTA | pta0007.pta011 | Prologi varii in Psalmos | Origen | Yes |
| PTA | pta0039.pta002 | In paralyticum | Anonymus (Pseudo-John Chrysostom) | Yes |
| PTA | pta0039.pta003 | In paralyticum | Anonymus (Pseudo-John Chrysostom) | Yes |
| PTA | pta0200.pta001 | Ecclesiastical History | John of Ephesus | No |
| PTA | pta9999.pta015 | Prayer of Manasseh B | Bible | No |
| PTA | pta9999.pta018 | Esdras 3 | Bible | No |
| PTA | pta9999.pta019 | Esdras 4 | Bible | No |
| PTA | pta9999.pta057 | Letter of Baruch A | Bible | No |
| PTA | pta9999.pta058 | Apocalypse of Baruch | Bible | No |

