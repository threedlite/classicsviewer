# Greek source works and English translations

Recorded 2026-11-04. No local repo was updated. Remote file lists came from the GitHub API, and changed remote files were downloaded to a temporary folder for checking.

## Summary

| Source | Local HEAD | Remote HEAD | Works | Works with English at local HEAD | Works with English at remote HEAD | English files at local HEAD | English files at remote HEAD | English files changed between heads |
|--------|------------|-------------|-------|----------------------------------|-----------------------------------|-----------------------------|------------------------------|-------------------------------------|
| Perseus (canonical-greekLit) | `c40e7a033ff4` | `282e6f5a3ec1` | 827 | 650 | 650 | 788 | 788 | 788 |
| First1KGreek | `20aa7c8df3b6` | `ed91552c5253` | 1105 | 43 | 43 | 43 | 43 | 1 |
| PTA (pta_data) | `fc6cee8ad983` | `524eb9763b11` | 208 | 5 | 5 | 6 | 6 | 6 |
| OGA v0.2.0 (see notes) | Zenodo v0.2.0 | Zenodo v0.2.0 | 1999 | 664 | 664 | 802 | 802 | 0 |

No work gains or loses an English translation between the local and remote heads in any source. English files did change between the heads, as the last column shows. No word count among the changed files moved by more than 2%, and 790 of the 795 kept the same count. The one Perseus file diff that was read (`tlg0012.tlg001.perseus-eng4`) showed markup changes such as a new citation structure.

A work can have more than one English file, so a file count can be higher than its work count.

## How this was decided

- A work is a `data/<author>/<work>/` directory. OGA works come from `urn_cts/texts/urn_cts.xml`.
- A work is marked Yes if it has a file named `*-eng*.xml` that its TEI or `__cts__.xml` marks as a translation.
- Yes means an English file exists. It does not mean the file covers the whole work.
- The same check ran on both heads. Files with other names were also searched for English translations, and none were found.
- Language is the `xml:lang` on the work in `__cts__.xml`, read at the local HEAD. Titles and authors also come from the local HEAD.

- Works are sorted by Greek file size, largest first, within each source. Works with no Greek file come last, in ID order.
- Greek file size is the largest Greek edition of the work at the local HEAD, in KB (1 KB = 1,000 bytes). It is the size of the XML file, so it includes markup and any notes. PTA manuscript transcriptions count as Greek editions when the metadata says so, and a `pta-grcBibex` file is the largest in some works, such as `pta0004.pta001`.
- OGA sizes are the edition OGA used, measured uncompressed in `original_Greek_files.zip`. `tlg0233.tlg001` and `tlg4036.tlg001` each appear twice in that zip with different sizes, and the larger size is used.

## Notes

- **OGA:** its annotated corpus has only Greek editions, so it contains no translations of its own. The OGA columns show whether the upstream snapshot in its `original_Greek_files.zip` has an English file for that work. That check uses filenames only, and those snapshots are older than the repo heads above.
- **OGA remote:** the latest Zenodo record is still 14206061 (v0.2.0), and the local zip has the same MD5 as that record. The GitHub repo `OperaGraecaAdnotata/OGA` (`a69d917dbe11`) has documentation and metadata but no corpus texts.
- **`tlg0527.tlg048` (First1KGreek):** `1st1K-eng1a` and `1st1K-eng1b` are commentary and were not counted. The work is still Yes because of `1st1K-eng1`.
- **`pta0200.pta001` (PTA):** `pta-com1` is an English commentary and was not counted. The work is still Yes because of `pta-eng1` and `pta-eng2`.
- **`tlg2022.tlg007`, `tlg009`, `tlg010`, `tlg011` (First1KGreek):** these are marked No. Their only files are named `1st1K-grc1`, but about 10% of their words are common English words. The start of `tlg007` is Greek with an apparatus, and the English may be notes. The other three were not read.
- **`tlg0013` (Perseus):** 23 English files are under 200 words. They are counted as translations.
- **Work directories with no text file, all marked No at both heads:** `tlg0032.tlg015` (Perseus) has only `.tracking.json` files, including one for `perseus-eng1`. `tlg0086.tlg034` (First1KGreek) has only `readme.txt`. `tlg0527.tlg030` (First1KGreek) has only `__cts__.xml`.
- **Works with no Greek file at the local HEAD:** Perseus has 55, of which 54 have only English files and one is `tlg0032.tlg015`. First1KGreek has 14 and PTA has 14. Their other files are in English, Latin, German, Syriac or Armenian, or they have no text file.
- **Blank cells:** a blank author, title or language means the metadata at the local HEAD did not give one.

## Perseus (canonical-greekLit)

| Work ID | Author | Title | Language | Greek file size (KB) | English at local HEAD | English at remote HEAD | English files at local HEAD | English files at remote HEAD |
|---------|--------|-------|----------|----------------------|-----------------------|------------------------|-----------------------------|------------------------------|
| tlg0008.tlg001 | Athenaeus of Naucratis | Deipnosophistae | grc | 6,361 | Yes | Yes | 1 | 1 |
| tlg0543.tlg001 | Polybius | Histories | grc | 5,521 | Yes | Yes | 1 | 1 |
| tlg0526.tlg001 | Flavius Josephus | Jewish Antiquities | grc | 5,023 | Yes | Yes | 1 | 1 |
| tlg0081.tlg001 | Dionysius of Halicarnassus | Antiquitates Romanae | grc | 4,424 | No | No | 0 | 0 |
| tlg4029.tlg001 | Procopius | De Bellis | grc | 3,784 | No | No | 0 | 0 |
| tlg0099.tlg001 | Strabo | Geography | grc | 3,783 | Yes | Yes | 2 | 2 |
| tlg2045.tlg001 | Nonnus of Panopolis | Dionysiaca | grc | 3,603 | No | No | 0 | 0 |
| tlg0385.tlg001 | Cassius Dio Cocceianus | Historia Romana | grc | 3,178 | No | No | 0 | 0 |
| tlg0060.tlg001 | Diodorus Siculus | Historical Library | grc | 3,067 | No | No | 0 | 0 |
| tlg0525.tlg001 | Pausanias | Description of Greece | grc | 2,988 | Yes | Yes | 1 | 1 |
| tlg0016.tlg001 | Herodotus | Histories | grc | 2,950 | Yes | Yes | 1 | 1 |
| tlg0003.tlg001 | Thucydides | History of the Peloponnesian War | grc | 2,841 | Yes | Yes | 4 | 4 |
| tlg0612.tlg001 | Dio Chrysostom | Orationes | grc | 2,606 | No | No | 0 | 0 |
| tlg0555.tlg004 | Clement of Alexandria | Stromata | grc | 2,314 | No | No | 0 | 0 |
| tlg0526.tlg004 | Flavius Josephus | The Jewish War | grc | 2,161 | Yes | Yes | 1 | 1 |
| tlg2040.tlg004 | Basil, Saint, Bishop of Caesarea | Epistulae | grc | 2,090 | No | No | 0 | 0 |
| tlg0012.tlg001 | Homer | Iliad | grc | 2,060 | Yes | Yes | 2 | 2 |
| tlg1799.tlg001 | Euclid | Elementa | grc | 1,958 | Yes | Yes | 1 | 1 |
| tlg2018.tlg002 | Eusebius of Caesarea | Ecclesiastical History | grc | 1,679 | No | No | 0 | 0 |
| tlg0004.tlg001 | Diogenes Laertius | Vitae philosophorum | grc | 1,660 | Yes | Yes | 1 | 1 |
| tlg0551.tlg017 | Appianus of Alexandria | Civil Wars | grc | 1,562 | Yes | Yes | 1 | 1 |
| tlg0012.tlg002 | Homer | Odyssey | grc | 1,560 | Yes | Yes | 2 | 2 |
| tlg0059.tlg034 | Plato | Laws | grc | 1,512 | Yes | Yes | 1 | 1 |
| tlg2046.tlg001 | Quintus Smyrnaeus | Fall of Troy | grc | 1,479 | No | No | 0 | 0 |
| tlg0007.tlg112 | Plutarch | Quaestiones Convivales | grc | 1,453 | Yes | Yes | 1 | 1 |
| tlg3135.tlg001 | Zonaras | Epitome historiarum (Vol. 1) | grc | 1,372 | No | No | 0 | 0 |
| tlg0545.tlg001 | Aelian | De Natura Animalium | grc | 1,368 | No | No | 0 | 0 |
| tlg0059.tlg030 | Plato | Republic | grc | 1,303 | Yes | Yes | 1 | 1 |
| tlg0557.tlg001 | Epictetus | Discourses | grc | 1,261 | Yes | Yes | 2 | 2 |
| tlg0074.tlg001 | Arrian | Ἀλεξάνδρου Ἀνάβασις | grc | 1,176 | No | No | 0 | 0 |
| tlg0032.tlg007 | Xenophon | Cyropaedia | grc | 1,125 | Yes | Yes | 1 | 1 |
| tlg0001.tlg001 | Apollonius Rhodius | Argonautica | grc | 1,088 | No | No | 0 | 0 |
| tlg0638.tlg001 | Philostratus the Athenian | Life of Apollonius of Tyana | grc | 1,068 | No | No | 0 | 0 |
| tlg0032.tlg001 | Xenophon | Hellenica | grc | 986 | Yes | Yes | 1 | 1 |
| tlg0086.tlg025 | Aristotle | Metaphysics | grc | 981 | Yes | Yes | 1 | 1 |
| tlg1389.tlg001 | Harpocration | Lexicon in decem oratores Atticos | grc | 941 | No | No | 0 | 0 |
| tlg2934.tlg066 | John of Damascus, Saint | Vita Barlaam et Joasaph | grc | 934 | No | No | 0 | 0 |
| tlg0086.tlg035 | Aristotle | Politics | grc | 918 | Yes | Yes | 1 | 1 |
| tlg0032.tlg006 | Xenophon | Anabasis | grc | 886 | Yes | Yes | 1 | 1 |
| tlg0086.tlg010 | Aristotle | Nicomachean Ethics | grc | 748 | Yes | Yes | 1 | 1 |
| tlg7000.tlg001 | Greek Anthology | Greek Anthology | grc | 745 | No | No | 0 | 0 |
| tlg0086.tlg038 | Aristotle | Rhetoric | grc | 712 | Yes | Yes | 1 | 1 |
| tlg0284.tlg046 | Aristides, Aelius | Orationes 46 | grc | 672 | No | No | 0 | 0 |
| tlg0532.tlg001 | Achilles Tatius | Leucippe and Clitophon | grc | 662 | No | No | 0 | 0 |
| tlg0023.tlg001 | Oppian | Halieutica | grc | 565 | No | No | 0 | 0 |
| tlg0545.tlg002 | Aelian | Varia Historia | grc | 559 | No | No | 0 | 0 |
| tlg4029.tlg002 | Procopius | Historia Arcana | grc | 554 | No | No | 0 | 0 |
| tlg0554.tlg001 | Chariton of Aphrodisias | De Chaerea et Callirhoe |  | 552 | No | No | 0 | 0 |
| tlg0032.tlg002 | Xenophon | Memorabilia | grc | 512 | Yes | Yes | 1 | 1 |
| tlg0363.tlg007 | Claudius Ptolemaeus | Tetrabiblos | grc | 505 | No | No | 0 | 0 |
| tlg0562.tlg001 | Marcus Aurelius | Ad Se Ipsum | grc | 493 | No | No | 0 | 0 |
| tlg0005.tlg001 | Theocritus | Εἰδύλλια | grc | 473 | No | No | 0 | 0 |
| tlg0059.tlg004 | Plato | Phaedo | grc | 466 | Yes | Yes | 1 | 1 |
| tlg0548.tlg001 | Apollodorus | Library | grc | 438 | Yes | Yes | 1 | 1 |
| tlg0057.tlg010 | Galen | De naturalibus facultatibus | grc | 417 | Yes | Yes | 1 | 1 |
| tlg0059.tlg023 | Plato | Gorgias | grc | 413 | Yes | Yes | 1 | 1 |
| tlg0638.tlg003 | Philostratus the Athenian | Lives of the Sophists | grc | 405 | No | No | 0 | 0 |
| tlg2003.tlg013 | Julian, Emperor of Rome | Epistolae | grc | 399 | No | No | 0 | 0 |
| tlg0059.tlg006 | Plato | Theaetetus | grc | 383 | Yes | Yes | 1 | 1 |
| tlg0284.tlg045 | Aristides, Aelius | Orationes 45 | grc | 381 | No | No | 0 | 0 |
| tlg0019.tlg004 | Aristophanes | Wasps | grc | 373 | No | No | 0 | 0 |
| tlg0284.tlg013 | Aristides, Aelius | Orationes 13 | grc | 371 | No | No | 0 | 0 |
| tlg0526.tlg003 | Flavius Josephus | Against Apion | grc | 369 | Yes | Yes | 1 | 1 |
| tlg0007.tlg047 | Plutarch | Alexander | grc | 365 | Yes | Yes | 1 | 1 |
| tlg0031.tlg003 | New Testament | Luke | grc | 362 | Yes | Yes | 1 | 1 |
| tlg0031.tlg005 | New Testament | Acts | grc | 358 | Yes | Yes | 1 | 1 |
| tlg0024.tlg001 | Oppian of Apamea | Cynegetica | grc | 357 | No | No | 0 | 0 |
| tlg0551.tlg009 | Appianus of Alexandria | Punic Wars | grc | 353 | Yes | Yes | 1 | 1 |
| tlg0007.tlg089 | Plutarch | De Iside et Osiride | grc | 347 | Yes | Yes | 2 | 2 |
| tlg0086.tlg009 | Aristotle | Eudemian Ethics | grc | 347 | Yes | Yes | 1 | 1 |
| tlg0551.tlg014 | Appianus of Alexandria | Mithridatic Wars | grc | 342 | Yes | Yes | 1 | 1 |
| tlg0284.tlg056 | Aristides, Aelius | Ars Rhetorica | grc | 336 | No | No | 0 | 0 |
| tlg0019.tlg006 | Aristophanes | Birds | grc | 335 | Yes | Yes | 1 | 1 |
| tlg0555.tlg001 | Clement of Alexandria | Protrepticus | grc | 333 | No | No | 0 | 0 |
| tlg0007.tlg045 | Plutarch | Pompey | grc | 329 | Yes | Yes | 1 | 1 |
| tlg0059.tlg031 | Plato | Timaeus | grc | 324 | Yes | Yes | 1 | 1 |
| tlg0059.tlg010 | Plato | Philebus | grc | 323 | Yes | Yes | 1 | 1 |
| tlg0026.tlg003 | Aeschines | Against Ctesiphon | grc | 322 | Yes | Yes | 1 | 1 |
| tlg0007.tlg081 | Plutarch | Regum et imperatorum apophthegmata | grc | 317 | Yes | Yes | 2 | 2 |
| tlg0019.tlg011 | Aristophanes | Wealth | grc | 316 | No | No | 0 | 0 |
| tlg0014.tlg019 | Demosthenes | On the False Embassy | grc | 315 | Yes | Yes | 1 | 1 |
| tlg0019.tlg009 | Aristophanes | Frogs | grc | 311 | No | No | 0 | 0 |
| tlg0014.tlg018 | Demosthenes | On the Crown | grc | 309 | Yes | Yes | 1 | 1 |
| tlg0638.tlg004 | Philostratus the Athenian | Heroicus | grc | 301 | No | No | 0 | 0 |
| tlg0031.tlg001 | New Testament | Matthew | grc | 298 | Yes | Yes | 1 | 1 |
| tlg0059.tlg008 | Plato | Statesman | grc | 298 | Yes | Yes | 1 | 1 |
| tlg0081.tlg006 | Dionysius of Halicarnassus | De Demosthene | grc | 296 | No | No | 0 | 0 |
| tlg0019.tlg001 | Aristophanes | Acharnians | grc | 296 | No | No | 0 | 0 |
| tlg0019.tlg010 | Aristophanes | Ecclesiazusae | grc | 295 | No | No | 0 | 0 |
| tlg1600.tlg001 | Philostratus Sophista | Imagines | grc | 294 | No | No | 0 | 0 |
| tlg0007.tlg082 | Plutarch | Apophthegmata Laconica | grc | 294 | Yes | Yes | 2 | 2 |
| tlg0059.tlg005 | Plato | Cratylus | grc | 293 | Yes | Yes | 1 | 1 |
| tlg0006.tlg016 | Euripides | Orestes | grc | 291 | Yes | Yes | 1 | 1 |
| tlg0561.tlg001 | Longus | Daphnis and Chloe | grc | 290 | No | No | 0 | 0 |
| tlg0006.tlg015 | Euripides | The Phoenician Women | grc | 289 | Yes | Yes | 1 | 1 |
| tlg0019.tlg003 | Aristophanes | Clouds | grc | 288 | Yes | Yes | 1 | 1 |
| tlg0059.tlg007 | Plato | Sophist | grc | 287 | Yes | Yes | 1 | 1 |
| tlg0007.tlg092 | Plutarch | De Defectu Oraculorum | grc | 283 | Yes | Yes | 2 | 2 |
| tlg0006.tlg014 | Euripides | Helen | grc | 281 | Yes | Yes | 1 | 1 |
| tlg0007.tlg058 | Plutarch | Antony | grc | 279 | Yes | Yes | 1 | 1 |
| tlg0006.tlg010 | Euripides | Ion | grc | 276 | Yes | Yes | 1 | 1 |
| tlg0627.tlg010 | Hippocrates | De articulis | grc | 275 | Yes | Yes | 1 | 1 |
| tlg0010.tlg019 | Isocrates | Antidosis | grc | 272 | Yes | Yes | 1 | 1 |
| tlg0081.tlg012 | Dionysius of Halicarnassus | De Compositione Verborum | grc | 271 | No | No | 0 | 0 |
| tlg0006.tlg018 | Euripides | Iphigenia in Aulis | grc | 271 | Yes | Yes | 1 | 1 |
| tlg0641.tlg001 | Xenophon of Ephesus | Ephesiaca | grc | 271 | No | No | 0 | 0 |
| tlg0526.tlg002 | Flavius Josephus | Life of Josephus | grc | 267 | Yes | Yes | 1 | 1 |
| tlg0094.tlg003 | Pseudo-Plutarch | Placita Philosophorum | grc | 266 | Yes | Yes | 1 | 1 |
| tlg0007.tlg113 | Plutarch | Amatorius | grc | 264 | Yes | Yes | 1 | 1 |
| tlg0086.tlg003 | Aristotle | Constitution of the Athenians | grc | 264 | No | No | 0 | 0 |
| tlg0031.tlg004 | New Testament | John | grc | 263 | Yes | Yes | 1 | 1 |
| tlg0019.tlg002 | Aristophanes | Knights | grc | 263 | No | No | 0 | 0 |
| tlg0059.tlg022 | Plato | Protagoras | grc | 259 | Yes | Yes | 1 | 1 |
| tlg0719.tlg002 | Aretaeus of Cappadocia | De causis et signis diuturnorum morborum libri duo | grc | 256 | Yes | Yes | 1 | 1 |
| tlg0059.tlg012 | Plato | Phaedrus | grc | 256 | Yes | Yes | 1 | 1 |
| tlg0032.tlg003 | Xenophon | Economics | grc | 253 | Yes | Yes | 1 | 1 |
| tlg0019.tlg005 | Aristophanes | Peace | grc | 252 | No | No | 0 | 0 |
| tlg0007.tlg050 | Plutarch | Cato the Younger | grc | 251 | Yes | Yes | 1 | 1 |
| tlg0019.tlg007 | Aristophanes | Lysistrata | grc | 250 | No | No | 0 | 0 |
| tlg0007.tlg084a | Plutarch | Quaestiones Romanae | grc | 248 | Yes | Yes | 2 | 2 |
| tlg0010.tlg021 | Isocrates | Panathenaicus | grc | 247 | Yes | Yes | 1 | 1 |
| tlg0007.tlg109 | Plutarch | De Genio Socratis | grc | 247 | Yes | Yes | 1 | 1 |
| tlg0059.tlg011 | Plato | Symposium | grc | 246 | Yes | Yes | 1 | 1 |
| tlg0006.tlg013 | Euripides | Iphigenia in Tauris | grc | 243 | Yes | Yes | 1 | 1 |
| tlg0033.tlg002 | Pindar | Pythian | grc | 243 | Yes | Yes | 1 | 1 |
| tlg0007.tlg048 | Plutarch | Caesar | grc | 240 | Yes | Yes | 1 | 1 |
| tlg0613.tlg001 | Demetrius of Phaleron | Libro de Elocutione | grc | 240 | No | No | 0 | 0 |
| tlg0011.tlg007 | Sophocles | Oedipus at Colonus | grc | 239 | Yes | Yes | 1 | 1 |
| tlg0341.tlg002 | Lycophron | Alexandra | grc | 239 | No | No | 0 | 0 |
| tlg0006.tlg005 | Euripides | Hippolytus | grc | 237 | Yes | Yes | 1 | 1 |
| tlg0019.tlg008 | Aristophanes | Thesmophoriazusae | grc | 237 | No | No | 0 | 0 |
| tlg0081.tlg010 | Dionysius of Halicarnassus | De Thucydide | grc | 235 | No | No | 0 | 0 |
| tlg0007.tlg118 | Plutarch | Praecepta gerendae reipublicae | grc | 234 | Yes | Yes | 2 | 2 |
| tlg0026.tlg001 | Aeschines | Against Timarchus | grc | 234 | Yes | Yes | 1 | 1 |
| tlg0006.tlg009 | Euripides | Heracles | grc | 234 | Yes | Yes | 1 | 1 |
| tlg0059.tlg036 | Plato | Letters | grc | 234 | Yes | Yes | 1 | 1 |
| tlg0059.tlg013 | Plato | Alcibiades 1 | grc | 232 | Yes | Yes | 1 | 1 |
| tlg0074.tlg002 | Arrian | Indica | grc | 232 | No | No | 0 | 0 |
| tlg0006.tlg003 | Euripides | Medea | grc | 231 | Yes | Yes | 1 | 1 |
| tlg0551.tlg007 | Appianus of Alexandria | Wars in Spain | grc | 228 | Yes | Yes | 1 | 1 |
| tlg0034.tlg001 | Lycurgus | Against Leocrates | grc | 226 | Yes | Yes | 1 | 1 |
| tlg0006.tlg017 | Euripides | Bacchae | grc | 225 | Yes | Yes | 1 | 1 |
| tlg0006.tlg012 | Euripides | Electra | grc | 224 | Yes | Yes | 1 | 1 |
| tlg0719.tlg003 | Aretaeus of Cappadocia | De curatione acutorum morborum libri duo | grc | 224 | Yes | Yes | 1 | 1 |
| tlg0026.tlg002 | Aeschines | On the Embassy | grc | 222 | Yes | Yes | 1 | 1 |
| tlg0007.tlg036 | Plutarch | Lucullus | grc | 221 | Yes | Yes | 1 | 1 |
| tlg0014.tlg021 | Demosthenes | Against Meidias | grc | 213 | Yes | Yes | 1 | 1 |
| tlg0058.tlg001 | Aeneas Tacticus | Poliorcetica | grc | 210 | No | No | 0 | 0 |
| tlg0031.tlg002 | New Testament | Mark | grc | 210 | Yes | Yes | 1 | 1 |
| tlg0014.tlg023 | Demosthenes | Against Aristocrates | grc | 210 | Yes | Yes | 1 | 1 |
| tlg0006.tlg011 | Euripides | The Trojan Women | grc | 210 | Yes | Yes | 1 | 1 |
| tlg0007.tlg138 | Plutarch | De communibus notitiis adversus Stoicos | grc | 209 | Yes | Yes | 1 | 1 |
| tlg0006.tlg006 | Euripides | Andromache | grc | 207 | Yes | Yes | 1 | 1 |
| tlg0007.tlg070 | Plutarch | Quomodo adulator ab amico internoscatur | grc | 207 | Yes | Yes | 2 | 2 |
| tlg0062.tlg063 | Lucian of Samosata | Hermotimus | grc | 207 | Yes | Yes | 2 | 2 |
| tlg0007.tlg051 | Plutarch | Agis and Cleomenes | grc | 207 | Yes | Yes | 1 | 1 |
| tlg0011.tlg004 | Sophocles | Oedipus Tyrannus | grc | 206 | Yes | Yes | 1 | 1 |
| tlg0560.tlg001 | Longinus | On the Sublime | grc | 204 | No | No | 0 | 0 |
| tlg0006.tlg007 | Euripides | Hecuba | grc | 204 | Yes | Yes | 1 | 1 |
| tlg0059.tlg021 | Plato | Euthydemus | grc | 203 | Yes | Yes | 1 | 1 |
| tlg0059.tlg009 | Plato | Parmenides | grc | 202 | Yes | Yes | 1 | 1 |
| tlg0006.tlg008 | Euripides | Suppliants | grc | 202 | Yes | Yes | 1 | 1 |
| tlg0085.tlg005 | Aeschylus | Agamemnon | grc | 201 | Yes | Yes | 2 | 2 |
| tlg0006.tlg002 | Euripides | Alcestis | grc | 201 | Yes | Yes | 1 | 1 |
| tlg0014.tlg024 | Demosthenes | Against Timocrates | grc | 199 | Yes | Yes | 1 | 1 |
| tlg0062.tlg066 | Lucian of Samosata | Dialogi mortuorum | grc | 199 | Yes | Yes | 2 | 2 |
| tlg0011.tlg005 | Sophocles | Electra | grc | 199 | Yes | Yes | 1 | 1 |
| tlg0031.tlg027 | New Testament | Revelation | grc | 198 | Yes | Yes | 1 | 1 |
| tlg0011.tlg006 | Sophocles | Philoctetes | grc | 196 | Yes | Yes | 1 | 1 |
| tlg0033.tlg001 | Pindar | Olympian | grc | 196 | Yes | Yes | 1 | 1 |
| tlg0648.tlg001 | Onasander | Strategicus | grc | 195 | No | No | 0 | 0 |
| tlg0551.tlg013 | Appianus of Alexandria | Syrian Wars | grc | 195 | Yes | Yes | 1 | 1 |
| tlg0653.tlg001 | Aratus Solensis | Phaenomena | grc | 193 | No | No | 0 | 0 |
| tlg0007.tlg031 | Plutarch | Caius Marius | grc | 192 | Yes | Yes | 1 | 1 |
| tlg0007.tlg060 | Plutarch | Dion | grc | 191 | Yes | Yes | 1 | 1 |
| tlg0007.tlg061 | Plutarch | Brutus | grc | 191 | Yes | Yes | 1 | 1 |
| tlg0007.tlg057 | Plutarch | Demetrius | grc | 190 | Yes | Yes | 1 | 1 |
| tlg0007.tlg068 | Plutarch | Quomodo adolescens poetas audire debeat | grc | 188 | Yes | Yes | 2 | 2 |
| tlg0007.tlg033 | Plutarch | Sulla | grc | 188 | Yes | Yes | 1 | 1 |
| tlg0086.tlg034 | Aristotle | Poetics | grc | 187 | Yes | Yes | 1 | 1 |
| tlg0007.tlg129 | Plutarch | De sollertia animalium | grc | 186 | Yes | Yes | 2 | 2 |
| tlg2003.tlg003 | Julian, Emperor of Rome | The Heroic Deeds of the Emperor Constantius, or on Kingship | grc | 186 | No | No | 0 | 0 |
| tlg0007.tlg126 | Plutarch | De Facie Quae in orbe Lunae Apparet | grc | 186 | Yes | Yes | 2 | 2 |
| tlg0027.tlg001 | Andocides | On the Mysteries | grc | 184 | Yes | Yes | 1 | 1 |
| tlg0011.tlg002 | Sophocles | Antigone | grc | 183 | Yes | Yes | 1 | 1 |
| tlg0007.tlg011 | Plutarch | Camillus | grc | 182 | Yes | Yes | 1 | 1 |
| tlg0007.tlg055 | Plutarch | Cicero | grc | 182 | Yes | Yes | 1 | 1 |
| tlg0011.tlg001 | Sophocles | Trachiniae | grc | 181 | Yes | Yes | 1 | 1 |
| tlg0007.tlg063 | Plutarch | Aratus | grc | 180 | Yes | Yes | 1 | 1 |
| tlg0007.tlg136 | Plutarch | De Stoicorum repugnantiis | grc | 179 | Yes | Yes | 1 | 1 |
| tlg0007.tlg044 | Plutarch | Agesilaus | grc | 179 | Yes | Yes | 1 | 1 |
| tlg0011.tlg003 | Sophocles | Ajax | grc | 178 | Yes | Yes | 1 | 1 |
| tlg0007.tlg107 | Plutarch | De Sera Numinis Vindicta | grc | 178 | Yes | Yes | 1 | 1 |
| tlg0199.tlg001 | Bacchylides | Epinicians | grc | 177 | Yes | Yes | 1 | 1 |
| tlg0007.tlg076 | Plutarch | Consolatio ad Apollonium | grc | 176 | Yes | Yes | 2 | 2 |
| tlg0007.tlg012 | Plutarch | Pericles | grc | 174 | Yes | Yes | 1 | 1 |
| tlg0006.tlg004 | Euripides | Heracleidae | grc | 174 | Yes | Yes | 1 | 1 |
| tlg0627.tlg006 | Hippocrates | De morbis popularibus | grc | 172 | Yes | Yes | 2 | 2 |
| tlg0007.tlg039 | Plutarch | Crassus | grc | 170 | Yes | Yes | 1 | 1 |
| tlg0007.tlg083 | Plutarch | Mulierum virtutes | grc | 170 | Yes | Yes | 2 | 2 |
| tlg0007.tlg015 | Plutarch | Alcibiades | grc | 169 | Yes | Yes | 1 | 1 |
| tlg0010.tlg011 | Isocrates | Panegyricus | grc | 169 | Yes | Yes | 1 | 1 |
| tlg2003.tlg001 | Julian, Emperor of Rome | Panegyric in Honor of the Emperor Constantinus | grc | 168 | No | No | 0 | 0 |
| tlg0007.tlg091 | Plutarch | De Pythiae oraculis | grc | 167 | Yes | Yes | 2 | 2 |
| tlg0006.tlg001 | Euripides | Cyclops | grc | 166 | Yes | Yes | 1 | 1 |
| tlg0007.tlg030 | Plutarch | Pyrrhus | grc | 165 | Yes | Yes | 1 | 1 |
| tlg0062.tlg012 | Lucian of Samosata | Verae historiae | grc | 163 | Yes | Yes | 3 | 3 |
| tlg0627.tlg012 | Hippocrates | Aphorismi | grc | 163 | Yes | Yes | 1 | 1 |
| tlg0059.tlg024 | Plato | Meno | grc | 162 | Yes | Yes | 1 | 1 |
| tlg0006.tlg019 | Euripides | Rhesus | grc | 161 | Yes | Yes | 2 | 2 |
| tlg0007.tlg087 | Plutarch | De Alexandri magni fortuna aut virtute | grc | 158 | Yes | Yes | 2 | 2 |
| tlg0007.tlg079 | Plutarch | Septem sapientium convivium | grc | 157 | Yes | Yes | 2 | 2 |
| tlg0033.tlg003 | Pindar | Nemean | grc | 157 | Yes | Yes | 1 | 1 |
| tlg0007.tlg019 | Plutarch | Aemilius Paulus | grc | 156 | Yes | Yes | 1 | 1 |
| tlg2003.tlg017 | Julian, Emperor of Rome | Κατὰ Γαλιλαίων | grc | 156 | No | No | 0 | 0 |
| tlg0007.tlg004 | Plutarch | Lycurgus | grc | 156 | Yes | Yes | 1 | 1 |
| tlg0032.tlg004 | Xenophon | Symposium | grc | 155 | Yes | Yes | 1 | 1 |
| tlg0007.tlg021 | Plutarch | Pelopidas | grc | 155 | Yes | Yes | 1 | 1 |
| tlg0074.tlg005 | Arrian | Tactica | grc | 155 | No | No | 0 | 0 |
| tlg0014.tlg020 | Demosthenes | Against Leptines | grc | 153 | Yes | Yes | 1 | 1 |
| tlg0062.tlg044 | Lucian of Samosata | Toxaris vel amicitia | grc | 152 | Yes | Yes | 3 | 3 |
| tlg0548.tlg002 | Apollodorus | Epitome | grc | 152 | Yes | Yes | 1 | 1 |
| tlg0007.tlg016 | Plutarch | Caius Marcius Coriolanus | grc | 151 | Yes | Yes | 1 | 1 |
| tlg0085.tlg003 | Aeschylus | Prometheus Bound | grc | 151 | Yes | Yes | 1 | 1 |
| tlg0029.tlg004 | Dinarchus | Against Demosthenes | grc | 151 | Yes | Yes | 1 | 1 |
| tlg0007.tlg002 | Plutarch | Romulus | grc | 151 | Yes | Yes | 1 | 1 |
| tlg0284.tlg054 | Aristides, Aelius | Orationes 54 | grc | 149 | No | No | 0 | 0 |
| tlg0007.tlg018 | Plutarch | Timoleon | grc | 149 | Yes | Yes | 1 | 1 |
| tlg0007.tlg038 | Plutarch | Nicias | grc | 148 | Yes | Yes | 1 | 1 |
| tlg0007.tlg140 | Plutarch | Adversus Coloten | grc | 148 | Yes | Yes | 1 | 1 |
| tlg0007.tlg139 | Plutarch | Non Posse Suaviter Vivi Secundum Epicurum | grc | 148 | Yes | Yes | 1 | 1 |
| tlg0031.tlg006 | New Testament | Romans | grc | 147 | Yes | Yes | 1 | 1 |
| tlg0627.tlg009 | Hippocrates | De fracturis | grc | 146 | Yes | Yes | 1 | 1 |
| tlg0719.tlg001 | Aretaeus of Cappadocia | De causis et signis acutorum morborum libri duo | grc | 146 | Yes | Yes | 1 | 1 |
| tlg0284.tlg049 | Aristides, Aelius | Orationes 49 | grc | 144 | No | No | 0 | 0 |
| tlg0007.tlg123 | Plutarch | De Heroditi malignate | grc | 144 | Yes | Yes | 1 | 1 |
| tlg0007.tlg007 | Plutarch | Solon | grc | 142 | Yes | Yes | 1 | 1 |
| tlg0007.tlg117 | Plutarch | An seni respublica gerenda sit | grc | 142 | Yes | Yes | 2 | 2 |
| tlg0007.tlg121 | Plutarch | Vitae decem oratorum | grc | 142 | Yes | Yes | 2 | 2 |
| tlg0007.tlg022 | Plutarch | Marcellus | grc | 142 | Yes | Yes | 1 | 1 |
| tlg0085.tlg006 | Aeschylus | Libation Bearers | grc | 142 | Yes | Yes | 1 | 1 |
| tlg0007.tlg052 | Plutarch | Tiberius and Caius Gracchus | grc | 140 | Yes | Yes | 1 | 1 |
| tlg0551.tlg008 | Appianus of Alexandria | Hannibalic War | grc | 139 | Yes | Yes | 1 | 1 |
| tlg0085.tlg001 | Aeschylus | Supplices | grc | 139 | Yes | Yes | 1 | 1 |
| tlg0007.tlg024 | Plutarch | Aristides | grc | 138 | Yes | Yes | 1 | 1 |
| tlg0093.tlg009 | Theophrastus | Characters | grc | 138 | No | No | 0 | 0 |
| tlg0555.tlg006 | Clement of Alexandria | Quis Dis Salvetur | grc | 137 | No | No | 0 | 0 |
| tlg0031.tlg007 | New Testament | 1 Corinthians | grc | 137 | Yes | Yes | 1 | 1 |
| tlg0014.tlg062 | Demosthenes | Exordia | grc | 136 | Yes | Yes | 1 | 1 |
| tlg0010.tlg020 | Isocrates | To Philip | grc | 136 | Yes | Yes | 1 | 1 |
| tlg0007.tlg134 | Plutarch | De animae procreatione in Timaeo | grc | 135 | Yes | Yes | 1 | 1 |
| tlg0007.tlg032 | Plutarch | Lysander | grc | 135 | Yes | Yes | 1 | 1 |
| tlg0007.tlg010 | Plutarch | Themistocles | grc | 135 | Yes | Yes | 1 | 1 |
| tlg0032.tlg014 | Xenophon | On Hunting | grc | 135 | Yes | Yes | 1 | 1 |
| tlg0007.tlg025 | Plutarch | Marcus Cato | grc | 134 | Yes | Yes | 1 | 1 |
| tlg0284.tlg048 | Aristides, Aelius | Orationes 48 | grc | 134 | No | No | 0 | 0 |
| tlg0085.tlg004 | Aeschylus | Seven Against Thebes | grc | 133 | Yes | Yes | 1 | 1 |
| tlg0020.tlg001 | Hesiod | Theogony | grc | 133 | Yes | Yes | 1 | 1 |
| tlg0007.tlg077 | Plutarch | De tuenda sanitate praecepta | grc | 133 | Yes | Yes | 2 | 2 |
| tlg0007.tlg097 | Plutarch | De fraterno amore | grc | 132 | Yes | Yes | 2 | 2 |
| tlg0085.tlg007 | Aeschylus | Eumenides | grc | 131 | Yes | Yes | 1 | 1 |
| tlg0059.tlg025 | Plato | Greater Hippias | grc | 130 | Yes | Yes | 1 | 1 |
| tlg0014.tlg059 | Demosthenes | Theomnestus and Apollodorus Against Neaera | grc | 130 | Yes | Yes | 1 | 1 |
| tlg0062.tlg069 | Lucian of Samosata | Dialogi meretricii | grc | 129 | Yes | Yes | 2 | 2 |
| tlg0007.tlg049 | Plutarch | Phocion | grc | 128 | Yes | Yes | 1 | 1 |
| tlg0007.tlg013 | Plutarch | Fabius Maximus | grc | 128 | Yes | Yes | 1 | 1 |
| tlg0062.tlg068 | Lucian of Samosata | Dialogi deorum | grc | 128 | Yes | Yes | 2 | 2 |
| tlg0010.tlg017 | Isocrates | On the Peace | grc | 127 | Yes | Yes | 1 | 1 |
| tlg0007.tlg001 | Plutarch | Theseus | grc | 126 | Yes | Yes | 1 | 1 |
| tlg0028.tlg005 | Antiphon | On the murder of Herodes | grc | 126 | Yes | Yes | 1 | 1 |
| tlg2003.tlg007 | Julian, Emperor of Rome | To the Cynic Heracleios | grc | 123 | No | No | 0 | 0 |
| tlg0007.tlg005 | Plutarch | Numa | grc | 123 | Yes | Yes | 1 | 1 |
| tlg0007.tlg084b | Plutarch | Quaestiones Graecae | grc | 122 | Yes | Yes | 2 | 2 |
| tlg2003.tlg012 | Julian, Emperor of Rome | Misopogon | grc | 121 | No | No | 0 | 0 |
| tlg0094.tlg002 | Pseudo-Plutarch | De musica | grc | 121 | Yes | Yes | 1 | 1 |
| tlg0059.tlg002 | Plato | Apology | grc | 120 | Yes | Yes | 1 | 1 |
| tlg0031.tlg019 | New Testament | Hebrews | grc | 119 | Yes | Yes | 1 | 1 |
| tlg1216.tlg001 | Barnabae Epistula | The Epistle of Barnabas | grc | 119 | Yes | Yes | 1 | 1 |
| tlg0059.tlg018 | Plato | Charmides | grc | 119 | Yes | Yes | 1 | 1 |
| tlg0007.tlg096 | Plutarch | De Tranquillitate Animi | grc | 118 | Yes | Yes | 2 | 2 |
| tlg0059.tlg019 | Plato | Laches | grc | 118 | Yes | Yes | 1 | 1 |
| tlg0062.tlg045 | Lucian of Samosata | De saltatione | grc | 117 | Yes | Yes | 2 | 2 |
| tlg0284.tlg053 | Aristides, Aelius | Orationes 53 | grc | 116 | No | No | 0 | 0 |
| tlg0062.tlg030 | Lucian of Samosata | De parasito sive artem esse parasiticam | grc | 115 | Yes | Yes | 2 | 2 |
| tlg0719.tlg004 | Aretaeus of Cappadocia | De curatione diuturnorum morborum libri duo | grc | 113 | Yes | Yes | 1 | 1 |
| tlg0284.tlg014 | Aristides, Aelius | Orationes 14 | grc | 112 | No | No | 0 | 0 |
| tlg0655.tlg001 | Parthenius of Nicaea | Narrationes Amatoriae | grc | 111 | No | No | 0 | 0 |
| tlg0647.tlg001 | Tryphiodorus | The Taking of Ilios | grc | 111 | No | No | 0 | 0 |
| tlg0032.tlg009 | Xenophon | Agesilaus | grc | 111 | Yes | Yes | 1 | 1 |
| tlg0062.tlg053 | Lucian of Samosata | Quomodo historia conscribenda sit | grc | 111 | Yes | Yes | 2 | 2 |
| tlg0081.tlg003 | Dionysius of Halicarnassus | De Lysia | grc | 110 | No | No | 0 | 0 |
| tlg0007.tlg064 | Plutarch | Artaxerxes | grc | 110 | Yes | Yes | 1 | 1 |
| tlg0007.tlg101 | Plutarch | De Garrulitate | grc | 109 | Yes | Yes | 2 | 2 |
| tlg0007.tlg085 | Plutarch | Parallela minora | grc | 109 | Yes | Yes | 2 | 2 |
| tlg0062.tlg038 | Lucian of Samosata | Alexander | grc | 109 | Yes | Yes | 2 | 2 |
| tlg0062.tlg025 | Lucian of Samosata | Piscator | grc | 108 | Yes | Yes | 2 | 2 |
| tlg0007.tlg067 | Plutarch | De liberis educandis | grc | 108 | Yes | Yes | 2 | 2 |
| tlg0007.tlg094 | Plutarch | De Virtute Morali | grc | 108 | Yes | Yes | 2 | 2 |
| tlg0062.tlg018 | Lucian of Samosata | Juppiter Tragoedus | grc | 107 | Yes | Yes | 3 | 3 |
| tlg0638.tlg007 | Philostratus the Athenian | De Gymnastica | grc | 106 | No | No | 0 | 0 |
| tlg0007.tlg054 | Plutarch | Demosthenes | grc | 106 | Yes | Yes | 1 | 1 |
| tlg2003.tlg011 | Julian, Emperor of Rome | Hymn to King Helios Dedicated to Sallust | grc | 106 | No | No | 0 | 0 |
| tlg0059.tlg020 | Plato | Lysis | grc | 106 | Yes | Yes | 1 | 1 |
| tlg0638.tlg006 | Philostratus the Athenian | Epistulae et dialexeis | grc | 105 | No | No | 0 | 0 |
| tlg0085.tlg002 | Aeschylus | Persians | grc | 105 | Yes | Yes | 1 | 1 |
| tlg0007.tlg095 | Plutarch | De cohibenda ira | grc | 104 | Yes | Yes | 2 | 2 |
| tlg0007.tlg042 | Plutarch | Sertorius | grc | 104 | Yes | Yes | 1 | 1 |
| tlg0086.tlg029 | Aristotle | Economics | grc | 103 | Yes | Yes | 1 | 1 |
| tlg0062.tlg033 | Lucian of Samosata | De mercede | grc | 103 | Yes | Yes | 2 | 2 |
| tlg0032.tlg013 | Xenophon | On the Art of Horsemanship | grc | 102 | Yes | Yes | 1 | 1 |
| tlg0284.tlg026 | Aristides, Aelius | Orationes 26 | grc | 101 | No | No | 0 | 0 |
| tlg0007.tlg090 | Plutarch | De E apud Delphos | grc | 101 | Yes | Yes | 2 | 2 |
| tlg0540.tlg012 | Lysias | Against Eratosthenes | grc | 101 | Yes | Yes | 1 | 1 |
| tlg0627.tlg002 | Hippocrates | De aere, aquis, locis | grc | 100 | Yes | Yes | 2 | 2 |
| tlg0010.tlg016 | Isocrates | Archidamus | grc | 99 | Yes | Yes | 1 | 1 |
| tlg2003.tlg002 | Julian, Emperor of Rome | Panegyric on the Empress Eusebia | grc | 99 | No | No | 0 | 0 |
| tlg2003.tlg010 | Julian, Emperor of Rome | The Caesars | grc | 99 | No | No | 0 | 0 |
| tlg0007.tlg065 | Plutarch | Galba | grc | 99 | Yes | Yes | 1 | 1 |
| tlg0033.tlg004 | Pindar | Isthmean | grc | 98 | Yes | Yes | 1 | 1 |
| tlg0007.tlg035 | Plutarch | Cimon | grc | 98 | Yes | Yes | 1 | 1 |
| tlg0062.tlg022 | Lucian of Samosata | Timon | grc | 98 | Yes | Yes | 2 | 2 |
| tlg0007.tlg086 | Plutarch | De fortuna Romanorum | grc | 98 | Yes | Yes | 2 | 2 |
| tlg0556.tlg001 | Asclepiodotus | Tactica | grc | 97 | No | No | 0 | 0 |
| tlg0540.tlg013 | Lysias | Against Agoratus | grc | 97 | Yes | Yes | 1 | 1 |
| tlg0074.tlg003 | Arrian | Cynegeticus | grc | 97 | No | No | 0 | 0 |
| tlg0007.tlg008 | Plutarch | Publicola | grc | 97 | Yes | Yes | 1 | 1 |
| tlg0062.tlg031 | Lucian of Samosata | Philopseudes sive incredulus | grc | 96 | Yes | Yes | 2 | 2 |
| tlg0007.tlg133 | Plutarch | Platonicae quaestiones | grc | 95 | Yes | Yes | 1 | 1 |
| tlg0062.tlg034 | Lucian of Samosata | Anacharsis | grc | 95 | Yes | Yes | 2 | 2 |
| tlg0652.tlg001 | Philostratus Minor | Imagines | grc | 93 | No | No | 0 | 0 |
| tlg0031.tlg008 | New Testament | 2 Corinthians | grc | 92 | Yes | Yes | 1 | 1 |
| tlg0014.tlg025 | Demosthenes | Against Aristogeiton I | grc | 91 | Yes | Yes | 1 | 1 |
| tlg0020.tlg002 | Hesiod | Works and Days | grc | 91 | Yes | Yes | 1 | 1 |
| tlg0007.tlg071 | Plutarch | Quomodo quis suos in virtute sentiat profectus | grc | 91 | Yes | Yes | 2 | 2 |
| tlg0032.tlg008 | Xenophon | Hiero | grc | 91 | Yes | Yes | 1 | 1 |
| tlg0007.tlg110 | Plutarch | De exilio | grc | 91 | Yes | Yes | 1 | 1 |
| tlg0081.tlg004 | Dionysius of Halicarnassus | De Isocrate | grc | 91 | No | No | 0 | 0 |
| tlg0062.tlg019 | Lucian of Samosata | Gallus | grc | 90 | Yes | Yes | 3 | 3 |
| tlg0007.tlg028 | Plutarch | Titus Flamininus | grc | 90 | Yes | Yes | 1 | 1 |
| tlg0062.tlg041 | Lucian of Samosata | De Syria dea | grc | 90 | Yes | Yes | 1 | 1 |
| tlg0062.tlg026 | Lucian of Samosata | Bis accusatus sive tribunalia | grc | 89 | Yes | Yes | 2 | 2 |
| tlg0032.tlg012 | Xenophon | On the Cavalry Commander | grc | 89 | Yes | Yes | 1 | 1 |
| tlg0007.tlg027 | Plutarch | Philopoemen | grc | 89 | Yes | Yes | 1 | 1 |
| tlg0059.tlg035 | Plato | Epinomis | grc | 88 | Yes | Yes | 1 | 1 |
| tlg0014.tlg043 | Demosthenes | Against Macartatus | grc | 88 | Yes | Yes | 1 | 1 |
| tlg0014.tlg063 | Demosthenes | Letters | grc | 88 | Yes | Yes | 1 | 1 |
| tlg0059.tlg001 | Plato | Euthyphro | grc | 88 | Yes | Yes | 1 | 1 |
| tlg0007.tlg069 | Plutarch | De recta ratione audiendi | grc | 87 | Yes | Yes | 2 | 2 |
| tlg0284.tlg042 | Aristides, Aelius | Orationes 42 | grc | 85 | No | No | 0 | 0 |
| tlg0007.tlg041 | Plutarch | Eumenes | grc | 85 | Yes | Yes | 1 | 1 |
| tlg0557.tlg002 | Epictetus | The Handbook | grc | 85 | Yes | Yes | 2 | 2 |
| tlg0062.tlg065 | Lucian of Samosata | Navigium | grc | 84 | Yes | Yes | 2 | 2 |
| tlg2003.tlg009 | Julian, Emperor of Rome | To the Uneducated Cynics | grc | 83 | No | No | 0 | 0 |
| tlg0062.tlg021 | Lucian of Samosata | Icaromenippus | grc | 83 | Yes | Yes | 2 | 2 |
| tlg0017.tlg003 | Isaeus | On The Estate Of Pyrrhus | grc | 82 | Yes | Yes | 1 | 1 |
| tlg2040.tlg002 | Basil, Saint, Bishop of Caesarea | De legendis gentilium libris | grc | 82 | No | No | 0 | 0 |
| tlg0627.tlg004 | Hippocrates | De diaeta in morbis acutis | grc | 82 | Yes | Yes | 1 | 1 |
| tlg0284.tlg034 | Aristides, Aelius | Orationes 34 | grc | 82 | No | No | 0 | 0 |
| tlg0014.tlg045 | Demosthenes | Against Stephanus I | grc | 82 | Yes | Yes | 1 | 1 |
| tlg2003.tlg008 | Julian, Emperor of Rome | Hymn to the Mother of the Gods | grc | 81 | No | No | 0 | 0 |
| tlg0284.tlg033 | Aristides, Aelius | Orationes 33 | grc | 78 | No | No | 0 | 0 |
| tlg0032.tlg010 | Xenophon | Constitution of the Lacedaimonians | grc | 78 | Yes | Yes | 1 | 1 |
| tlg0007.tlg106 | Plutarch | De Se Ipsum Citra Invidiam Laudando | grc | 78 | Yes | Yes | 1 | 1 |
| tlg0062.tlg015 | Lucian of Samosata | Symposium | grc | 77 | Yes | Yes | 2 | 2 |
| tlg0014.tlg022 | Demosthenes | Against Androtion | grc | 77 | Yes | Yes | 1 | 1 |
| tlg0014.tlg047 | Demosthenes | Against Evergus and Mnesibulus | grc | 76 | Yes | Yes | 1 | 1 |
| tlg0081.tlg005 | Dionysius of Halicarnassus | De Isaeo | grc | 76 | No | No | 0 | 0 |
| tlg0074.tlg004 | Arrian | Periplus Ponti Euxini | grc | 76 | No | No | 0 | 0 |
| tlg0062.tlg055 | Lucian of Samosata | Saturnalia | grc | 76 | Yes | Yes | 2 | 2 |
| tlg0010.tlg018 | Isocrates | Areopagiticus | grc | 76 | Yes | Yes | 1 | 1 |
| tlg0627.tlg005 | Hippocrates | De diaeta acutorum | grc | 76 | No | No | 0 | 0 |
| tlg0010.tlg015 | Isocrates | Evagoras | grc | 76 | Yes | Yes | 1 | 1 |
| tlg0627.tlg001 | Hippocrates | De prisca medicina | grc | 75 | Yes | Yes | 2 | 2 |
| tlg0007.tlg127 | Plutarch | De primo frigido | grc | 75 | Yes | Yes | 2 | 2 |
| tlg0062.tlg052 | Lucian of Samosata | Abdicatus | grc | 75 | Yes | Yes | 2 | 2 |
| tlg0284.tlg024 | Aristides, Aelius | Orationes 24 | grc | 73 | No | No | 0 | 0 |
| tlg0028.tlg006 | Antiphon | On the Choreutes | grc | 73 | Yes | Yes | 1 | 1 |
| tlg0059.tlg014 | Plato | Alcibiades 2 | grc | 73 | Yes | Yes | 1 | 1 |
| tlg0059.tlg026 | Plato | Lesser Hippias | grc | 72 | Yes | Yes | 1 | 1 |
| tlg0007.tlg102 | Plutarch | De curiositate | grc | 72 | Yes | Yes | 2 | 2 |
| tlg0059.tlg028 | Plato | Menexenus | grc | 72 | Yes | Yes | 1 | 1 |
| tlg0551.tlg012 | Appianus of Alexandria | Illyrian Wars | grc | 72 | Yes | Yes | 1 | 1 |
| tlg0013.tlg004 | Homeric Hymns | Hymn 4 to Hermes | grc | 71 | Yes | Yes | 1 | 1 |
| tlg0062.tlg067 | Lucian of Samosata | Dialogi Marini | grc | 71 | Yes | Yes | 2 | 2 |
| tlg0627.tlg003 | Hippocrates | Prognosticon | grc | 71 | Yes | Yes | 1 | 1 |
| tlg0007.tlg108 | Plutarch | De Fato | grc | 71 | Yes | Yes | 1 | 1 |
| tlg0540.tlg002 | Lysias | Funeral Oration | grc | 71 | Yes | Yes | 1 | 1 |
| tlg0059.tlg032 | Plato | Critias | grc | 70 | Yes | Yes | 1 | 1 |
| tlg0627.tlg011 | Hippocrates | Vectiarius | grc | 70 | Yes | Yes | 1 | 1 |
| tlg0007.tlg125 | Plutarch | Quaestiones Naturales | grc | 70 | Yes | Yes | 1 | 1 |
| tlg0062.tlg016 | Lucian of Samosata | Cataplus | grc | 70 | Yes | Yes | 3 | 3 |
| tlg0284.tlg043 | Aristides, Aelius | Orationes 43 | grc | 70 | No | No | 0 | 0 |
| tlg0007.tlg078 | Plutarch | Conjugalia Praecepta | grc | 70 | Yes | Yes | 2 | 2 |
| tlg0062.tlg042 | Lucian of Samosata | De Morte Peregrini | grc | 70 | Yes | Yes | 2 | 2 |
| tlg0013.tlg003 | Homeric Hymns | Hymn 3 to Delian and Pythian Apollo | grc | 69 | Yes | Yes | 1 | 1 |
| tlg0081.tlg015 | Dionysius of Halicarnassus | Epistula ad Pompeium Geminum | grc | 69 | No | No | 0 | 0 |
| tlg2003.tlg005 | Julian, Emperor of Rome | Letter to the Senate and the People of Athens | grc | 69 | No | No | 0 | 0 |
| tlg0062.tlg024 | Lucian of Samosata | Vitarum auctio | grc | 69 | Yes | Yes | 3 | 3 |
| tlg0017.tlg006 | Isaeus | On the Estate of Philoctemon | grc | 69 | Yes | Yes | 1 | 1 |
| tlg0030.tlg003 | Hyperides | Against Athenogenes | grc | 69 | Yes | Yes | 1 | 1 |
| tlg0007.tlg104 | Plutarch | De Vitioso Pudore | grc | 68 | Yes | Yes | 1 | 1 |
| tlg0062.tlg023 | Lucian of Samosata | Contemplantes | grc | 68 | Yes | Yes | 2 | 2 |
| tlg0007.tlg080 | Plutarch | De Superstitione | grc | 68 | Yes | Yes | 2 | 2 |
| tlg0007.tlg088 | Plutarch | De gloria Atheniensium | grc | 68 | Yes | Yes | 2 | 2 |
| tlg0059.tlg027 | Plato | Ion | grc | 68 | Yes | Yes | 1 | 1 |
| tlg0014.tlg058 | Demosthenes | Against Theocrines | grc | 67 | Yes | Yes | 1 | 1 |
| tlg0284.tlg023 | Aristides, Aelius | Orationes 23 | grc | 67 | No | No | 0 | 0 |
| tlg0007.tlg066 | Plutarch | Otho | grc | 66 | Yes | Yes | 1 | 1 |
| tlg0059.tlg003 | Plato | Crito | grc | 66 | Yes | Yes | 1 | 1 |
| tlg0014.tlg057 | Demosthenes | Against Eubulides | grc | 65 | Yes | Yes | 1 | 1 |
| tlg0014.tlg027 | Demosthenes | Against Aphobus I | grc | 65 | Yes | Yes | 1 | 1 |
| tlg0013.tlg002 | Homeric Hymns | Hymn 2 to Demeter | grc | 65 | Yes | Yes | 1 | 1 |
| tlg0014.tlg050 | Demosthenes | Apollodorus Against Polycles | grc | 65 | Yes | Yes | 1 | 1 |
| tlg0627.tlg007 | Hippocrates | De capitis vulneribus | grc | 64 | Yes | Yes | 1 | 1 |
| tlg0014.tlg010 | Demosthenes | Fourth Philippic | grc | 64 | Yes | Yes | 1 | 1 |
| tlg0062.tlg007 | Lucian of Samosata | Nigrinus | grc | 64 | Yes | Yes | 2 | 2 |
| tlg0533.tlg004 | Callimachus | Epigrams and Fragments | grc | 64 | No | No | 0 | 0 |
| tlg4081.tlg001 | Colluthus of Lycopolis | The Rape of Helen | grc | 64 | No | No | 0 | 0 |
| tlg0540.tlg019 | Lysias | On the Property of Aristophanes | grc | 63 | Yes | Yes | 1 | 1 |
| tlg0627.tlg027 | Hippocrates | De morbo sacro | grc | 63 | Yes | Yes | 1 | 1 |
| tlg0081.tlg009 | Dionysius of Halicarnassus | De Dinarcho | grc | 62 | No | No | 0 | 0 |
| tlg0017.tlg011 | Isaeus | On the Estate of Hagnias | grc | 62 | Yes | Yes | 1 | 1 |
| tlg0010.tlg014 | Isocrates | Nicocles or the Cyprians | grc | 62 | Yes | Yes | 1 | 1 |
| tlg0010.tlg009 | Isocrates | Helen | grc | 62 | Yes | Yes | 1 | 1 |
| tlg0010.tlg002 | Isocrates | Against Callimachus | grc | 62 | Yes | Yes | 1 | 1 |
| tlg0027.tlg004 | Andocides | Against Alcibiades | grc | 62 | Yes | Yes | 1 | 1 |
| tlg0199.tlg002 | Bacchylides | Dithyrambs | grc | 61 | Yes | Yes | 1 | 1 |
| tlg0017.tlg005 | Isaeus | On the Estate of Dicaeogenes | grc | 61 | Yes | Yes | 1 | 1 |
| tlg0014.tlg009 | Demosthenes | Third Philippic | grc | 61 | Yes | Yes | 1 | 1 |
| tlg0014.tlg044 | Demosthenes | Against Leochares | grc | 61 | Yes | Yes | 1 | 1 |
| tlg0014.tlg049 | Demosthenes | Apollodorus Against Timotheus | grc | 61 | Yes | Yes | 1 | 1 |
| tlg0030.tlg005 | Hyperides | Against Demosthenes | grc | 61 | Yes | Yes | 1 | 1 |
| tlg0014.tlg008 | Demosthenes | On the Chersonese | grc | 60 | Yes | Yes | 1 | 1 |
| tlg0032.tlg011 | Xenophon | Ways and Means | grc | 60 | Yes | Yes | 1 | 1 |
| tlg0284.tlg030 | Aristides, Aelius | Orationes 30 | grc | 60 | No | No | 0 | 0 |
| tlg0551.tlg011 | Appianus of Alexandria | Macedonian Affairs | grc | 60 | Yes | Yes | 1 | 1 |
| tlg0062.tlg049 | Lucian of Samosata | Pseudologista | grc | 60 | Yes | Yes | 1 | 1 |
| tlg0533.tlg018 | Callimachus | Hymn to Delos | grc | 60 | No | No | 0 | 0 |
| tlg0533.tlg003 | Callimachus | Epigrams | grc | 60 | No | No | 0 | 0 |
| tlg0027.tlg003 | Andocides | On the Peace with Sparta | grc | 59 | Yes | Yes | 1 | 1 |
| tlg0284.tlg044 | Aristides, Aelius | Orationes 44 | grc | 59 | No | No | 0 | 0 |
| tlg0284.tlg027 | Aristides, Aelius | Orationes 27 | grc | 58 | No | No | 0 | 0 |
| tlg0017.tlg008 | Isaeus | On The Estate of Ciron | grc | 58 | Yes | Yes | 1 | 1 |
| tlg0007.tlg072 | Plutarch | De capienda ex inimicis utilitate | grc | 58 | Yes | Yes | 2 | 2 |
| tlg0010.tlg005 | Isocrates | Trapeziticus | grc | 58 | Yes | Yes | 1 | 1 |
| tlg0062.tlg043 | Lucian of Samosata | Fugitivi | grc | 58 | Yes | Yes | 2 | 2 |
| tlg0062.tlg028 | Lucian of Samosata | Adversus indoctum et libros multos ementem | grc | 57 | Yes | Yes | 2 | 2 |
| tlg0284.tlg047 | Aristides, Aelius | Orationes 47 | grc | 57 | No | No | 0 | 0 |
| tlg0059.tlg017 | Plato | Theages | grc | 56 | Yes | Yes | 1 | 1 |
| tlg0284.tlg039 | Aristides, Aelius | Orationes 39 | grc | 56 | No | No | 0 | 0 |
| tlg0007.tlg130 | Plutarch | Bruta animalia ratione uti | grc | 56 | Yes | Yes | 2 | 2 |
| tlg0014.tlg036 | Demosthenes | For Phormio | grc | 56 | Yes | Yes | 1 | 1 |
| tlg0014.tlg029 | Demosthenes | Against Aphobus III | grc | 56 | Yes | Yes | 1 | 1 |
| tlg4091.tlg001 | Callistratus | Descriptiones | grc | 56 | No | No | 0 | 0 |
| tlg0010.tlg012 | Isocrates | Plataicus | grc | 56 | Yes | Yes | 1 | 1 |
| tlg0014.tlg040 | Demosthenes | Against Boeotus II | grc | 55 | Yes | Yes | 1 | 1 |
| tlg0030.tlg006 | Hyperides | Funeral Oration | grc | 55 | Yes | Yes | 1 | 1 |
| tlg0062.tlg040 | Lucian of Samosata | Pro imaginibus | grc | 55 | Yes | Yes | 2 | 2 |
| tlg0551.tlg004 | Appianus of Alexandria | Samnite History | grc | 55 | Yes | Yes | 1 | 1 |
| tlg0011.tlg008 | Sophocles | Ichneutae | grc | 55 | Yes | Yes | 1 | 1 |
| tlg0284.tlg050 | Aristides, Aelius | Orationes 50 | grc | 55 | No | No | 0 | 0 |
| tlg0007.tlg098 | Plutarch | De Amore Prolis | grc | 55 | Yes | Yes | 2 | 2 |
| tlg0284.tlg038 | Aristides, Aelius | Orationes 38 | grc | 54 | No | No | 0 | 0 |
| tlg0014.tlg037 | Demosthenes | Against Pantaenetus | grc | 54 | Yes | Yes | 1 | 1 |
| tlg0014.tlg035 | Demosthenes | Against Lacritus | grc | 54 | Yes | Yes | 1 | 1 |
| tlg0031.tlg010 | New Testament | Ephesians | grc | 54 | Yes | Yes | 1 | 1 |
| tlg0062.tlg071 | Lucian of Samosata | Podagra | grc | 54 | No | No | 0 | 0 |
| tlg0540.tlg014 | Lysias | Against Alcibiades 1 | grc | 53 | Yes | Yes | 1 | 1 |
| tlg0005.tlg002 | Theocritus | Ἐπιγράμματα | grc | 53 | No | No | 0 | 0 |
| tlg0062.tlg008 | Lucian of Samosata | Demonax | grc | 53 | Yes | Yes | 2 | 2 |
| tlg0030.tlg004 | Hyperides | In Defence of Euxenippus | grc | 53 | Yes | Yes | 1 | 1 |
| tlg0062.tlg037 | Lucian of Samosata | Rhetorum praeceptor | grc | 53 | Yes | Yes | 2 | 2 |
| tlg0020.tlg003 | Hesiod | Shield of Heracles | grc | 53 | Yes | Yes | 1 | 1 |
| tlg0014.tlg061 | Demosthenes | The Erotic Essay | grc | 53 | Yes | Yes | 1 | 1 |
| tlg0017.tlg001 | Isaeus | On The Estate of Cleonymus | grc | 53 | Yes | Yes | 1 | 1 |
| tlg0062.tlg039 | Lucian of Samosata | Imagines | grc | 52 | Yes | Yes | 2 | 2 |
| tlg0062.tlg035 | Lucian of Samosata | Necyomantia | grc | 52 | Yes | Yes | 2 | 2 |
| tlg0284.tlg029 | Aristides, Aelius | Orationes 29 | grc | 52 | No | No | 0 | 0 |
| tlg0059.tlg033 | Plato | Minos | grc | 52 | Yes | Yes | 1 | 1 |
| tlg0081.tlg008 | Dionysius of Halicarnassus | Ad Ammaeum | grc | 51 | No | No | 0 | 0 |
| tlg0014.tlg048 | Demosthenes | Against Olympiodorus | grc | 51 | Yes | Yes | 1 | 1 |
| tlg0017.tlg007 | Isaeus | On The Estate of Apollodorus | grc | 51 | Yes | Yes | 1 | 1 |
| tlg0010.tlg013 | Isocrates | To Nicocles | grc | 51 | Yes | Yes | 1 | 1 |
| tlg0062.tlg013 | Lucian of Samosata | Calumniae non temere credundum | grc | 51 | Yes | Yes | 2 | 2 |
| tlg0031.tlg009 | New Testament | Galatians | grc | 51 | Yes | Yes | 1 | 1 |
| tlg0540.tlg006 | Lysias | Against Andocides | grc | 50 | Yes | Yes | 1 | 1 |
| tlg0028.tlg002 | Antiphon | The First Tetralogy | grc | 50 | Yes | Yes | 1 | 1 |
| tlg0533.tlg017 | Callimachus | Hymn to Artemis | grc | 50 | No | No | 0 | 0 |
| tlg0017.tlg002 | Isaeus | On the Estate of Menecles | grc | 50 | Yes | Yes | 1 | 1 |
| tlg0062.tlg046 | Lucian of Samosata | Lexiphanes | grc | 50 | Yes | Yes | 2 | 2 |
| tlg0010.tlg004 | Isocrates | Concerning the Team of Horses | grc | 50 | Yes | Yes | 1 | 1 |
| tlg2003.tlg006 | Julian, Emperor of Rome | Letter to Themistius the Philosopher | grc | 50 | No | No | 0 | 0 |
| tlg0010.tlg006 | Isocrates | Aegineticus | grc | 49 | Yes | Yes | 1 | 1 |
| tlg0062.tlg009 | Lucian of Samosata | De Domo | grc | 49 | Yes | Yes | 2 | 2 |
| tlg0010.tlg007 | Isocrates | To Demonicus | grc | 49 | Yes | Yes | 1 | 1 |
| tlg0627.tlg028 | Hippocrates | De ulceribus | grc | 48 | Yes | Yes | 1 | 1 |
| tlg0062.tlg051 | Lucian of Samosata | Tyrannicida | grc | 48 | Yes | Yes | 2 | 2 |
| tlg0014.tlg034 | Demosthenes | Against Phormio | grc | 48 | Yes | Yes | 1 | 1 |
| tlg0014.tlg004 | Demosthenes | First Philippic | grc | 48 | Yes | Yes | 1 | 1 |
| tlg0014.tlg056 | Demosthenes | Against Dionysodorus | grc | 48 | Yes | Yes | 1 | 1 |
| tlg0010.tlg010 | Isocrates | Busiris | grc | 48 | Yes | Yes | 1 | 1 |
| tlg0007.tlg103 | Plutarch | De Cupiditate Divitiarum | grc | 47 | Yes | Yes | 1 | 1 |
| tlg0540.tlg001 | Lysias | On the Murder of Eratosthenes | grc | 47 | Yes | Yes | 1 | 1 |
| tlg0007.tlg120 | Plutarch | De vitando aere alieno | grc | 46 | Yes | Yes | 2 | 2 |
| tlg0062.tlg020 | Lucian of Samosata | Prometheus | grc | 46 | Yes | Yes | 2 | 2 |
| tlg0014.tlg054 | Demosthenes | Against Conon | grc | 46 | Yes | Yes | 1 | 1 |
| tlg2003.tlg004 | Julian, Emperor of Rome | A Consolation to Himself Upon the Departure of the Excellent Sallust | grc | 46 | No | No | 0 | 0 |
| tlg0284.tlg037 | Aristides, Aelius | Orationes 37 | grc | 46 | No | No | 0 | 0 |
| tlg0284.tlg025 | Aristides, Aelius | Orationes 25 | grc | 46 | No | No | 0 | 0 |
| tlg0284.tlg052 | Aristides, Aelius | Orationes 52 | grc | 45 | No | No | 0 | 0 |
| tlg0028.tlg003 | Antiphon | The Second Tetralogy | grc | 45 | Yes | Yes | 1 | 1 |
| tlg0062.tlg001 | Lucian of Samosata | Phalaris | grc | 45 | Yes | Yes | 2 | 2 |
| tlg0030.tlg001 | Hyperides | In Defence of Lycophron | grc | 44 | Yes | Yes | 1 | 1 |
| tlg0017.tlg009 | Isaeus | On the Estate of Astyphilus | grc | 44 | Yes | Yes | 1 | 1 |
| tlg0031.tlg021 | New Testament | 1 Peter | grc | 44 | Yes | Yes | 1 | 1 |
| tlg0284.tlg016 | Aristides, Aelius | Orationes 16 | grc | 44 | No | No | 0 | 0 |
| tlg0284.tlg003 | Aristides, Aelius | Orationes 3 | grc | 43 | No | No | 0 | 0 |
| tlg0007.tlg115 | Plutarch | Maxime Cum Principibus Viris Philosopho Esse Disserendum | grc | 43 | Yes | Yes | 2 | 2 |
| tlg0059.tlg015 | Plato | Hipparchus | grc | 43 | Yes | Yes | 1 | 1 |
| tlg0007.tlg111 | Plutarch | Consolatio Ad Uxorem | grc | 42 | Yes | Yes | 1 | 1 |
| tlg0535.tlg001 | Demades | On the Twelve Years | grc | 42 | Yes | Yes | 1 | 1 |
| tlg0540.tlg007 | Lysias | On the Olive Stump | grc | 42 | Yes | Yes | 1 | 1 |
| tlg0031.tlg023 | New Testament | 1 John | grc | 41 | Yes | Yes | 1 | 1 |
| tlg0284.tlg009 | Aristides, Aelius | Orationes 9 | grc | 41 | No | No | 0 | 0 |
| tlg0081.tlg011 | Dionysius of Halicarnassus | De Thucydidis idiomatibus | grc | 41 | No | No | 0 | 0 |
| tlg0028.tlg004 | Antiphon | The Third Tetralogy | grc | 40 | Yes | Yes | 1 | 1 |
| tlg0031.tlg020 | New Testament | James | grc | 40 | Yes | Yes | 1 | 1 |
| tlg0090.tlg001 | Agathemerus | Geographiae informatio | grc | 40 | No | No | 0 | 0 |
| tlg0031.tlg015 | New Testament | 1 Timothy | grc | 40 | Yes | Yes | 1 | 1 |
| tlg0007.tlg073 | Plutarch | De amicorum multitudine | grc | 40 | Yes | Yes | 2 | 2 |
| tlg0551.tlg005 | Appianus of Alexandria | Gallic History | grc | 40 | Yes | Yes | 1 | 1 |
| tlg0059.tlg016 | Plato | Lovers | grc | 39 | Yes | Yes | 1 | 1 |
| tlg0540.tlg025 | Lysias | Defense Against a Charge of Subverting the Democracy | grc | 39 | Yes | Yes | 1 | 1 |
| tlg0062.tlg017 | Lucian of Samosata | Juppiter Confutatus | grc | 39 | Yes | Yes | 2 | 2 |
| tlg0029.tlg005 | Dinarchus | Against Aristogiton | grc | 39 | Yes | Yes | 1 | 1 |
| tlg0540.tlg003 | Lysias | Against Simon | grc | 39 | Yes | Yes | 1 | 1 |
| tlg0014.tlg014 | Demosthenes | On the Navy-Boards | grc | 38 | Yes | Yes | 1 | 1 |
| tlg0014.tlg039 | Demosthenes | Against Boeotus I | grc | 38 | Yes | Yes | 1 | 1 |
| tlg0284.tlg012 | Aristides, Aelius | Orationes 12 | grc | 38 | No | No | 0 | 0 |
| tlg0284.tlg035 | Aristides, Aelius | Orationes 35 | grc | 38 | No | No | 0 | 0 |
| tlg0014.tlg033 | Demosthenes | Against Apaturius | grc | 38 | Yes | Yes | 1 | 1 |
| tlg0031.tlg011 | New Testament | Philippians | grc | 37 | Yes | Yes | 1 | 1 |
| tlg0014.tlg060 | Demosthenes | The Funeral Speech | grc | 37 | Yes | Yes | 1 | 1 |
| tlg0014.tlg007 | Demosthenes | On Halonnesus | grc | 37 | Yes | Yes | 1 | 1 |
| tlg0027.tlg002 | Andocides | On His Return | grc | 37 | Yes | Yes | 1 | 1 |
| tlg0007.tlg116 | Plutarch | Ad principem ineruditum | grc | 37 | Yes | Yes | 2 | 2 |
| tlg0540.tlg030 | Lysias | Against Nicomachus | grc | 37 | Yes | Yes | 1 | 1 |
| tlg0017.tlg010 | Isaeus | On The Estate of Aristarchus | grc | 37 | Yes | Yes | 1 | 1 |
| tlg0013.tlg005 | Homeric Hymns | Hymn 5 to Aphrodite | grc | 37 | Yes | Yes | 1 | 1 |
| tlg0062.tlg011 | Lucian of Samosata | Macrobii | grc | 36 | Yes | Yes | 1 | 1 |
| tlg0031.tlg012 | New Testament | Colossians | grc | 36 | Yes | Yes | 1 | 1 |
| tlg0284.tlg008 | Aristides, Aelius | Orationes 8 | grc | 36 | No | No | 0 | 0 |
| tlg0540.tlg020 | Lysias | For Polystratus | grc | 36 | Yes | Yes | 1 | 1 |
| tlg0007.tlg082a | Plutarch | Instituta Laconia | grc | 36 | Yes | Yes | 1 | 1 |
| tlg0014.tlg030 | Demosthenes | Against Onetor I | grc | 36 | Yes | Yes | 1 | 1 |
| tlg0284.tlg036 | Aristides, Aelius | Orationes 36 | grc | 35 | No | No | 0 | 0 |
| tlg0028.tlg001 | Antiphon | Against the Stepmother for Poisoning | grc | 35 | Yes | Yes | 1 | 1 |
| tlg0540.tlg031 | Lysias | Against Philon | grc | 35 | Yes | Yes | 1 | 1 |
| tlg0557.tlg005 | Epictetus | Gnomology (Books 3-4) | grc | 35 | No | No | 0 | 0 |
| tlg0007.tlg114 | Plutarch | Amatoriae Narrationes | grc | 35 | Yes | Yes | 2 | 2 |
| tlg0062.tlg048 | Lucian of Samosata | De astrologia | grc | 35 | Yes | Yes | 1 | 1 |
| tlg0031.tlg013 | New Testament | 1 Thessalonians | grc | 35 | Yes | Yes | 1 | 1 |
| tlg0014.tlg003 | Demosthenes | Third Olynthiac | grc | 35 | Yes | Yes | 1 | 1 |
| tlg0014.tlg013 | Demosthenes | On Organization | grc | 35 | Yes | Yes | 1 | 1 |
| tlg0062.tlg032 | Lucian of Samosata | Dearum judicium | grc | 34 | Yes | Yes | 1 | 1 |
| tlg0017.tlg004 | Isaeus | On the Estate of Nicostratus | grc | 34 | Yes | Yes | 1 | 1 |
| tlg0014.tlg015 | Demosthenes | For the Liberty of the Rhodians | grc | 34 | Yes | Yes | 1 | 1 |
| tlg0062.tlg070 | Lucian of Samosata | Soleocista | grc | 34 | Yes | Yes | 1 | 1 |
| tlg0284.tlg031 | Aristides, Aelius | Orationes 31 | grc | 34 | No | No | 0 | 0 |
| tlg0029.tlg006 | Dinarchus | Against Philocles | grc | 33 | Yes | Yes | 1 | 1 |
| tlg0545.tlg003 | Aelian | Epistulae Rusticae | grc | 33 | No | No | 0 | 0 |
| tlg0014.tlg042 | Demosthenes | Against Phaenippus | grc | 33 | Yes | Yes | 1 | 1 |
| tlg0540.tlg032 | Lysias | Against Diogeiton | grc | 33 | Yes | Yes | 1 | 1 |
| tlg0627.tlg008 | Hippocrates | De officina medici | grc | 33 | Yes | Yes | 1 | 1 |
| tlg0062.tlg050 | Lucian of Samosata | Deorum concilium | grc | 32 | Yes | Yes | 2 | 2 |
| tlg0062.tlg059 | Lucian of Samosata | Apologia | grc | 32 | Yes | Yes | 2 | 2 |
| tlg0014.tlg055 | Demosthenes | Against Callicles | grc | 32 | Yes | Yes | 1 | 1 |
| tlg0032.tlg005 | Xenophon | Apology | grc | 32 | Yes | Yes | 1 | 1 |
| tlg0284.tlg051 | Aristides, Aelius | Orationes 51 | grc | 32 | No | No | 0 | 0 |
| tlg0014.tlg052 | Demosthenes | Apollodorus Against Callippus | grc | 31 | Yes | Yes | 1 | 1 |
| tlg0557.tlg003 | Epictetus | Fragments | grc | 31 | No | No | 0 | 0 |
| tlg0540.tlg010 | Lysias | Against Theomnestus 1 | grc | 31 | Yes | Yes | 1 | 1 |
| tlg0031.tlg016 | New Testament | 2 Timothy | grc | 31 | Yes | Yes | 1 | 1 |
| tlg0284.tlg002 | Aristides, Aelius | Orationes 2 | grc | 31 | No | No | 0 | 0 |
| tlg0014.tlg002 | Demosthenes | Second Olynthiac | grc | 31 | Yes | Yes | 1 | 1 |
| tlg0062.tlg027 | Lucian of Samosata | De Sacrificiis | grc | 31 | Yes | Yes | 2 | 2 |
| tlg0035.tlg002 | Moschus | Europa | grc | 30 | No | No | 0 | 0 |
| tlg0014.tlg006 | Demosthenes | Second Philippic | grc | 30 | Yes | Yes | 1 | 1 |
| tlg0284.tlg040 | Aristides, Aelius | Orationes 40 | grc | 30 | No | No | 0 | 0 |
| tlg0062.tlg029 | Lucian of Samosata | Somnium sive vita Luciani | grc | 30 | Yes | Yes | 3 | 3 |
| tlg0014.tlg053 | Demosthenes | Apollodorus Against Nicostratus | grc | 30 | Yes | Yes | 1 | 1 |
| tlg0014.tlg041 | Demosthenes | Against Spudias | grc | 30 | Yes | Yes | 1 | 1 |
| tlg0533.tlg019 | Callimachus | Hymn to Athena | grc | 30 | No | No | 0 | 0 |
| tlg0014.tlg016 | Demosthenes | For the People of Megalopolis | grc | 30 | Yes | Yes | 1 | 1 |
| tlg0284.tlg032 | Aristides, Aelius | Orationes 32 | grc | 29 | No | No | 0 | 0 |
| tlg0014.tlg017 | Demosthenes | On the Treaty with Alexander | grc | 29 | Yes | Yes | 1 | 1 |
| tlg0062.tlg036 | Lucian of Samosata | De luctu | grc | 29 | Yes | Yes | 2 | 2 |
| tlg0627.tlg046 | Hippocrates | De alimento | grc | 29 | Yes | Yes | 1 | 1 |
| tlg0007.tlg006 | Plutarch | Comparison of Lycurgus and Numa | grc | 29 | Yes | Yes | 1 | 1 |
| tlg0284.tlg010 | Aristides, Aelius | Orationes 10 | grc | 29 | No | No | 0 | 0 |
| tlg0014.tlg046 | Demosthenes | Against Stephanus II | grc | 29 | Yes | Yes | 1 | 1 |
| tlg0030.tlg002 | Hyperides | Against Philippides | grc | 29 | Yes | Yes | 1 | 1 |
| tlg0540.tlg026 | Lysias | On the Scrutiny of Evandros | grc | 28 | Yes | Yes | 1 | 1 |
| tlg0014.tlg032 | Demosthenes | Against Zenothemis | grc | 28 | Yes | Yes | 1 | 1 |
| tlg0533.tlg020 | Callimachus | Hymn to Demeter | grc | 28 | No | No | 0 | 0 |
| tlg0540.tlg024 | Lysias | On The Refusal Of A Pension | grc | 28 | Yes | Yes | 1 | 1 |
| tlg0284.tlg001 | Aristides, Aelius | Orationes 1 | grc | 28 | No | No | 0 | 0 |
| tlg0540.tlg018 | Lysias | On the Confiscation of the Property Of The Brother Of Nicias | grc | 28 | Yes | Yes | 1 | 1 |
| tlg0014.tlg038 | Demosthenes | Against Nausimachus and Xenopeithes | grc | 28 | Yes | Yes | 1 | 1 |
| tlg0031.tlg022 | New Testament | 2 Peter | grc | 28 | Yes | Yes | 1 | 1 |
| tlg0014.tlg001 | Demosthenes | First Olynthiac | grc | 28 | Yes | Yes | 1 | 1 |
| tlg0007.tlg074 | Plutarch | De fortuna | grc | 27 | Yes | Yes | 2 | 2 |
| tlg0062.tlg062 | Lucian of Samosata | Scytha | grc | 27 | Yes | Yes | 2 | 2 |
| tlg0007.tlg131 | Plutarch | De esu carnium I | grc | 27 | Yes | Yes | 2 | 2 |
| tlg0062.tlg058 | Lucian of Samosata | Pro lapsu inter salutandum | grc | 27 | Yes | Yes | 2 | 2 |
| tlg0007.tlg082b | Plutarch | Lacaenarum Apophthegmata | grc | 26 | Yes | Yes | 1 | 1 |
| tlg0007.tlg026 | Plutarch | Comparison of Aristides and Marcus Cato | grc | 26 | Yes | Yes | 1 | 1 |
| tlg0007.tlg128 | Plutarch | Aquane an ignis sit utilior | grc | 26 | Yes | Yes | 2 | 2 |
| tlg0010.tlg008 | Isocrates | Against the Sophists | grc | 26 | Yes | Yes | 1 | 1 |
| tlg0014.tlg026 | Demosthenes | Against Aristogeiton II | grc | 26 | Yes | Yes | 1 | 1 |
| tlg0284.tlg015 | Aristides, Aelius | Orationes 15 | grc | 26 | No | No | 0 | 0 |
| tlg0540.tlg021 | Lysias | Defense Against A Charge Of Taking Bribes | grc | 26 | Yes | Yes | 1 | 1 |
| tlg0035.tlg004 | Moschus | Megara | grc | 26 | No | No | 0 | 0 |
| tlg0010.tlg027 | Isocrates | To Philip, I | grc | 25 | Yes | Yes | 1 | 1 |
| tlg0036.tlg003 | Bion of Phlossa | Fragmenta | grc | 25 | No | No | 0 | 0 |
| tlg0540.tlg008 | Lysias | Accusation of Calumny | grc | 25 | Yes | Yes | 1 | 1 |
| tlg0007.tlg105 | Plutarch | De Invidia et Odio | grc | 25 | Yes | Yes | 1 | 1 |
| tlg0086.tlg045 | Aristotle | On Virtues and Vices | grc | 25 | No | No | 0 | 0 |
| tlg0284.tlg021 | Aristides, Aelius | Orationes 21 | grc | 25 | No | No | 0 | 0 |
| tlg0062.tlg057 | Lucian of Samosata | Zeuxis | grc | 24 | Yes | Yes | 2 | 2 |
| tlg0062.tlg047 | Lucian of Samosata | Eunuchus | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0627.tlg051 | Hippocrates | Praeceptiones | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0540.tlg016 | Lysias | In Defense of Mantitheus | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0014.tlg028 | Demosthenes | Against Aphobus II | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0007.tlg003 | Plutarch | Comparison of Theseus and Romulus | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0007.tlg040 | Plutarch | Comparison of Nicias and Crassus | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0059.tlg029 | Plato | Cleitophon | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0627.tlg030 | Hippocrates | De fistulis | grc | 24 | Yes | Yes | 1 | 1 |
| tlg0014.tlg012 | Demosthenes | Philip’s Letter | grc | 23 | Yes | Yes | 1 | 1 |
| tlg0035.tlg003 | Moschus | Epitaphius Bios | grc | 23 | No | No | 0 | 0 |
| tlg4036.tlg023 | Proclus | Chrestomathy | grc | 23 | No | No | 0 | 0 |
| tlg0540.tlg022 | Lysias | Against The Corn-Dealers | grc | 23 | Yes | Yes | 1 | 1 |
| tlg0533.tlg016 | Callimachus | Hymn to Apollo | grc | 23 | No | No | 0 | 0 |
| tlg0014.tlg005 | Demosthenes | On the Peace | grc | 23 | Yes | Yes | 1 | 1 |
| tlg0010.tlg003 | Isocrates | Against Lochites | grc | 23 | Yes | Yes | 1 | 1 |
| tlg0010.tlg001 | Isocrates | Against Euthynus | grc | 23 | Yes | Yes | 1 | 1 |
| tlg0074.tlg006 | Arrian | Acies Contra Alanos | grc | 23 | No | No | 0 | 0 |
| tlg0007.tlg034 | Plutarch | Comparison of Lysander and Sulla | grc | 22 | Yes | Yes | 1 | 1 |
| tlg0284.tlg007 | Aristides, Aelius | Orationes 7 | grc | 22 | No | No | 0 | 0 |
| tlg0010.tlg024 | Isocrates | To Archidamus | grc | 22 | Yes | Yes | 1 | 1 |
| tlg0533.tlg015 | Callimachus | Hymn to Zeus | grc | 22 | No | No | 0 | 0 |
| tlg0031.tlg014 | New Testament | 2 Thessalonians | grc | 22 | Yes | Yes | 1 | 1 |
| tlg0062.tlg014 | Lucian of Samosata | Judicium vocalium | grc | 22 | Yes | Yes | 2 | 2 |
| tlg0007.tlg132 | Plutarch | De esu carnium II | grc | 22 | Yes | Yes | 2 | 2 |
| tlg0007.tlg099 | Plutarch | An vitiositas ad infelicitatem sufficia | grc | 22 | Yes | Yes | 2 | 2 |
| tlg0007.tlg141 | Plutarch | An Recte Dictum Sit Latenter Esse Vivendum | grc | 22 | Yes | Yes | 1 | 1 |
| tlg0014.tlg051 | Demosthenes | On the Trierarchic Crown | grc | 22 | Yes | Yes | 1 | 1 |
| tlg0007.tlg017 | Plutarch | Comparison of Alcibiades and Coriolanus | grc | 21 | Yes | Yes | 1 | 1 |
| tlg0551.tlg003 | Appianus of Alexandria | Italy | grc | 21 | Yes | Yes | 1 | 1 |
| tlg0017.tlg012 | Isaeus | On Behalf of Euphiletus | grc | 21 | Yes | Yes | 1 | 1 |
| tlg0284.tlg005 | Aristides, Aelius | Orationes 5 | grc | 21 | No | No | 0 | 0 |
| tlg0014.tlg011 | Demosthenes | Answer to Philip’s Letter | grc | 21 | Yes | Yes | 1 | 1 |
| tlg0540.tlg009 | Lysias | For The Soldier | grc | 21 | Yes | Yes | 1 | 1 |
| tlg0062.tlg006 | Lucian of Samosata | Muscae Encomium | grc | 21 | Yes | Yes | 2 | 2 |
| tlg0007.tlg046 | Plutarch | Comparison of Agesilaus and Pompey | grc | 21 | Yes | Yes | 1 | 1 |
| tlg0031.tlg017 | New Testament | Titus | grc | 20 | Yes | Yes | 1 | 1 |
| tlg0540.tlg004 | Lysias | On A Wound By Premeditation | grc | 20 | Yes | Yes | 1 | 1 |
| tlg0007.tlg135 | Plutarch | Epitome libri de animae procreatione in Timaeo | grc | 20 | No | No | 0 | 0 |
| tlg0007.tlg100 | Plutarch | Animine an corporis affectiones sint peiores | grc | 19 | Yes | Yes | 2 | 2 |
| tlg0284.tlg011 | Aristides, Aelius | Orationes 11 | grc | 19 | No | No | 0 | 0 |
| tlg0036.tlg001 | Bion of Phlossa | Epitaphius Adonis | grc | 19 | No | No | 0 | 0 |
| tlg0551.tlg006 | Appianus of Alexandria | Sicily and the Other Islands | grc | 19 | Yes | Yes | 1 | 1 |
| tlg0007.tlg037 | Plutarch | Comparison of Lucullus and Cimon | grc | 19 | Yes | Yes | 1 | 1 |
| tlg0540.tlg028 | Lysias | Against Ergocles | grc | 19 | Yes | Yes | 1 | 1 |
| tlg0010.tlg023 | Isocrates | To the Children of Jason | grc | 19 | Yes | Yes | 1 | 1 |
| tlg0007.tlg056 | Plutarch | Comparison of Demosthenes and Cicero | grc | 19 | Yes | Yes | 1 | 1 |
| tlg0284.tlg018 | Aristides, Aelius | Orationes 18 | grc | 19 | No | No | 0 | 0 |
| tlg0007.tlg059 | Plutarch | Comparison of Demetrius and Antony | grc | 19 | Yes | Yes | 1 | 1 |
| tlg0540.tlg023 | Lysias | Against Pancleon | grc | 18 | Yes | Yes | 1 | 1 |
| tlg0007.tlg009 | Plutarch | Comparison of Solon and Publicola | grc | 18 | Yes | Yes | 1 | 1 |
| tlg0007.tlg062 | Plutarch | Comparison of Dion and Brutus | grc | 18 | Yes | Yes | 1 | 1 |
| tlg0284.tlg041 | Aristides, Aelius | Orationes 41 | grc | 18 | No | No | 0 | 0 |
| tlg0062.tlg003 | Lucian of Samosata | Bacchus | grc | 18 | Yes | Yes | 2 | 2 |
| tlg0284.tlg006 | Aristides, Aelius | Orationes 6 | grc | 18 | No | No | 0 | 0 |
| tlg0007.tlg053 | Plutarch | Comparison of Agis and Cleomenes and the Gracchi | grc | 18 | Yes | Yes | 1 | 1 |
| tlg0010.tlg029 | Isocrates | To Antipater | grc | 18 | Yes | Yes | 1 | 1 |
| tlg0062.tlg064 | Lucian of Samosata | Prometheus es in verbis | grc | 18 | Yes | Yes | 2 | 2 |
| tlg0062.tlg002 | Lucian of Samosata | Hippias | grc | 18 | Yes | Yes | 1 | 1 |
| tlg0284.tlg017 | Aristides, Aelius | Orationes 17 | grc | 18 | No | No | 0 | 0 |
| tlg0638.tlg005 | Philostratus the Athenian | Nero | grc | 17 | No | No | 0 | 0 |
| tlg0010.tlg026 | Isocrates | To Timotheus | grc | 17 | Yes | Yes | 1 | 1 |
| tlg0012.tlg003 | Homer | Epigrams | grc | 17 | Yes | Yes | 1 | 1 |
| tlg0284.tlg022 | Aristides, Aelius | Orationes 22 | grc | 17 | No | No | 0 | 0 |
| tlg0627.tlg029 | Hippocrates | De haemorrhoidibus | grc | 17 | Yes | Yes | 1 | 1 |
| tlg0007.tlg093 | Plutarch | An Virtus Doceri Possit | grc | 17 | Yes | Yes | 2 | 2 |
| tlg0007.tlg023 | Plutarch | Comparison of Pelopidas and Marcellus | grc | 17 | Yes | Yes | 1 | 1 |
| tlg0540.tlg027 | Lysias | Against Epicrates and his Fellow-envoys | grc | 16 | Yes | Yes | 1 | 1 |
| tlg0062.tlg010 | Lucian of Samosata | Patriae encomium | grc | 16 | Yes | Yes | 2 | 2 |
| tlg0007.tlg119 | Plutarch | De unius in republica dominatione, populari statu, et paucorum imperio | grc | 16 | Yes | Yes | 2 | 2 |
| tlg0062.tlg061 | Lucian of Samosata | Hesiod | grc | 16 | Yes | Yes | 2 | 2 |
| tlg0540.tlg015 | Lysias | Against Alcibiades 2 | grc | 16 | Yes | Yes | 1 | 1 |
| tlg0551.tlg002 | Appianus of Alexandria | Kings | grc | 16 | Yes | Yes | 1 | 1 |
| tlg0062.tlg056 | Lucian of Samosata | Herodotus | grc | 16 | Yes | Yes | 2 | 2 |
| tlg0062.tlg054 | Lucian of Samosata | Dipsades | grc | 16 | Yes | Yes | 2 | 2 |
| tlg0284.tlg019 | Aristides, Aelius | Orationes 19 | grc | 16 | No | No | 0 | 0 |
| tlg0010.tlg025 | Isocrates | To the Rulers of the Mytilenaeans | grc | 16 | Yes | Yes | 1 | 1 |
| tlg0062.tlg060 | Lucian of Samosata | Harmonides | grc | 15 | Yes | Yes | 2 | 2 |
| tlg0014.tlg031 | Demosthenes | Against Onetor II | grc | 15 | Yes | Yes | 1 | 1 |
| tlg0007.tlg014 | Plutarch | Comparison of Pericles and Fabius Maximus | grc | 15 | Yes | Yes | 1 | 1 |
| tlg0031.tlg026 | New Testament | Jude | grc | 15 | Yes | Yes | 1 | 1 |
| tlg0081.tlg002 | Dionysius of Halicarnassus | De antiquis oratoribus | grc | 15 | No | No | 0 | 0 |
| tlg0007.tlg075 | Plutarch | De virtute et vitio | grc | 15 | Yes | Yes | 2 | 2 |
| tlg0540.tlg029 | Lysias | Against Philocrates | grc | 15 | Yes | Yes | 1 | 1 |
| tlg0062.tlg004 | Lucian of Samosata | Hercules | grc | 15 | Yes | Yes | 2 | 2 |
| tlg0010.tlg022 | Isocrates | To Dionysius | grc | 14 | Yes | Yes | 1 | 1 |
| tlg0007.tlg122 | Plutarch | Comparationis Aristophanis et Menandri compendium | grc | 14 | Yes | Yes | 2 | 2 |
| tlg0555.tlg008 | Clement of Alexandria | Exhortation to Endurance or To the Newly Baptized (Fragment 44) | grc | 14 | No | No | 0 | 0 |
| tlg0540.tlg011 | Lysias | Against Theomnestus 2 | grc | 14 | Yes | Yes | 1 | 1 |
| tlg0540.tlg017 | Lysias | On The Property Of Eraton | grc | 13 | Yes | Yes | 1 | 1 |
| tlg0031.tlg018 | New Testament | Philemon | grc | 13 | Yes | Yes | 1 | 1 |
| tlg0540.tlg034 | Lysias | Against The Subversion of the Ancestral Constitution | grc | 13 | Yes | Yes | 1 | 1 |
| tlg0284.tlg020 | Aristides, Aelius | Orationes 20 | grc | 12 | No | No | 0 | 0 |
| tlg0284.tlg004 | Aristides, Aelius | Orationes 4 | grc | 12 | No | No | 0 | 0 |
| tlg0540.tlg033 | Lysias | Olympic Oration | grc | 12 | Yes | Yes | 1 | 1 |
| tlg0010.tlg030 | Isocrates | To Philip, II | grc | 12 | Yes | Yes | 1 | 1 |
| tlg0062.tlg005 | Lucian of Samosata | Electrum | grc | 11 | Yes | Yes | 2 | 2 |
| tlg0007.tlg137 | Plutarch | Compendium argumenti Stoicos absurdiora poetis dicere | grc | 11 | Yes | Yes | 1 | 1 |
| tlg0007.tlg029 | Plutarch | Comparison of Philopoemen and Titus | grc | 11 | Yes | Yes | 1 | 1 |
| tlg0013.tlg007 | Homeric Hymns | Hymn 7 to Dionysus | grc | 11 | Yes | Yes | 1 | 1 |
| tlg0007.tlg020 | Plutarch | Comparison of Timoleon and Aemilius | grc | 11 | Yes | Yes | 1 | 1 |
| tlg0031.tlg025 | New Testament | 3 John | grc | 10 | Yes | Yes | 1 | 1 |
| tlg0031.tlg024 | New Testament | 2 John | grc | 10 | Yes | Yes | 1 | 1 |
| tlg0010.tlg028 | Isocrates | To Alexander | grc | 10 | Yes | Yes | 1 | 1 |
| tlg0551.tlg010 | Appianus of Alexandria | Numidian Affairs | grc | 10 | Yes | Yes | 1 | 1 |
| tlg0035.tlg005 | Moschus | Fragmenta | grc | 9 | No | No | 0 | 0 |
| tlg0007.tlg043 | Plutarch | Comparison of Sertorius and Eumenes | grc | 9 | Yes | Yes | 1 | 1 |
| tlg0013.tlg019 | Homeric Hymns | Hymn 19 to Pan | grc | 9 | Yes | Yes | 1 | 1 |
| tlg0035.tlg001 | Moschus | Eros Drapeta | grc | 9 | No | No | 0 | 0 |
| tlg0540.tlg005 | Lysias | For Callias | grc | 8 | Yes | Yes | 1 | 1 |
| tlg0036.tlg002 | Bion of Phlossa | Epithalamium Achillis et Deidameiae | grc | 8 | No | No | 0 | 0 |
| tlg0284.tlg055 | Aristides, Aelius | Orationes 55 | grc | 7 | No | No | 0 | 0 |
| tlg0557.tlg004 | Epictetus | Gnomology (Books 1-2) | grc | 7 | No | No | 0 | 0 |
| tlg0081.tlg007 | Dionysius of Halicarnassus | Libri secundi de antiquis oratoribus reliquiae | grc | 7 | No | No | 0 | 0 |
| tlg0627.tlg013 | Hippocrates | Jusjurandum | grc | 7 | Yes | Yes | 2 | 2 |
| tlg0013.tlg001 | Homeric Hymns | Hymn 1 to Dionysus | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg006 | Homeric Hymns | Hymn 6 to Aphrodite | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg027 | Homeric Hymns | Hymn 27 to Artemis | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg032 | Homeric Hymns | Hymn 32 To Selene | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg031 | Homeric Hymns | Hymn 31 to Helios | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg033 | Homeric Hymns | Hymn 33 To the Dioscuri | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg030 | Homeric Hymns | Hymn 30 to Earth | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg028 | Homeric Hymns | Hymn 28 to Athena | grc | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg008 | Homeric Hymns | Hymn 8 to Ares | grc | 5 | Yes | Yes | 1 | 1 |
| tlg0013.tlg029 | Homeric Hymns | Hymn 29 to Hestia | grc | 5 | Yes | Yes | 1 | 1 |
| tlg0013.tlg018 | Homeric Hymns | Hymn 18 to Hermes | grc | 5 | Yes | Yes | 1 | 1 |
| tlg0013.tlg026 | Homeric Hymns | Hymn 26 To Dionysus | grc | 5 | Yes | Yes | 1 | 1 |
| tlg0013.tlg015 | Homeric Hymns | Hymn 15 To Heracles | grc | 5 | Yes | Yes | 1 | 1 |
| tlg0013.tlg009 | Homeric Hymns | Hymn 9 to Artemis | grc | 5 | Yes | Yes | 1 | 1 |
| tlg0284.tlg028 | Aristides, Aelius | Orationes 28 | grc | 4 | No | No | 0 | 0 |
| tlg0013.tlg020 | Homeric Hymns | Hymn 20 To Hephaestus | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg025 | Homeric Hymns | Hymn 25 To the Muses and Apollo | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg022 | Homeric Hymns | Hymn 22 To Poseidon | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg010 | Homeric Hymns | Hymn 10 to Aphrodite | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg014 | Homeric Hymns | Hymn 14 to the Mother of the Gods | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg016 | Homeric Hymns | Hymn 16 To Asclepius | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg021 | Homeric Hymns | Hymn 21 To Apollo | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg017 | Homeric Hymns | Hymn 17 To the Dioscuri | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg011 | Homeric Hymns | Hymn 11 To Athena | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg024 | Homeric Hymns | Hymn 24 To Hestia | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg012 | Homeric Hymns | Hymn 12 to Hera | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg023 | Homeric Hymns | Hymn 23 to Zeus | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg013 | Homeric Hymns | Hymn 13 to Demeter | grc | 4 | Yes | Yes | 1 | 1 |
| tlg0032.tlg015 | Xenophon |  |  |  | No | No | 0 | 0 |
| tlg0061.tlg001 | Pseudo-Lucian | Asinus | grc |  | Yes | Yes | 1 | 1 |
| tlg0061.tlg003 | Pseudo-Lucian | Demosthenis encomium | grc |  | Yes | Yes | 1 | 1 |
| tlg0061.tlg004 | Pseudo-Lucian | Halcyon | grc |  | Yes | Yes | 1 | 1 |
| tlg0061.tlg006 | Pseudo-Lucian | Cynicus | grc |  | Yes | Yes | 1 | 1 |
| tlg0094.tlg001 | Pseudo-Plutarch | De Fluviis | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg001 | Old Testament | Genesis | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg002 | Old Testament | Exodus | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg003 | Old Testament | Leviticus | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg004 | Old Testament | Numbers | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg005 | Old Testament | Deuteronomy | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg006 | Old Testament | Joshua | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg008 | Old Testament | Judges | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg010 | Old Testament | Ruth | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg011 | Old Testament | I Samuel | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg012 | Old Testament | II Samuel | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg013 | Old Testament | I Kings | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg014 | Old Testament | II Kings | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg015 | Old Testament | I Chronicles | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg016 | Old Testament | II Chronicles | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg018 | Old Testament | 2 Ezra | grc |  | Yes | Yes | 2 | 2 |
| tlg0527.tlg019 | Old Testament | Esther | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg027 | Old Testament | Psalms | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg029 | Old Testament | Proverbs | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg030 | Old Testament | Ecclesiastes | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg031 | Old Testament | Canticle | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg032 | Old Testament | Job | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg036 | Old Testament | Hosea | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg037 | Old Testament | Amos | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg038 | Old Testament | Micah | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg039 | Old Testament | Joel | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg040 | Old Testament | Obadiah | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg041 | Old Testament | Jonah | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg042 | Old Testament | Nahum | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg043 | Old Testament | Habakkuk | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg044 | Old Testament | Zephaniah | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg045 | Old Testament | Haggai | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg046 | Old Testament | Zechariah | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg047 | Old Testament | Malachi | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg048 | Old Testament | Isaiah | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg049 | Old Testament | Jeremiah | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg051 | Old Testament | Lamentations | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg053 | Old Testament | Ezekiel | grc |  | Yes | Yes | 1 | 1 |
| tlg0527.tlg056 | Old Testament | Daniel | grc |  | Yes | Yes | 1 | 1 |
| tlg0551.tlg001 | Appianus of Alexandria | Proemium | grc |  | Yes | Yes | 1 | 1 |
| tlg0557.tlg003a | Epictetus | Fragments | grc |  | Yes | Yes | 2 | 2 |
| tlg0627.tlg014 | Hippocrates | Lex | grc |  | Yes | Yes | 1 | 1 |
| tlg0646.tlg004 | Pseudo-Justinus Martyr | The Epistle to Diogentus | grc |  | Yes | Yes | 1 | 1 |
| tlg1271.tlg001 | Clemens Romanus (Clement of Rome) | The First Epistle of Clement to the Corinthians | grc |  | Yes | Yes | 1 | 1 |
| tlg1271.tlg002 | Clemens Romanus (Clement of Rome) | The Second Epistle of Clement to the Corinthians | grc |  | Yes | Yes | 1 | 1 |
| tlg1311.tlg001 | Didache | Didache | grc |  | Yes | Yes | 1 | 1 |
| tlg1419.tlg001 | Hermas, 2nd cent. | The Shepherd of Hermas | grc |  | Yes | Yes | 1 | 1 |
| tlg1443.tlg001 | Ignatius of Antioch | Epistles | grc |  | Yes | Yes | 1 | 1 |
| tlg1484.tlg001 | Martyrium Polycarpi | The Martyrdom of Polycarp | grc |  | Yes | Yes | 1 | 1 |
| tlg1622.tlg001 | Polycarp | Epistula ad Philippenses | grc |  | Yes | Yes | 1 | 1 |

## First1KGreek

| Work ID | Author | Title | Language | Greek file size (KB) | English at local HEAD | English at remote HEAD | English files at local HEAD | English files at remote HEAD |
|---------|--------|-------|----------|----------------------|-----------------------|------------------------|-----------------------------|------------------------------|
| tlg9010.tlg001 | Suda | Suidae lexicon | grc | 17,296 | No | No | 0 | 0 |
| tlg5026.tlg001 | Scholia in Homerum | Scholia in Iliadem | grc | 13,256 | No | No | 0 | 0 |
| tlg4013.tlg004 | Simplicius | In Aristotelis Physicorum Libros Commentaria | grc | 6,316 | No | No | 0 | 0 |
| tlg0732.tlg004 | Alexander of Aphrodisias | In Aristotelis Metaphysica Commentaria | grc | 5,623 | No | No | 0 | 0 |
| tlg4090.tlg001 | Cyril of Alexandria | In XII Prophetas | grc | 5,392 | No | No | 0 | 0 |
| tlg3135.tlg001 | Joannes Zonaras | Epitome Historiarum | grc | 4,937 | No | No | 0 | 0 |
| tlg4015.tlg009 | John Philoponus | In Aristotelis Physicorum Libros Commentaria | grc | 4,738 | No | No | 0 | 0 |
| tlg0656.tlg001 | Dioscurides Pedianus | De materia medica | grc | 4,425 | No | No | 0 | 0 |
| tlg4013.tlg001 | Simplicius | In Aristotelis Quattuor Libros De Caelo Commentaria | grc | 4,111 | No | No | 0 | 0 |
| tlg5023.tlg001 | Scholia in Euripidem | Scholia in Euripidem (scholia vetera) | grc | 3,934 | No | No | 0 | 0 |
| tlg2021.tlg002 | Epiphanius | Panarion (Adversus Haereses) | grc | 3,918 | No | No | 0 | 0 |
| tlg2018.tlg001 | Eusebius of Caesarea | Praeparatio Evangelica | grc | 3,455 | No | No | 0 | 0 |
| tlg4031.tlg002 | Eustratius | In Aristotelis Ethica Nicomachea I Commentaria | grc | 3,433 | No | No | 0 | 0 |
| tlg4015.tlg008 | John Philoponus | In Aristotelis Libros De Anima Commentaria | grc | 3,298 | No | No | 0 | 0 |
| tlg2042.tlg005 | Origen | Commentarii In Evangelium Joannis | grc | 3,203 | No | No | 0 | 0 |
| tlg0732.tlg006 | Alexander of Aphrodisias | In Aristotelis Topicorum Libros Octo Commentaria | grc | 3,189 | No | No | 0 | 0 |
| tlg0057.tlg017 | Galen | De usu partium corporis humani I-XI | grc | 3,144 | No | No | 0 | 0 |
| tlg2000.tlg001 | Plotinus | Enneades | grc | 3,072 | No | No | 0 | 0 |
| tlg0363.tlg001 | Claudius Ptolemaeus | Syntaxis mathematica | grc | 2,885 | No | No | 0 | 0 |
| tlg5026.tlg007 | Scholia in Homerum | Scholia in Odysseam | grc | 2,788 | No | No | 0 | 0 |
| tlg2371.tlg001 | Chronicon Paschale | Chronicon Paschale | grc | 2,733 | No | No | 0 | 0 |
| tlg0057.tlg066 | Galen | De methodo medendi | grc | 2,568 | No | No | 0 | 0 |
| tlg2200.tlg001 | Libanius | Epistulae | grc | 2,527 | No | No | 0 | 0 |
| tlg4013.tlg003 | Simplicius | In Aristotelis Categorias Commentarium | grc | 2,524 | No | No | 0 | 0 |
| tlg4015.tlg002 | John Philoponus | In Aristotelis Analytica Priora Commentaria | grc | 2,496 | No | No | 0 | 0 |
| tlg0732.tlg005 | Alexander of Aphrodisias | In Aristotelis Analyticorum Priorum Librum I Commentarium | grc | 2,462 | No | No | 0 | 0 |
| tlg0082.tlg004 | Apollonius Dyscolus | De constructione | grc | 2,449 | No | No | 0 | 0 |
| tlg0544.tlg002 | Sextus Empiricus | Adversus Mathematicos | grc | 2,449 | No | No | 0 | 0 |
| tlg4018.tlg001 | Asclepius | In Aristotelis Metaphysicorum Libros A-Z Commentaria | grc | 2,432 | No | No | 0 | 0 |
| tlg0057.tlg076 | Galen | De compositione medicamentorum secundum locos libri X | grc | 2,422 | No | No | 0 | 0 |
| tlg2703.tlg001 | Anna Comnena | Alexias | grc | 2,420 | No | No | 0 | 0 |
| tlg4036.tlg001 | Proclus | In Platonis Rem Publicam Commentarii | grc | 2,413 | No | No | 0 | 0 |
| tlg2018.tlg005 | Eusebius of Caesarea | Demonstratio Evangelica | grc | 2,318 | No | No | 0 | 0 |
| tlg0057.tlg075 | Galen | De simplicium medicamentorum temperamentis ac facultatibus I-VI | grc | 2,308 | No | No | 0 | 0 |
| tlg4015.tlg004 | John Philoponus | In Aristotelis Analytica Posteriora Commentaria | grc | 2,243 | No | No | 0 | 0 |
| tlg2042.tlg001 | Origen | Contra Celsum | grc | 2,196 | No | No | 0 | 0 |
| tlg2048.tlg001 | Sozomenus | Historia Ecclesiastica | grc | 2,182 | No | No | 0 | 0 |
| tlg0057.tlg089 | Galen | In Hippocratis Epidemiarum I | grc | 2,182 | No | No | 0 | 0 |
| tlg1764.tlg001 | Vettius Valens | Anthologiarum libri | grc | 2,065 | No | No | 0 | 0 |
| tlg5037.tlg004 | Scholia in Sophoclem | Scholia in Sophoclem (scholia vetera) | grc | 2,010 | No | No | 0 | 0 |
| tlg4102.tlg038 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Hebraeos (E Cod. Paris. Coislin. 204) | grc | 1,996 | No | No | 0 | 0 |
| tlg5023.tlg016 | Scholia in Euripidem | Scholia in Euripidis Phoenissas (scholia vetera et scholia recentiora Thomae Magistri, Triclinii, Moschopuli et anonyma) | grc | 1,938 | No | No | 0 | 0 |
| tlg2034.tlg014 | Porphyrius | Quaestionum Homericanum ad Iliadem pertinentium reliquiae | grc | 1,870 | No | No | 0 | 0 |
| tlg5023.tlg015 | Scholia in Euripidem | Scholia in Euripidis Orestem (scholia vetera et scholia recentiora Thomae Magistri, Triclinii, Moschopuli et anonyma) | grc | 1,810 | No | No | 0 | 0 |
| tlg0087.tlg001 | Aelius Herodianus | De prosodia catholica | grc | 1,787 | No | No | 0 | 0 |
| tlg4013.tlg005 | Simplicius | In Aristotelis Libros De Anima Commentaria [Sp.?] (fort. auctore Prisciano Lydo) | grc | 1,786 | No | No | 0 | 0 |
| tlg4016.tlg003 | Ammonius | In Aristotelis Librum De Interpretatione Commentarius | grc | 1,780 | No | No | 0 | 0 |
| tlg0057.tlg077 | Galen | De compositione medicamentorum per genera | grc | 1,737 | No | No | 0 | 0 |
| tlg5023.tlg014 | Scholia in Euripidem | Scholia in Euripidis Hecubam (scholia vetera et scholia recentiora Thomae Magistri, Triclinii, Moschopuli et anonyma) | grc | 1,710 | No | No | 0 | 0 |
| tlg5034.tlg001a | Scholia in Pindarum | Scholia in Pindarum Olympian Odes | grc | 1,694 | No | No | 0 | 0 |
| tlg2057.tlg002 | Socrates Scholasticus | Ecclesiastical history | grc | 1,690 | No | No | 0 | 0 |
| tlg0563.tlg001 | Maximus of Tyre | Dialexeis | grc | 1,656 | No | No | 0 | 0 |
| tlg4019.tlg003 | Olympiodorus | In Aristotelis Meteora Commentaria | grc | 1,651 | No | No | 0 | 0 |
| tlg4015.tlg006 | John Philoponus | In Aristotelis Libros De Generatione Et Corruptione Commentaria | grc | 1,649 | No | No | 0 | 0 |
| tlg0057.tlg092 | Galen | In Hippocratis Aphorismos Commentarii VII | grc | 1,647 | No | No | 0 | 0 |
| tlg4102.tlg008 | Catenae (Novum Testamentum) | Catena In Acta (Catena Andreae) (e cod. Oxon. coll. nov. 58) | grc | 1,606 | No | No | 0 | 0 |
| tlg4089.tlg003 | Theodoret, Bishop of Cyrus | Historia Ecclesiastica | grc | 1,599 | No | No | 0 | 0 |
| tlg1264.tlg001 | Chrysippus | Fragmenta Logica et Physica | grc | 1,585 | No | No | 0 | 0 |
| tlg4102.tlg011 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Romanos (Typus Monacensis) (E Cod. Monac. gr. 412) | grc | 1,565 | No | No | 0 | 0 |
| tlg2042.tlg030 | Origen | Commentarium In Evangelium Matthaei (Lib. 12-17) | grc | 1,535 | No | No | 0 | 0 |
| tlg0057.tlg032 | Galen | De placitis Hippocratis et Platonis | grc | 1,531 | No | No | 0 | 0 |
| tlg2018.tlg002 | Eusebius of Caesarea | Historia Ecclesiastica | grc | 1,520 | Yes | Yes | 1 | 1 |
| tlg4033.tlg003 | Anonymi In Aristotelis Ethica Nicomachea | In Ethica Nicomachea Paraphrasis (Pseudepigraphum Olim A Constantino Palaeocappa confectum et olim sub auctore Heliodoro Prusensi vel Andronico Rhodio vel Olympiodoro) | grc | 1,484 | No | No | 0 | 0 |
| tlg2115.tlg060 | Hippolytus | Refutatio Omnium Haeresium (= Philosophumena) | grc | 1,435 | No | No | 0 | 0 |
| tlg4015.tlg007 | John Philoponus | In Libros De Generatione Animalium Commentaria | grc | 1,410 | No | No | 0 | 0 |
| tlg0018.tlg024 | Philo Judaeus | De Specialibus Legibus (lib. i‑iv) | grc | 1,392 | Yes | Yes | 1 | 1 |
| tlg4102.tlg012 | Catenae (Novum Testamentum) | Catena In Epistulam I Ad Corinthios (Typus Vaticanus) (e Cod. Paris. gr. 227) | grc | 1,387 | No | No | 0 | 0 |
| tlg2042.tlg058 | Origen | Selecta in Psalmos [Dub.] | grc | 1,384 | No | No | 0 | 0 |
| tlg2001.tlg039 | Themistius | In Aristotelis Physica Paraphrasis | grc | 1,367 | No | No | 0 | 0 |
| tlg0057.tlg011 | Galen | De anatomicis administrationibus | grc | 1,274 | No | No | 0 | 0 |
| tlg4026.tlg001 | Anonymi in Aristotelis Artem Rhetoricam | In Aristotelis artem rhetoricam commentarium | grc | 1,269 | No | No | 0 | 0 |
| tlg0732.tlg008 | Alexander of Aphrodisias | In Aristotelis Meteorologicorum Libros Commentaria | grc | 1,257 | No | No | 0 | 0 |
| tlg0086.tlg014 | Aristotle | Historia animalium | grc | 1,241 | No | No | 0 | 0 |
| tlg4102.tlgX02 | Catenae (Novum Testamentum) | Commentarius In Apocalypsin | grc | 1,227 | No | No | 0 | 0 |
| tlg2001.tlg042 | Themistius | Quae Fertur In Aristotelis Analyticorum Priorum Librum I | grc | 1,222 | No | No | 0 | 0 |
| tlg0644.tlg001 | Aristophanes of Byzantium | Historiae Animalium Epitome | grc | 1,220 | No | No | 0 | 0 |
| tlg0616.tlg001 | Polyaenus Macedo | Strategemata | grc | 1,220 | No | No | 0 | 0 |
| tlg0087.tlg011 | Aelius Herodianus | Περὶ ὀρθογραφίας | grc | 1,215 | No | No | 0 | 0 |
| tlg0615.tlg001 | Aspasius | In Ethica Nichomachea Commentaria | grc | 1,199 | No | No | 0 | 0 |
| tlg4084.tlg001 | Zosimus | Historia Nova | grc | 1,192 | No | No | 0 | 0 |
| tlg0057.tlg057 | Galen | De locis affectis | grc | 1,155 | No | No | 0 | 0 |
| tlg0732.tlgX01 | Alexander of Aphrodisias | In Aristotelis Sophisticos Elenchos Commentarius [Sp.] | grc | 1,142 | No | No | 0 | 0 |
| tlg4015.tlg001 | John Philoponus | In Aristotelis Categorias Commentarium | grc | 1,120 | No | No | 0 | 0 |
| tlg0057.tlg087 | Galen | In Hippocratis De victu acutorum | grc | 1,119 | No | No | 0 | 0 |
| tlg0057.tlg036 | Galen | De sanitate tuenda | grc | 1,098 | No | No | 0 | 0 |
| tlg0087.tlg009 | Aelius Herodianus | Περὶ παθῶν | grc | 1,070 | No | No | 0 | 0 |
| tlg4017.tlg001 | Syrianus | In Aristotelis Metaphysica Commentaria | grc | 1,067 | No | No | 0 | 0 |
| tlg4102.tlg001 | Catenae (Novum Testamentum) | Catena In Matthaeum (Catena Integra) (E Cod. Paris. Coislin. Gr. 23) | grc | 1,041 | No | No | 0 | 0 |
| tlg0093.tlg001 | Theophrastus | Enquiry into Plants | grc | 1,035 | No | No | 0 | 0 |
| tlg0086.tlg036 | Aristotle | Problemata | grc | 1,003 | No | No | 0 | 0 |
| tlg0658.tlg001 | Heliodorus of Emesa | Aethiopica | grc | 999 | No | No | 0 | 0 |
| tlg4016.tlg002 | Ammonius | In Aristotelis Categorias Commentarius | grc | 997 | No | No | 0 | 0 |
| tlg4024.tlg001 | Agathias Scholasticus | Historiae | grc | 986 | No | No | 0 | 0 |
| tlg4102.tlg005 | Catenae (Novum Testamentum) | Catena In Joannem (Catena Integra) (e codd. Paris. Coislin. 23 + Oxon. Bodl. Auct. T.1.4) | grc | 971 | No | No | 0 | 0 |
| tlg4030.tlg001 | Sophonias | In Aristotelis Libros De Anima Paraphrasis | grc | 961 | No | No | 0 | 0 |
| tlg0732.tlg007 | Alexander of Aphrodisias | In Librum De Sensu Commentarium | grc | 950 | No | No | 0 | 0 |
| tlg2042.tlg019 | Origen | Philocalia | grc | 948 | No | No | 0 | 0 |
| tlg2032.tlg001 | Pappus Alexandrinus | Synagoge | grc | 936 | No | No | 0 | 0 |
| tlg1551.tlg001 | Oracula Sibyllina | Oracula | grc | 934 | No | No | 0 | 0 |
| tlg2733.tlg001 | Evagrius, Scholasticus | Historia Ecclesiastica | grc | 927 | No | No | 0 | 0 |
| tlg4016.tlg001 | Ammonius | In Porphyrii Isagogen Sive Quinque Voces | grc | 926 | No | No | 0 | 0 |
| tlg2042.tlg079 | Origen | Commentarii in evangelium Joannis (lib. 19, 20, 28, 32) | grc | 919 | No | No | 0 | 0 |
| tlg4015.tlg005 | John Philoponus | In Aristotelis Meteorologicorum Librum Primum Commentarium | grc | 912 | No | No | 0 | 0 |
| tlg2768.tlg001 | Gelasius | Historia Ecclesiastica | grc | 905 | No | No | 0 | 0 |
| tlg0093.tlg002 | Theophrastus | On the Causes of Plants | grc | 903 | No | No | 0 | 0 |
| tlg1264.tlg002 | Chrysippus | Fragmenta Moralia | grc | 902 | No | No | 0 | 0 |
| tlg5029.tlg001 | Scholia in Lucianum | Scholia in Lucianum | grc | 898 | No | No | 0 | 0 |
| tlg1271.tlg006 | Clemens Romanus (Clement of Rome) | Homiliae [Sp.] | grc | 883 | No | No | 0 | 0 |
| tlg0086.tlg026 | Aristotle | Meteorologica | grc | 866 | No | No | 0 | 0 |
| tlg0527.tlg027 | Septuaginta | Psalmi | grc | 859 | No | No | 0 | 0 |
| tlg0553.tlg001 | Artemidorus | Ονειροκριτικά | grc | 856 | No | No | 0 | 0 |
| tlg0555.tlg002 | Clement of Alexandria | Paedagogus | grc | 841 | No | No | 0 | 0 |
| tlg4020.tlg002 | Elias Neoplatonicus | Eliae (Olim Davidis) In Aristotelis Categorias Commentarium | grc | 824 | No | No | 0 | 0 |
| tlg0732.tlg012 | Alexander of Aphrodisias | Quaestiones | grc | 823 | No | No | 0 | 0 |
| tlg0732.tlg011 | Alexander of Aphrodisias | De anima libri mantissa | grc | 820 | No | No | 0 | 0 |
| tlg0544.tlg001 | Sextus Empiricus | Pyrrhoniae Hypotyposes | grc | 820 | Yes | Yes | 1 | 1 |
| tlg0627.tlg006 | Hippocrates | Epidemiarum | grc | 806 | No | No | 0 | 0 |
| tlg0018.tlg022 | Philo Judaeus | De Vita Mosis (Lib. I-II) | grc | 803 | Yes | Yes | 1 | 1 |
| tlg0565.tlg001 | Soranus | Gynaeciorum Libri IV | grc | 800 | No | No | 0 | 0 |
| tlg4034.tlg002 | Michael of Ephesus | In Parva Naturalia Commentaria | grc | 797 | No | No | 0 | 0 |
| tlg0086.tlg031 | Aristotle | Physica | grc | 790 | No | No | 0 | 0 |
| tlg2042.tlg016 | Origen | Homiliae In Lucam | grc | 788 | No | No | 0 | 0 |
| tlg0614.tlg001 | Babrius | Fabulae Aesopeae | grc | 787 | No | No | 0 | 0 |
| tlg0363.tlg007 | Claudius Ptolemaeus | Apotelesmatica (= Tetrabiblos) | grc | 785 | No | No | 0 | 0 |
| tlg0645.tlg003 | Justin Martyr | Dialogue with Trypho | grc | 769 | No | No | 0 | 0 |
| tlg0057.tlg095 | Galen | In Hippocratis De articulis | grc | 759 | No | No | 0 | 0 |
| tlg2001.tlg040 | Themistius | In Aristotelis Libros De Anima Paraphrasis | grc | 751 | No | No | 0 | 0 |
| tlg2018.tlg020 | Eusebius of Caesarea | Vita Constantini | grc | 736 | No | No | 0 | 0 |
| tlg0086.tlg001 | Aristotle | Analytica priora | grc | 736 | No | No | 0 | 0 |
| tlg0057.tlg037 | Galen | De alimentorum facultatibus | grc | 735 | No | No | 0 | 0 |
| tlg4102.tlg002 | Catenae (Novum Testamentum) | Catena In Marcum (Recensio ii) (E Codd. Oxon. Bodl. Laud. 33 + Paris. Coislin. 23 + Paris. gr. 178) | grc | 733 | No | No | 0 | 0 |
| tlg2021.tlg001 | Epiphanius | Ancoratus | grc | 728 | No | No | 0 | 0 |
| tlg4021.tlg002 | David the Invincible | In Porphyrii Isagogen Commentarium | grc | 728 | No | No | 0 | 0 |
| tlg0057.tlg059 | Galen | De differentiis pulsuum | grc | 724 | No | No | 0 | 0 |
| tlg5034.tlg001b | Scholia in Pindarum | Scholia in Pindarum Pythian Odes | grc | 722 | No | No | 0 | 0 |
| tlg2018.tlg023 | Eusebius of Caesarea | Generalis elementaria introductio (= Eclogae propheticae) | grc | 720 | No | No | 0 | 0 |
| tlg0087.tlg013 | Aelius Herodianus | Περὶ κλίσεως ὀνομάτων | grc | 718 | No | No | 0 | 0 |
| tlg4089.tlg004 | Theodoret, Bishop of Cyrus | Historia Religiosa | grc | 716 | No | No | 0 | 0 |
| tlg0527.tlg049 | Septuaginta | Jeremias | grc | 715 | No | No | 0 | 0 |
| tlg0057.tlg100 | Galen | In Hippocratis De fracturis | grc | 711 | No | No | 0 | 0 |
| tlg0732.tlg010 | Alexander of Aphrodisias | De anima | grc | 696 | No | No | 0 | 0 |
| tlg5023.tlg013 | Scholia in Euripidem | Scholia in Euripidis Hippolytum | grc | 694 | No | No | 0 | 0 |
| tlg0057.tlg101 | Galen | In Hippocratis De officina medici | grc | 689 | No | No | 0 | 0 |
| tlg0527.tlg048 | Septuaginta | Isaias | grc | 689 | Yes | Yes | 1 | 1 |
| tlg0015.tlg001 | Herodian | Ab excessu divi Marci | grc | 684 | No | No | 0 | 0 |
| tlg2042.tlg021 | Origen | In Jeremiam (Homiliae 12-20) | grc | 679 | No | No | 0 | 0 |
| tlg4102.tlg004 | Catenae (Novum Testamentum) | Catena In Lucam (Typus B) (e codd. Paris. Coislin. 23 + Oxon. Bodl. Misc. 182) | grc | 679 | No | No | 0 | 0 |
| tlg4019.tlg002 | Olympiodorus | In Categorias Commentarium | grc | 674 | No | No | 0 | 0 |
| tlg0627.tlg036 | Hippocrates | De muliebribus | grc | 655 | No | No | 0 | 0 |
| tlg4102.tlg010 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Romanos (Typus Vaticanus) (E Cod. Oxon. Bodl. Auct. E.2.20 [= Misc. 48]) | grc | 648 | No | No | 0 | 0 |
| tlg0530.tlg029 | Pseudo-Galen | De remediis parabilibus | grc | 643 | No | No | 0 | 0 |
| tlg0656.tlg002 | Dioscurides Pedianus | Euporista vel De simplicibus medicinis | grc | 639 | No | No | 0 | 0 |
| tlg0592.tlg004 | Hermogenes | Περὶ ἰδεῶν λόγου | grc | 638 | No | No | 0 | 0 |
| tlg2058.tlg001 | Philostorgius | Historia ecclesiastica (fragmenta ap. Photium) | grc | 634 | No | No | 0 | 0 |
| tlg2959.tlg001 | Methodius | Symposium Sive Convivium Decem Virginum | grc | 624 | No | No | 0 | 0 |
| tlg0057.tlg099 | Galen | In Hippocratis Prognosticum | grc | 621 | No | No | 0 | 0 |
| tlg4027.tlg001 | Anonymi In Aristotelis Categorias | Paraphrasis Categoriarum | grc | 620 | No | No | 0 | 0 |
| tlg0527.tlg053 | Septuaginta | Ezechiel | grc | 619 | No | No | 0 | 0 |
| tlg1724.tlg001 | Theon Smyrnaeus | De utilitate mathematicae | grc | 606 | No | No | 0 | 0 |
| tlg0527.tlg001 | Septuaginta | Genesis | grc | 603 | No | No | 0 | 0 |
| tlg1194.tlg001 | Aristonicus of Alexandria | De signis Odysseae | grc | 602 | No | No | 0 | 0 |
| tlg0086.tlg012 | Aristotle | De Generatione Animalium | grc | 596 | No | No | 0 | 0 |
| tlg2018.tlg009 | Eusebius of Caesarea | De Ecclesiastica Theologia | grc | 592 | No | No | 0 | 0 |
| tlg0086.tlg044 | Aristotle | Topica | grc | 581 | No | No | 0 | 0 |
| tlg4016.tlg004 | Ammonius | In Aristotelis Analyticorum Priorum Librum I Commentarium | grc | 581 | No | No | 0 | 0 |
| tlg0096.tlg002 | Aesop | Fabulae | grc | 578 | No | No | 0 | 0 |
| tlg0018.tlg002 | Philo Judaeus | Legum Allegoriarum Libri I-III | grc | 576 | Yes | Yes | 1 | 1 |
| tlg4020.tlg001 | Elias Neoplatonicus | In Porphyrii Isagogen | grc | 562 | No | No | 0 | 0 |
| tlg0627.tlg023 | Hippocrates | De morbis i-iii | grc | 559 | No | No | 0 | 0 |
| tlg0087.tlg007 | Aelius Herodianus | Περὶ Ἰλιακῆς προσῳδίας | grc | 556 | No | No | 0 | 0 |
| tlg4034.tlg003 | Michael of Ephesus | In Libros De Partibus Animalium Commentaria | grc | 556 | No | No | 0 | 0 |
| tlg0018.tlg019 | Philo Judaeus | De Somniis (lib. i-ii) | grc | 550 | Yes | Yes | 1 | 1 |
| tlg2023.tlg006 | Iamblichus | De Mysteriis | grc | 549 | No | No | 0 | 0 |
| tlg0082.tlg001 | Apollonius Dyscolus | De pronominibus | grc | 544 | No | No | 0 | 0 |
| tlg5034.tlg001c | Scholia in Pindarum | Scholia in Pindarum Nemean Odes | grc | 543 | No | No | 0 | 0 |
| tlg0057.tlg056 | Galen | De difficultate respirationis | grc | 528 | No | No | 0 | 0 |
| tlg2042.tlg009 | Origen | In Jeremiam (Homiliae 1-11) | grc | 523 | No | No | 0 | 0 |
| tlg0057.tlg010 | Galen | De naturalibus facultatibus | grc | 523 | No | No | 0 | 0 |
| tlg0086.tlg030 | Aristotle | De partibus animalium | grc | 516 | No | No | 0 | 0 |
| tlg0099.tlg004 | Strabo | Geographiae Chrestomathia | grc | 515 | No | No | 0 | 0 |
| tlg0057.tlg062 | Galen | De praesagitione ex pulsibus | grc | 512 | No | No | 0 | 0 |
| tlg4102.tlg020 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Ephesios (Typus Parisinus) (E Cod. Coislin. 204) | grc | 510 | No | No | 0 | 0 |
| tlg0057.tlg060 | Galen | De dignoscendis pulsibus | grc | 508 | No | No | 0 | 0 |
| tlg1482.tlg001 | Cyranides | Cyranides | grc | 506 | No | No | 0 | 0 |
| tlg0527.tlg004 | Septuaginta | Numbers | grc | 500 | No | No | 0 | 0 |
| tlg2042.tlg006 | Origen | Fragmenta In Evangelium Joannis (In Catenis) | grc | 495 | No | No | 0 | 0 |
| tlg4193.tlg012 | Anonymi In Aristotelis Sophisticos Elenchos | In Aristotelis Sophisticos Elenchos Paraphrasis | grc | 489 | No | No | 0 | 0 |
| tlg0086.tlg003 | Aristotle | Res Publica Atheniensium | grc | 487 | No | No | 0 | 0 |
| tlg0527.tlg002 | Septuaginta | Exodus | grc | 486 | No | No | 0 | 0 |
| tlg0057.tlg078 | Galen | De antidotis | grc | 485 | No | No | 0 | 0 |
| tlg0559.tlg001 | Hero of Alexandria | Pneumatica | grc | 483 | No | No | 0 | 0 |
| tlg0640.tlg001 | Alciphron | Epistulae | grc | 480 | No | No | 0 | 0 |
| tlg0057.tlg044 | Galen | De symptomatum causis | grc | 480 | No | No | 0 | 0 |
| tlg0057.tlg009 | Galen | De temperamentis | grc | 478 | No | No | 0 | 0 |
| tlg2001.tlg038 | Themistius | Analyticorum Posteriorum Paraphrasis | grc | 477 | No | No | 0 | 0 |
| tlg0057.tlg064 | Galen | De crisibus | grc | 477 | No | No | 0 | 0 |
| tlg0527.tlg005 | Septuaginta | Deuteronomy | grc | 474 | No | No | 0 | 0 |
| tlg0082.tlg002 | Apollonius Dyscolus | De adverbiis | grc | 469 | No | No | 0 | 0 |
| tlg1419.tlg001 | Hermas | The Shepherd of Hermas | grc | 468 | No | No | 0 | 0 |
| tlg4102.tlg013 | Catenae (Novum Testamentum) | Catena In Epistulam II Ad Corinthios (Catena Pseudo-Oecumenii) | grc | 465 | No | No | 0 | 0 |
| tlg2023.tlg002 | Iamblichus | Protrepticus | grc | 465 | No | No | 0 | 0 |
| tlg2034.tlg007 | Porphyrius | In Aristotelis Categorias Expositio Per Interrogationem Et Responsionem | grc | 459 | No | No | 0 | 0 |
| tlg0527.tlg034 | Septuaginta | Ecclesiasticus sive Siracides (Sapientia Jesu filii Sirach) | grc | 458 | No | No | 0 | 0 |
| tlg2034.tlg003 | Porphyrius | De abstinentia | grc | 458 | No | No | 0 | 0 |
| tlg0057.tlg061 | Galen | De causis pulsuum | grc | 456 | No | No | 0 | 0 |
| tlg4021.tlg001 | David the Invincible | Prolegomena philosophiae | grc | 454 | No | No | 0 | 0 |
| tlg0086.tlg005 | Aristotle | De caelo | grc | 447 | No | No | 0 | 0 |
| tlg2023.tlg001 | Iamblichus | De Vita Pythagorica | grc | 445 | No | No | 0 | 0 |
| tlg0358.tlg001 | Nicomachus of Gerasa | Introductio arithmetica | grc | 442 | No | No | 0 | 0 |
| tlg1431.tlg003 | Hipparchus | In Arati et Eudoxi phaenomena commentariorum libri iii | grc | 432 | No | No | 0 | 0 |
| tlg3118.tlg001 | Syntipas | Syntipas (translatio Michael Andreopuli) | grc | 431 | No | No | 0 | 0 |
| tlg2042.tlg008 | Origen | De oratione | grc | 428 | No | No | 0 | 0 |
| tlg2042.tlg029 | Origen | Commentarium In Evangelium Matthaei (Lib. 10-11) | grc | 421 | No | No | 0 | 0 |
| tlg2200.tlg00401 | Libanius | Oratio 1 | grc | 415 | No | No | 0 | 0 |
| tlg4034.tlg006 | Michael of Ephesus | In Librum Quintum Ethicorum Nicomacheorum Commentarium | grc | 411 | No | No | 0 | 0 |
| tlg0018.tlg031 | Philo Judaeus | Legatio Ad Gaium | grc | 410 | Yes | Yes | 1 | 1 |
| tlg0081.tlg006 | Dionysius of Halicarnassus | De Demosthenis dictione | grc | 409 | No | No | 0 | 0 |
| tlg0527.tlg013 | Septuaginta | Regnorum III (Regum I In Textu Masoretico) | grc | 407 | No | No | 0 | 0 |
| tlg2022.tlg003 | Gregory of Nazianzus | Christus Patiens [Dub.] (Fort. Auctore Constantino Manasse) | grc | 404 | No | No | 0 | 0 |
| tlg1447.tlg001 | Irenaeus, Saint, Bishop of Lyon | Libros quinque adversus haereses | grc | 398 | No | No | 0 | 0 |
| tlg0527.tlg023 | Septuaginta | Machabaeorum i | grc | 397 | No | No | 0 | 0 |
| tlg0057.tlg085 | Galen | In Hippocratis De natura hominis | grc | 395 | No | No | 0 | 0 |
| tlg9019.tlg001 | Stephanus of Alexandria | In Aristotelis Librum De Interpretatione Commentarium | grc | 393 | No | No | 0 | 0 |
| tlg2036.tlg001 | Dexippus | In Aristotelis Categorias Commentarium | grc | 393 | No | No | 0 | 0 |
| tlg0086.tlg022 | Aristotle | Magna Moralia | grc | 391 | No | No | 0 | 0 |
| tlg2038.tlg001 | Acta Thomae | Acta Thomae | grc | 390 | Yes | Yes | 1 | 1 |
| tlg0527.tlg008 | Septuaginta | Judices (Cod. Alexandrinus) | grc | 387 | No | No | 0 | 0 |
| tlg0592.tlg003 | Hermogenes | Περὶ εὑρέσεως [Sp.] | grc | 384 | No | No | 0 | 0 |
| tlg2035.tlg131 | Athanasius of Alexandria | Oratio II contra Arianos | grc | 383 | No | No | 0 | 0 |
| tlg0018.tlg025 | Philo Judaeus | De Virtutibus | grc | 377 | Yes | Yes | 1 | 1 |
| tlg0006.tlg020 | Euripides | Fragmenta | grc | 377 | No | No | 0 | 0 |
| tlg0057.tlg067 | Galen | Ad Glauconem de methodo medendi | grc | 376 | No | No | 0 | 0 |
| tlg0018.tlg015 | Philo Judaeus | Quis Rerum Divinarum Heres Sit | grc | 372 | Yes | Yes | 1 | 1 |
| tlg0527.tlg011 | Septuaginta | Regnorum I (Samuelis I In Textu Masoretico) | grc | 369 | No | No | 0 | 0 |
| tlg0057.tlg065 | Galen | De diebus decretoriis | grc | 369 | No | No | 0 | 0 |
| tlg3135.tlg011 | Joannes Zonaras | Argumenta | grc | 368 | No | No | 0 | 0 |
| tlg0527.tlg016 | Septuaginta | Paralipomenon II sive Chronicon II | grc | 368 | No | No | 0 | 0 |
| tlg0011.tlg003 | Sophocles | Ajax | grc | 367 | No | No | 0 | 0 |
| stoa0121.stoa001 | Eutropius | Breviarium historiae romanae | grc | 365 | No | No | 0 | 0 |
| tlg4102.tlg019 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Galatas (Typus Parisinus) (E Cod. Coislin. 204) | grc | 363 | No | No | 0 | 0 |
| tlg0527.tlg032 | Septuaginta | Job | grc | 362 | No | No | 0 | 0 |
| tlg0527.tlg003 | Septuaginta | Leviticus | grc | 358 | No | No | 0 | 0 |
| tlg0732.tlg013 | Alexander of Aphrodisias | Ἠθικὰ προβλήματα [Sp.] | grc | 357 | No | No | 0 | 0 |
| tlg1271.tlg012 | Clemens Romanus (Clement of Rome) | Pseudo‑Clementina (epitome de gestis Petri praemetaphrastica) [Sp.] | grc | 355 | No | No | 0 | 0 |
| tlg0098.tlg001 | Zenobius Sophista | Epitome collectionum Lucilli Tarrhaei et Didymi | grc | 355 | No | No | 0 | 0 |
| tlg1272.tlg001 | Cleomedes | De motu circulari corporum caelestium | grc | 353 | No | No | 0 | 0 |
| tlg2023.tlg004 | Iamblichus | In Nicomachi Arithmeticam Introductionem | grc | 353 | No | No | 0 | 0 |
| tlg5031.tlg001 | Scholia in Nicandrum | Scholia et glossae in Nicandri theriaca (scholia vetera et recentiora) | grc | 350 | No | No | 0 | 0 |
| tlg0732.tlg014 | Alexander of Aphrodisias | De fato | grc | 350 | No | No | 0 | 0 |
| tlg0057.tlg045 | Galen | De differentiis febrium | grc | 349 | No | No | 0 | 0 |
| tlg0067.tlg001 | Agatharchides | De Rubro Mari | grc | 348 | No | No | 0 | 0 |
| tlg2042.tlg017 | Origen | Fragmenta In Lucam (In Catenis) | grc | 347 | No | No | 0 | 0 |
| tlg2200.tlg00501 | Libanius | Declamatio 1 | grc | 344 | No | No | 0 | 0 |
| tlg1443.tlg002 | Ignatius of Antioch | Epistulae interpolatae et epistulae suppositiciae (recensio longior) [Sp.] | grc | 343 | No | No | 0 | 0 |
| tlg1271.tlg011 | Clemens Romanus (Clement of Rome) | Pseudo‑Clementina (epitome altera auctore Symeone Metaphrasta) [Sp.] | grc | 343 | No | No | 0 | 0 |
| tlg0527.tlg015 | Septuaginta | Paralipomenon I sive Chronicon I | grc | 342 | No | No | 0 | 0 |
| tlg0081.tlg016 | Dionysius of Halicarnassus | Ars Rhetorica | grc | 342 | No | No | 0 | 0 |
| tlg0527.tlg014 | Septuaginta | Regnorum IV (Regum II In Textu Masoretico) | grc | 341 | No | No | 0 | 0 |
| tlg2034.tlg015 | Porphyrius | Zetemata codicis Vaticani | grc | 339 | No | No | 0 | 0 |
| tlg4102.tlgX03 | Catenae (Novum Testamentum) | Commentarius In Apocalypsin (Pseudo-Oecumenii) (E Cod. Coislin.) | grc | 339 | No | No | 0 | 0 |
| tlg2806.tlg001 | Marcus Diaconus | Vita Porphyrii episcopi Gazensis | grc | 338 | No | No | 0 | 0 |
| tlg0627.tlg010 | Hippocrates | De articulis | grc | 335 | No | No | 0 | 0 |
| tlg0627.tlg031 | Hippocrates | De diaeta | grc | 334 | No | No | 0 | 0 |
| tlg2018.tlg022 | Eusebius of Caesarea | De Laudibus Constantini | grc | 333 | No | No | 0 | 0 |
| tlg0555.tlg001 | Clement of Alexandria | Protrepticus | grc | 332 | No | No | 0 | 0 |
| tlg1383.tlg001 | Geminus | Elementa astronomia | grc | 332 | No | No | 0 | 0 |
| tlg0018.tlg020 | Philo Judaeus | De Abrahamo | grc | 327 | Yes | Yes | 1 | 1 |
| tlg2583.tlg001 | Manetho Astrologus | Apotelesmatica | grc | 325 | No | No | 0 | 0 |
| tlg2586.tlg002 | Menander Rhetor | Περὶ ἐπιδεικτικῶν | grc | 319 | No | No | 0 | 0 |
| tlg2027.tlg001 | Valerius Apsines | Ars rhetorica | grc | 318 | No | No | 0 | 0 |
| tlg2200.tlg00411 | Libanius | Oratio 11 | grc | 317 | No | No | 0 | 0 |
| tlg0527.tlg006 | Septuaginta | Josue Cod. Vaticanus + Cod. Alexandrinus) | grc | 315 | No | No | 0 | 0 |
| tlg0527.tlg012 | Septuaginta | Regnorum II (Samuelis II In Textu Masoretico) | grc | 313 | No | No | 0 | 0 |
| tlg2018.tlg011 | Eusebius of Caesarea | Onomasticon | grc | 313 | No | No | 0 | 0 |
| tlg1304.tlg002 | Democritus | Fragmenta | grc | 313 | No | No | 0 | 0 |
| tlg4072.tlg001 | Eutocius | Commentarii in libros de sphaera et cylindro | grc | 313 | No | No | 0 | 0 |
| tlg1719.tlg001 | Theodosius of Bithynia | Sphaerica | grc | 312 | No | No | 0 | 0 |
| tlg4102.tlg003 | Catenae (Novum Testamentum) | Supplementum et varietas lectionis ad commentarium Chrysostomi in evangelium sancti Matthaei (e cod. Oxon. Bodl. Auct. T.1.4) | grc | 312 | No | No | 0 | 0 |
| tlg0018.tlg001 | Philo Judaeus | De Opificio Mundi | grc | 310 | Yes | Yes | 1 | 1 |
| tlg2035.tlg132 | Athanasius of Alexandria | Oratio III contra Arianos | grc | 310 | No | No | 0 | 0 |
| tlg0018.tlg021 | Philo Judaeus | De Josepho | grc | 310 | Yes | Yes | 1 | 1 |
| tlg2035.tlg130 | Athanasius of Alexandria | Oratio I contra Arianos | grc | 302 | No | No | 0 | 0 |
| tlg0086.tlg002 | Aristotle | De anima | grc | 301 | No | No | 0 | 0 |
| tlg9004.tlg001 | Anonymi In Aristotelis Librum Alterum Analyticorum Posteriorum | Anonymi In Analyticorum Posteriorum Librum Alterum Commentarium | grc | 301 | No | No | 0 | 0 |
| tlg0643.tlg001 | Anonymus Londinensis | Iatrica | grc | 296 | No | No | 0 | 0 |
| tlg0530.tlg012 | Pseudo-Galen | Introductio seu medicus | grc | 296 | No | No | 0 | 0 |
| tlg1725.tlg001 | Theophilus | Ad Autolycum | grc | 295 | No | No | 0 | 0 |
| tlg0527.tlg018 | Septuaginta | Esdras ii (Ezra et Nehemias in textu Masoretico) | grc | 294 | No | No | 0 | 0 |
| tlg0057.tlg021 | Galen | De semine | grc | 292 | No | No | 0 | 0 |
| tlg0552.tlg001 | Archimedes | De sphaera et cylindro | grc | 292 | No | No | 0 | 0 |
| tlg2035.tlg002 | Athanasius of Alexandria | De Incarnatione Verbi | grc | 291 | No | No | 0 | 0 |
| tlg0053.tlg001 | Phalaridis Epistulae | Epistulae | grc | 286 | No | No | 0 | 0 |
| tlg2200.tlg00459 | Libanius | Oratio 59 | grc | 286 | No | No | 0 | 0 |
| tlg2018.tlg007 | Eusebius of Caesarea | Contra Marcellum | grc | 285 | No | No | 0 | 0 |
| tlg0530.tlg043 | Pseudo-Galen | De optima secta ad Thrasybulum | grc | 285 | No | No | 0 | 0 |
| tlg0317.tlg001 | Acta Joannis | Acta Joannis | grc | 275 | Yes | Yes | 1 | 1 |
| tlg0018.tlg004 | Philo Judaeus | De Sacrificiis Abelis Et Caini | grc | 271 | Yes | Yes | 1 | 1 |
| tlg0529.tlg002 | Arius Didymus | Liber de philosophorum sectis (epitome ap. Stobaeum) | grc | 268 | No | No | 0 | 0 |
| tlg0086.tlg013 | Aristotle | De generatione et corruptione | grc | 267 | No | No | 0 | 0 |
| tlg0708.tlg001 | Ammonius Grammaticus | περὶ ὁμοίων καὶ διαφόρων λέξεων | grc | 266 | No | No | 0 | 0 |
| tlg0097.tlg001 | Diogenianus of Heraclea | Paroemiae (epitome operis sub nomine Diogeniani) (e cod. Mazarinco) | grc | 265 | No | No | 0 | 0 |
| tlg0527.tlg029 | Septuaginta | Proverbia | grc | 265 | No | No | 0 | 0 |
| tlg4016.tlg005 | Ammonius | In Aristotelis analytica priora [Sp.] | grc | 263 | No | No | 0 | 0 |
| tlg1286.tlg020 | Hermetica | Fragmenta | grc | 263 | No | No | 0 | 0 |
| tlg0616.tlg002 | Polyaenus Macedo | Excerpta Polyaeni | grc | 263 | No | No | 0 | 0 |
| tlg0088.tlg001 | Aristoxenus | Ἁρμονικὰ στοιχεῖα | grc | 263 | No | No | 0 | 0 |
| tlg2023.tlg003 | Iamblichus | De communi mathematica scientia | grc | 262 | No | No | 0 | 0 |
| tlg1765.tlg003 | Vitae Aesopi | Vita Aesopi Pl vel Accursiana (sub auctore Maximo Planude) (recensio 1) | grc | 260 | No | No | 0 | 0 |
| tlg0018.tlg018 | Philo Judaeus | De Mutatione Nominum | grc | 260 | Yes | Yes | 1 | 1 |
| tlg0559.tlg010 | Hero of Alexandria | Stereometrica | grc | 260 | No | No | 0 | 0 |
| tlg0552.tlg003 | Archimedes | De conoidibus et sphaeroidibus | grc | 260 | No | No | 0 | 0 |
| tlg0057.tlg063 | Galen | Synopsis librorum suorum de pulsibus | grc | 258 | No | No | 0 | 0 |
| tlg0057.tlg007 | Galen | Ars Medica | grc | 257 | No | No | 0 | 0 |
| tlg5034.tlg001d | Scholia in Pindarum | Scholia in Pindarum Isthmian Odes | grc | 257 | No | No | 0 | 0 |
| tlg1799.tlg007 | Euclid | Data | grc | 256 | No | No | 0 | 0 |
| tlg2200.tlg00534 | Libanius | Declamatio 34 | grc | 256 | No | No | 0 | 0 |
| tlg0018.tlg029 | Philo Judaeus | De Aeternitate Mundi | grc | 253 | Yes | Yes | 1 | 1 |
| tlg0085.tlg005 | Aeschylus | Agamemnon | grc | 253 | No | No | 0 | 0 |
| tlg0627.tlg032 | Hippocrates | De affectionibus interioribus | grc | 253 | No | No | 0 | 0 |
| tlg0527.tlg024 | Septuaginta | Machabaeorum ii | grc | 252 | No | No | 0 | 0 |
| tlg5019.tlg001 | Scholia in Dionysium Periegetam | Scholia in Dionysii Byzantii per Bosporum navigationem (scholia vetera) | grc | 252 | No | No | 0 | 0 |
| tlg2200.tlg00464 | Libanius | Oratio 64 | grc | 251 | No | No | 0 | 0 |
| tlg2959.tlg002 | Methodius | De Libero Arbitrio | grc | 250 | No | No | 0 | 0 |
| tlg1271.tlg001 | Clemens Romanus (Clement of Rome) | Epistula I ad Corinthios | grc | 248 | No | No | 0 | 0 |
| tlg4102.tlg021 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Philippenses (Typus Parisinus) (e cod. Coislin. 204) | grc | 247 | No | No | 0 | 0 |
| tlg2042.tlg075 | Origen | Expositio in Proverbia (fragmenta e catenis) | grc | 246 | No | No | 0 | 0 |
| tlg0018.tlg014 | Philo Judaeus | De Migratione Abrahami | grc | 246 | Yes | Yes | 1 | 1 |
| tlg0018.tlg011 | Philo Judaeus | De Ebrietate | grc | 245 | Yes | Yes | 1 | 1 |
| tlg0087.tlg026 | Aelius Herodianus | Περὶ παρωνύμων | grc | 245 | No | No | 0 | 0 |
| tlg0559.tlg006 | Hero of Alexandria | Metrica | grc | 243 | No | No | 0 | 0 |
| tlg2001.tlg041 | Themistius | (Sophoniae) In Parva Naturalia Commentarium | grc | 237 | No | No | 0 | 0 |
| tlg0018.tlg017 | Philo Judaeus | De Fuga Et Inventione | grc | 235 | Yes | Yes | 1 | 1 |
| tlg0545.tlg004 | Aelian | Fragmenta | grc | 234 | No | No | 0 | 0 |
| tlg0018.tlg027 | Philo Judaeus | Quod Omnis Probus Liber Sit | grc | 234 | Yes | Yes | 1 | 1 |
| tlg0087.tlg021 | Aelius Herodianus | Περὶ ῥημάτων | grc | 231 | No | No | 0 | 0 |
| tlg0087.tlg033 | Aelius Herodianus | Περὶ μονήρους λέξεως | grc | 227 | No | No | 0 | 0 |
| tlg1595.tlg221 | Philodemus | De Musica Librorum Quae Exstant | grc | 227 | No | No | 0 | 0 |
| tlg2948.tlg001 | Acta Philippi | Acta Philippi | grc | 224 | Yes | Yes | 1 | 1 |
| tlg5031.tlg002 | Scholia in Nicandrum | Scholia et glossae in Nicandri alexipharmaca (scholia vetera et recentiora) | grc | 222 | No | No | 0 | 0 |
| tlg0627.tlg017 | Hippocrates | Coa praesagia | grc | 222 | No | No | 0 | 0 |
| tlg0018.tlg006 | Philo Judaeus | De Posteritate Caini | grc | 219 | Yes | Yes | 1 | 1 |
| tlg0018.tlg026 | Philo Judaeus | De Praemiis Et Poenis Et De Exsecrationibus | grc | 218 | Yes | Yes | 1 | 1 |
| tlg0018.tlg005 | Philo Judaeus | Quod Deterius Potiori Insidiari Soleat | grc | 217 | Yes | Yes | 1 | 1 |
| tlg0592.tlg002 | Hermogenes | Περὶ στάσεων | grc | 217 | No | No | 0 | 0 |
| tlg0093.tlg010x09 | Theophrastus | Fragmenta varia | grc | 216 | No | No | 0 | 0 |
| tlg1414.tlg001 | Heraclitus | Allegoriae (= Quaestiones Homericae) | grc | 216 | No | No | 0 | 0 |
| tlg0057.tlg008 | Galen | De elementis ex Hippocrate | grc | 215 | No | No | 0 | 0 |
| tlg0018.tlg013 | Philo Judaeus | De Confusione Linguarum | grc | 212 | Yes | Yes | 1 | 1 |
| tlg2018.tlg021 | Eusebius of Caesarea | Constantini imperatoris oratio ad coetum sanctorum | grc | 210 | No | No | 0 | 0 |
| tlg0085.tlg001 | Aeschylus | Supplices | grc | 210 | No | No | 0 | 0 |
| tlg2022.tlg008 | Gregory of Nazianzus | De Theologia (Orat. 28) | grc | 210 | No | No | 0 | 0 |
| tlg0018.tlg023 | Philo Judaeus | De Decalogo | grc | 209 | Yes | Yes | 1 | 1 |
| tlg0018.tlg008 | Philo Judaeus | Quod Deus Sit Immutabilis | grc | 208 | Yes | Yes | 1 | 1 |
| tlg0057.tlg018 | Galen | De motu musculorum | grc | 208 | No | No | 0 | 0 |
| tlg0018.tlg030 | Philo Judaeus | In Flaccum | grc | 207 | Yes | Yes | 1 | 1 |
| tlg0018.tlg009 | Philo Judaeus | De Agricultura | grc | 206 | Yes | Yes | 1 | 1 |
| tlg2042.tlg011 | Origen | Fragmenta In Lamentationes (In Catenis de Prophetis) | grc | 205 | No | No | 0 | 0 |
| tlg3156.tlg001 | Anonymi Exegesis in Hesiodi Theogoniam | Exegesis in Hesiodi theogoniam | grc | 205 | No | No | 0 | 0 |
| tlg4034.tlg005 | Michael of Ephesus | In librum de animalium incessu commentarium | grc | 205 | No | No | 0 | 0 |
| tlg0018.tlg016 | Philo Judaeus | De Congressu Eruditionis Gratia | grc | 204 | Yes | Yes | 1 | 1 |
| tlg0628.tlg001 | Musonius Rufus | Dissertationum a Lucio digestarum reliquiae | grc | 203 | No | No | 0 | 0 |
| tlg0627.tlg033 | Hippocrates | De natura muliebri | grc | 203 | No | No | 0 | 0 |
| tlg0018.tlg010 | Philo Judaeus | De Plantatione | grc | 200 | Yes | Yes | 1 | 1 |
| tlg1799.tlg009 | Euclid | Optica | grc | 199 | No | No | 0 | 0 |
| tlg0085.tlg006 | Aeschylus | Libation Bearers | grc | 199 | No | No | 0 | 0 |
| tlg0627.tlg016 | Hippocrates | Prorrheticon I | grc | 198 | No | No | 0 | 0 |
| tlg0527.tlg057 | Septuaginta | Daniel (Theodotionis versio) | grc | 197 | No | No | 0 | 0 |
| tlg2200.tlg00523 | Libanius | Declamatio 23 | grc | 197 | No | No | 0 | 0 |
| tlg0057.tlg102 | Galen | De musculorum dissectione ad tirones | grc | 196 | No | No | 0 | 0 |
| tlg0627.tlg055 | Hippocrates | Epistulae, Decretum, Orationes | grc | 196 | No | No | 0 | 0 |
| tlg0527.tlg056 | Septuaginta | Daniel (translatio Graeca) | grc | 196 | No | No | 0 | 0 |
| tlg0645.tlg001 | Justin Martyr | Apologia I | grc | 196 | No | No | 0 | 0 |
| tlg2200.tlg00505 | Libanius | Declamatio 5 | grc | 194 | No | No | 0 | 0 |
| tlg0671.tlg001 | Philumenus | De venenatis animalibus eorumque remediis | grc | 194 | No | No | 0 | 0 |
| tlg0732.tlg001 | Alexander of Aphrodisias | De mixtione | grc | 194 | No | No | 0 | 0 |
| tlg0527.tlg026 | Septuaginta | Machabaeorum iv | grc | 193 | No | No | 0 | 0 |
| tlg2200.tlg00504 | Libanius | Declamatio 4 | grc | 192 | No | No | 0 | 0 |
| tlg4102.tlg034 | Catenae (Novum Testamentum) | Catena In Epistulam I Ad Timotheum (E Cod. Paris. Coislin. 204) | grc | 192 | No | No | 0 | 0 |
| tlg1799.tlg012 | Euclid | Phaenomena | grc | 192 | No | No | 0 | 0 |
| tlg0087.tlg008 | Aelius Herodianus | Περὶ Ὀδυσσειακῆς προσῳδίας | grc | 191 | No | No | 0 | 0 |
| tlg3118.tlg002 | Syntipas | Narrationes de Syntipa | grc | 191 | No | No | 0 | 0 |
| tlg0057.tlg033 | Galen | Thrasybulus sive utrum medicinae sit an gymnasticae hygieine | grc | 190 | No | No | 0 | 0 |
| tlg1463.tlg001 | Liber Enoch | Apocalypsis Enochi | grc | 188 | No | No | 0 | 0 |
| tlg0086.tlg040 | Aristotle | De sophisticis elenchis | grc | 187 | No | No | 0 | 0 |
| tlg4102.tlg022 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Colossenses (Typus Parisinus) (E Cod. Coislin. 204) | grc | 186 | No | No | 0 | 0 |
| tlg2022.tlg011 | Gregory of Nazianzus | De Spiritu Sancto (Orat. 31) | grc | 184 | No | No | 0 | 0 |
| tlg2200.tlg00549 | Libanius | Declamatio 49 | grc | 184 | No | No | 0 | 0 |
| tlg1799.tlg010 | Euclid | Opticorum recensio Theonis | grc | 184 | No | No | 0 | 0 |
| tlg2041.tlg001 | Marcellus of Ankara | Fragmenta | grc | 184 | No | No | 0 | 0 |
| tlg0057.tlg079 | Galen | De theriaca ad Pisonem | grc | 183 | No | No | 0 | 0 |
| tlg0086.tlg039 | Aristotle | De plantis | grc | 181 | No | No | 0 | 0 |
| tlg2233.tlg001 | Pseudo-Polemon | Physiognomonica (Epitome Adamantiana) | grc | 181 | No | No | 0 | 0 |
| tlg4102.tlg007 | Catenae (Novum Testamentum) | Supplementum Et Varietas Lectionis Ad Catenam In Evangelium Sancti Joannis (e cod. Bodl. B.) | grc | 181 | No | No | 0 | 0 |
| tlg5022.tlg002 | Scholia in Euclidem | Scholia in Euclidis Data | grc | 181 | No | No | 0 | 0 |
| tlg2200.tlg00540 | Libanius | Declamatio 40 | grc | 181 | No | No | 0 | 0 |
| tlg0527.tlg020 | Septuaginta | Judith | grc | 180 | No | No | 0 | 0 |
| tlg0085.tlg002 | Aeschylus | Persians | grc | 180 | No | No | 0 | 0 |
| tlg0527.tlg017 | Septuaginta | Esdras i (liber apocryphus) | grc | 179 | No | No | 0 | 0 |
| tlg4174.tlg001 | Paraphrases in Dioynsium Periegetam | Paraphrases in Dioynsium Periegetam | grc | 179 | No | No | 0 | 0 |
| tlg0559.tlg007 | Hero of Alexandria | Dioptra | grc | 178 | No | No | 0 | 0 |
| tlg0627.tlg009 | Hippocrates | De fracturis | grc | 178 | No | No | 0 | 0 |
| tlg0057.tlg050 | Galen | De plenitudine | grc | 178 | No | No | 0 | 0 |
| tlg0693.tlg001 | Albinus | Handbook of Platonism | grc | 178 | No | No | 0 | 0 |
| tlg0085.tlg004 | Aeschylus | Seven Against Thebes | grc | 177 | No | No | 0 | 0 |
| tlg1210.tlg002 | Autolycus | De Ortibus et Occasibus | grc | 175 | No | No | 0 | 0 |
| tlg0627.tlg012 | Hippocrates | Aphorismi | grc | 175 | No | No | 0 | 0 |
| tlg0085.tlg007 | Aeschylus | Eumenides | grc | 174 | No | No | 0 | 0 |
| tlg0086.tlg027 | Aristotle | Mirabilium auscultationes | grc | 174 | No | No | 0 | 0 |
| tlg2042.tlg048 | Origen | Selecta in Genesim | grc | 174 | No | No | 0 | 0 |
| tlg0085.tlg003 | Aeschylus | Prometheus Bound | grc | 172 | No | No | 0 | 0 |
| tlg1269.tlg002 | Cleanthes | Testimonia et Fragmenta | grc | 172 | No | No | 0 | 0 |
| tlg9007.tlg001 | Appendix Proverbiorum | Appendix Proverbiorum | grc | 171 | No | No | 0 | 0 |
| tlg0057.tlg006 | Galen | De constitutione artis medicae ad Patrophilum | grc | 170 | No | No | 0 | 0 |
| tlg1443.tlg001 | Ignatius of Antioch | Epistulae vii genuinae | grc | 169 | No | No | 0 | 0 |
| tlg0018.tlg003 | Philo Judaeus | De Cherubim | grc | 169 | Yes | Yes | 1 | 1 |
| tlg0731.tlg001 | Adamantius Judaeus | Physiognomonica | grc | 169 | No | No | 0 | 0 |
| tlg2042.tlg010 | Origen | Fragmenta In Jeremiam (In Catenis) | grc | 168 | No | No | 0 | 0 |
| tlg2042.tlg007 | Origen | Exhortatio ad martyrium | grc | 167 | No | No | 0 | 0 |
| tlg0057.tlg070 | Galen | De curandi ratione per venae sectionem | grc | 167 | No | No | 0 | 0 |
| tlg0082.tlg003 | Apollonius Dyscolus | De Conjuctionibus | grc | 166 | No | No | 0 | 0 |
| tlg0022.tlg001 | Nicander of Colophon | Theriaca | grc | 166 | No | No | 0 | 0 |
| tlg0527.tlg033 | Septuaginta | Sapientia Salomonis | grc | 165 | No | No | 0 | 0 |
| tlg0057.tlg038 | Galen | De rebus boni malique suci | grc | 165 | No | No | 0 | 0 |
| tlg4003.tlg001 | Marcianus, of Heraclea | Periplus maris exteri | grc | 165 | No | No | 0 | 0 |
| tlg1320.tlg001 | Diogenes Babylonius | Testimonia et Fragmenta | grc | 164 | No | No | 0 | 0 |
| tlg0552.tlg004 | Archimedes | De lineis spiralibus | grc | 164 | No | No | 0 | 0 |
| tlg0559.tlg002 | Hero of Alexandria | De automatis | grc | 164 | No | No | 0 | 0 |
| tlg4102.tlg041 | Catenae (Novum Testamentum) | Catena in epistulam Petri i (catena Andreae) (e cod. Oxon. coll. nov. 58) | grc | 161 | No | No | 0 | 0 |
| tlg0057.tlg083 | Galen | De praenotione ad Epigenem | grc | 160 | No | No | 0 | 0 |
| tlg0530.tlg006 | Pseudo-Galen | Ad Gaurum quomodo animetur fetus | grc | 159 | No | No | 0 | 0 |
| tlg2200.tlg00517 | Libanius | Declamatio 17 | grc | 159 | No | No | 0 | 0 |
| tlg5023.tlg012 | Scholia in Euripidem | Scholia in Euripidis Troiades | grc | 158 | No | No | 0 | 0 |
| tlg0057.tlg081 | Galen | Institutio logica | grc | 158 | No | No | 0 | 0 |
| tlg1799.tlg016 | Euclid | Fragmenta | grc | 157 | No | No | 0 | 0 |
| tlg1205.tlg001 | Athenagoras | Legatio sive Supplicatio pro Christianis | grc | 156 | No | No | 0 | 0 |
| tlg0607.tlg001 | Aelius Theon | Προγυμνάσματα | grc | 155 | No | No | 0 | 0 |
| tlg0065.tlg001 | Scylax of Caryanda | Periplus Scylacis | grc | 155 | No | No | 0 | 0 |
| tlg4102.tlg043 | Catenae (Novum Testamentum) | Catena in epistulam Joannis i (catena Andreae) (e cod. Oxon. coll. nov. 58) | grc | 155 | No | No | 0 | 0 |
| tlg2018.tlg010 | Eusebius of Caesarea | De Theophania (Fragmenta) | grc | 155 | No | No | 0 | 0 |
| tlg4034.tlg004 | Michael of Ephesus | In libros de animalium motione commentarium | grc | 154 | No | No | 0 | 0 |
| tlg2042.tlg078 | Origen | Scholia in Lucam (fragmenta e cod. Venet. 28) | grc | 152 | No | No | 0 | 0 |
| tlg2586.tlg001 | Menander Rhetor | Διαίρεσις τῶν ἐπιδεικτικῶν | grc | 152 | No | No | 0 | 0 |
| tlg0057.tlg069 | Galen | De venae sectione adversus Erasistrateos Romae degentes | grc | 151 | No | No | 0 | 0 |
| tlg4102.tlg040 | Catenae (Novum Testamentum) | Catena In Epistulam Jacobi (Catena Andreae) | grc | 151 | No | No | 0 | 0 |
| tlg1766.tlg001 | Tatianus | Oratio ad Graecos | grc | 151 | No | No | 0 | 0 |
| tlg0527.tlg019 | Septuaginta | Esther | grc | 150 | No | No | 0 | 0 |
| tlg1701.tlg001 | Testamentum Abrahae | Testamentum Abrahae (recensio A) | grc | 150 | No | No | 0 | 0 |
| tlg0086.tlg048 | Aristotle | Divisiones Aristoteleae | grc | 149 | No | No | 0 | 0 |
| tlg0057.tlg096 | Galen | De Humero iis Modis Prolapso quos Hippocrates non Vidit | grc | 149 | No | No | 0 | 0 |
| tlg2022.tlg010 | Gregory of Nazianzus | De Filio (Orat. 30) | grc | 148 | No | No | 0 | 0 |
| tlg0057.tlg051 | Galen | De tremore, palpitatione, convulsione et rigore | grc | 146 | No | No | 0 | 0 |
| tlg4019.tlg001 | Olympiodorus | Prolegomena | grc | 145 | No | No | 0 | 0 |
| tlg0530.tlg005 | Pseudo-Galen | De fasciis | grc | 145 | No | No | 0 | 0 |
| tlg0081.tlg013 | Dionysius of Halicarnassus | De compositione verborum (epitome) | grc | 143 | No | No | 0 | 0 |
| tlg2200.tlg00544 | Libanius | Declamatio 44 | grc | 143 | No | No | 0 | 0 |
| tlg1325.tlg001 | Diogenes Sinopensis Epistulae | Epistulae | grc | 143 | No | No | 0 | 0 |
| tlg1402.tlg001 | Hephaestion | Enchridion de Metris | grc | 142 | No | No | 0 | 0 |
| tlg1595.tlg370 | Philodemus | Volumina Rhetorica | grc | 141 | No | No | 0 | 0 |
| tlg2200.tlg00506 | Libanius | Declamatio 6 | grc | 141 | No | No | 0 | 0 |
| tlg2022.tlg009 | Gregory of Nazianzus | De Filio (Orat. 29) | grc | 140 | No | No | 0 | 0 |
| tlg2200.tlg00513 | Libanius | Declamatio 13 | grc | 140 | No | No | 0 | 0 |
| tlg1487.tlg001 | Maximus, Astrologus | Carminum de actionum auspiciis reliquiae | grc | 139 | No | No | 0 | 0 |
| tlg0018.tlg028 | Philo Judaeus | De Vita Contemplativa | grc | 139 | Yes | Yes | 1 | 1 |
| tlg2035.tlg117 | Athanasius of Alexandria | Oratio quarta contra Arianos [Sp.] | grc | 138 | No | No | 0 | 0 |
| tlg0086.tlg006 | Aristotle | Categoriae | grc | 138 | No | No | 0 | 0 |
| tlg0555.tlg006 | Clement of Alexandria | Quis dives salvetur | grc | 138 | No | No | 0 | 0 |
| tlg2200.tlg00530 | Libanius | Declamatio 30 | grc | 138 | No | No | 0 | 0 |
| tlg0627.tlg026 | Hippocrates | De locis in homine | grc | 135 | No | No | 0 | 0 |
| tlg0057.tlg027 | Galen | Quod animi mores corporis temperamenta sequantur | grc | 135 | No | No | 0 | 0 |
| tlg4102.tlg023 | Catenae (Novum Testamentum) | Catena In Epistulam I Ad Thessalonicenses (Typus Parisinus) | grc | 133 | No | No | 0 | 0 |
| tlg2042.tlg044 | Origen | Fragmenta in Psalmos 1-150 [Dub.] | grc | 132 | No | No | 0 | 0 |
| tlg4102.tlg024 | Catenae (Novum Testamentum) | Catena In Epistulam II Ad Thessalonicenses (Typus Parisinus) | grc | 131 | No | No | 0 | 0 |
| tlg0087.tlg022 | Aelius Herodianus | Περὶ τῶν εἰς μι | grc | 131 | No | No | 0 | 0 |
| tlg2042.tlg073 | Origen | Homiliae in Job (fragmenta in catenis, typus II) | grc | 131 | No | No | 0 | 0 |
| tlg0061.tlg001 | Pseudo-Lucian | Asinus | grc | 130 | No | No | 0 | 0 |
| tlg5023.tlg011 | Scholia in Euripidem | Scholia in Euripidis Rhesum | grc | 130 | No | No | 0 | 0 |
| tlg0592.tlg005 | Hermogenes | Περὶ μεθόδου δεινότητος [Sp.] | grc | 130 | No | No | 0 | 0 |
| tlg2200.tlg00516 | Libanius | Declamatio 16 | grc | 127 | No | No | 0 | 0 |
| tlg0057.tlg094 | Galen | Adversus ea quae Juliano in Hippocratis Aphorismos enuntiata sunt | grc | 127 | No | No | 0 | 0 |
| tlg1205.tlg002 | Athenagoras | De Resurrectione | grc | 125 | No | No | 0 | 0 |
| tlg0057.tlg022 | Galen | De foetuum formatione | grc | 125 | No | No | 0 | 0 |
| tlg2200.tlg00543 | Libanius | Declamatio 43 | grc | 125 | No | No | 0 | 0 |
| tlg0084.tlg001 | Dionysius Periegetes | Orbis Descriptio | grc | 125 | No | No | 0 | 0 |
| tlg4102.tlg006 | Catenae (Novum Testamentum) | Supplementum et varietas lectionis ad catenam in evangelium sancti Lucae (e cod. Oxon. Bodl. Laud. 33) | grc | 124 | No | No | 0 | 0 |
| tlg0086.tlg023 | Aristotle | Mechanica | grc | 124 | No | No | 0 | 0 |
| tlg0552.tlg010 | Archimedes | Ad Eratosthenem methodus | grc | 124 | No | No | 0 | 0 |
| tlg0086.tlg015 | Aristotle | De animalium incessu | grc | 123 | No | No | 0 | 0 |
| tlg2018.tlg003 | Eusebius of Caesarea | De Martyribus Palaestinae (Recensio Brevior) | grc | 122 | No | No | 0 | 0 |
| tlg1216.tlg001 | Barnabae epistula | Barnabae epistula | grc | 122 | No | No | 0 | 0 |
| tlg2042.tlg074 | Origen | Excerpta in Psalmos [Dub.] | grc | 121 | No | No | 0 | 0 |
| tlg0057.tlg013 | Galen | De venarum arteriarumque dissectione | grc | 121 | No | No | 0 | 0 |
| tlg2200.tlg00526 | Libanius | Declamatio 26 | grc | 121 | No | No | 0 | 0 |
| tlg0627.tlg025 | Hippocrates | De affectionibus | grc | 121 | No | No | 0 | 0 |
| tlg0564.tlg001 | Rufus of Ephesus | De renum et vesicae affectionibus | grc | 121 | No | No | 0 | 0 |
| tlg0637.tlg001 | Socraticorum Epistulae | Epistulae | grc | 121 | No | No | 0 | 0 |
| tlg2200.tlg00462 | Libanius | Oratio 62 | grc | 120 | No | No | 0 | 0 |
| tlg2034.tlg006 | Porphyrius | Isagoge Sive Quinque Voces | grc | 120 | No | No | 0 | 0 |
| tlg0627.tlg002 | Hippocrates | De aere, aquis, locis | grc | 120 | No | No | 0 | 0 |
| tlg0057.tlg028 | Galen | De propriorum animi cuiuslibet affectuum dignotione et curatione | grc | 120 | No | No | 0 | 0 |
| tlg0732.tlg003 | Alexander of Aphrodisias | De febribus [Sp.] | grc | 119 | No | No | 0 | 0 |
| tlg0057.tlg093 | Galen | Adversus Lycum | grc | 119 | No | No | 0 | 0 |
| tlg0055.tlg001 | Themistocles | Epistulae | grc | 118 | No | No | 0 | 0 |
| tlg0552.tlg008 | Archimedes | De corporibus fluitantibus | grc | 118 | No | No | 0 | 0 |
| tlg5028.tlg001 | Scholia in Isocratem | Scholia in Isocratem (scholia vetera) | grc | 117 | No | No | 0 | 0 |
| tlg0061.tlg002 | Pseudo-Lucian | Amores | grc | 116 | No | No | 0 | 0 |
| tlg0555.tlg007 | Clement of Alexandria | Excerpta ex Theodoto | grc | 116 | No | No | 0 | 0 |
| tlg5022.tlg004 | Scholia in Euclidem | Scholia in opticorum recensionem Theonis (scholia vetera) | grc | 115 | No | No | 0 | 0 |
| tlg2200.tlg00536 | Libanius | Declamatio 36 | grc | 114 | No | No | 0 | 0 |
| tlg0057.tlg019 | Galen | De Victu Attenuante | grc | 114 | No | No | 0 | 0 |
| tlg1548.tlg001 | Oenomaus of Gadara | Fragmenta | grc | 113 | No | No | 0 | 0 |
| tlg0057.tlg012 | Galen | De ossibus ad tirones | grc | 112 | No | No | 0 | 0 |
| tlg2200.tlg00454 | Libanius | Oratio 54 | grc | 112 | No | No | 0 | 0 |
| tlg4102.tlg035 | Catenae (Novum Testamentum) | Catena In Epistulam II Ad Timotheum (E Cod. Paris. Coislin. 204) | grc | 111 | No | No | 0 | 0 |
| tlg0527.tlg046 | Septuaginta | Zacharias | grc | 111 | No | No | 0 | 0 |
| tlg0022.tlg002 | Nicander of Colophon | Alexipharmaca | grc | 111 | No | No | 0 | 0 |
| tlg0627.tlg024b | Hippocrates | De natura pueri | grc | 110 | No | No | 0 | 0 |
| tlg0093.tlg003 | Theophrastus | De sensu et sensibilibus | grc | 110 | No | No | 0 | 0 |
| tlg0057.tlg029 | Galen | De animi cuiuslibet peccatorum dignotione et curatione | grc | 109 | No | No | 0 | 0 |
| tlg0550.tlg001 | Apollonius of Perga | Conica | grc | 109 | No | No | 0 | 0 |
| tlg1799.tlg011 | Euclid | Catoptrica (recensio Theonis?) | grc | 109 | No | No | 0 | 0 |
| tlg0086.tlg041 | Aristotle | De sensu et sensibilibus | grc | 108 | No | No | 0 | 0 |
| tlg1692.tlg005 | Speusippus | Fragmenta | grc | 108 | No | No | 0 | 0 |
| tlg0057.tlg041 | Galen | De morborum differentiis | grc | 108 | No | No | 0 | 0 |
| tlg0087.tlg012 | Aelius Herodianus | Περὶ ὀνομάτων | grc | 107 | No | No | 0 | 0 |
| tlg0527.tlg025 | Septuaginta | Machabaeorum iii | grc | 107 | No | No | 0 | 0 |
| tlg0057.tlg043 | Galen | De symptomatum differentiis | grc | 106 | No | No | 0 | 0 |
| tlg0057.tlg086 | Galen | In Hippocratis vel Polybi Opus de Salubri Victus Ratione Privatorum Commentarius | grc | 106 | No | No | 0 | 0 |
| tlg4024.tlg002 | Agathias Scholasticus | Epigrammata | grc | 106 | No | No | 0 | 0 |
| tlg0527.tlg035 | Septuaginta | Psalmi Salomonis | grc | 106 | No | No | 0 | 0 |
| tlg2042.tlg086 | Origen | Homiliae in Job (fragmenta in catenis, typus I+II) (e codd. Vat.) | grc | 105 | No | No | 0 | 0 |
| tlg0077.tlg001 | Stadiasmus Magni Maris | Stadiasmus Magni Maris | grc | 105 | No | No | 0 | 0 |
| tlg0552.tlg005 | Archimedes | De planorum aequilibriis | grc | 104 | No | No | 0 | 0 |
| tlg0057.tlg030 | Galen | De atra bile | grc | 104 | No | No | 0 | 0 |
| tlg1553.tlg001 | Palaiphatos | De Incredibilibus | grc | 104 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00531 | Libanius | Declamatio 31 | grc | 104 | No | No | 0 | 0 |
| tlg0057.tlg049 | Galen | Adversus eos qui de typis scripserunt vel de circuitibus | grc | 104 | No | No | 0 | 0 |
| tlg2200.tlg00533 | Libanius | Declamatio 33 | grc | 104 | No | No | 0 | 0 |
| tlg0094.tlg001 | Pseudo-Plutarch | De Fluviis | grc | 104 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00542 | Libanius | Declamatio 42 | grc | 103 | No | No | 0 | 0 |
| tlg2200.tlg00515 | Libanius | Declamatio 15 | grc | 103 | No | No | 0 | 0 |
| tlg0527.tlg021 | Septuaginta | Tobias (Cod. Vaticanus + Cod. Alexandrinus) | grc | 103 | No | No | 0 | 0 |
| tlg2200.tlg00532 | Libanius | Declamatio 32 | grc | 103 | No | No | 0 | 0 |
| tlg0057.tlg004 | Galen | De sectis ad eos qui introducuntur | grc | 102 | No | No | 0 | 0 |
| tlg2200.tlg00430 | Libanius | Oratio 30 | grc | 102 | No | No | 0 | 0 |
| tlg2200.tlg00512 | Libanius | Declamatio 12 | grc | 101 | No | No | 0 | 0 |
| tlg9006.tlg016 | Gregory II, of Cyprus, Patriarch of Constantinople | Declamatio de Atheniensium defensio (ad Libanii declamationem antilogia) | grc | 101 | No | No | 0 | 0 |
| tlg0627.tlg004 | Hippocrates | De diaeta in morbis acutis | grc | 101 | No | No | 0 | 0 |
| tlg0733.tlg001 | Cassius Iatrosophista | Quaestiones medicae et problemata physica | grc | 101 | No | No | 0 | 0 |
| tlg0068.tlg001 | Pseudo-Scymnus | Ad Nicomedem regem, vv. 1-980 | grc | 100 | No | No | 0 | 0 |
| tlg0057.tlg042 | Galen | De causis morborum | grc | 100 | No | No | 0 | 0 |
| tlg1486.tlg001 | Matron of Pitana | Convivium Atticum | grc | 100 | No | No | 0 | 0 |
| tlg0559.tlg016 | Hero of Alexandria | Liber geeponicus [Sp.] | grc | 99 | No | No | 0 | 0 |
| tlg0057.tlg068 | Galen | De venae sectione adversus Erasistratum | grc | 99 | No | No | 0 | 0 |
| tlg2042.tlg076 | Origen | Scholia in Canticum canticorum | grc | 99 | No | No | 0 | 0 |
| tlg0057.tlg058 | Galen | De pulsibus ad tirones | grc | 99 | No | No | 0 | 0 |
| tlg1617.tlg001 | Marcus Antonius Polemon | Declamationes | grc | 98 | No | No | 0 | 0 |
| tlg0086.tlg032 | Aristotle | Physiognomonica | grc | 97 | No | No | 0 | 0 |
| tlg2200.tlg00546 | Libanius | Declamatio 46 | grc | 97 | No | No | 0 | 0 |
| tlg0594.tlg002 | Alexander Numenius | De Figuris | grc | 97 | No | No | 0 | 0 |
| tlg0075.tlg001 | Pseudo-Arrianus | Anonymi (Arriani, ut fertur) periplus ponti Euxini | grc | 97 | No | No | 0 | 0 |
| tlg0057.tlg053 | Galen | De marcore | grc | 95 | No | No | 0 | 0 |
| tlg5022.tlg006 | Scholia in Euclidem | Scholia in Euclidis phaenomena | grc | 95 | No | No | 0 | 0 |
| tlg2178.tlg001 | Cassius Longinus | Ars rhetorica | grc | 95 | No | No | 0 | 0 |
| tlg0627.tlg005 | Hippocrates | De diaeta acutorum (spurium) | grc | 94 | No | No | 0 | 0 |
| tlg2200.tlg00525 | Libanius | Declamatio 25 | grc | 93 | No | No | 0 | 0 |
| tlg1542.tlg001 | Numenius of Apamea | Fragmenta | grc | 93 | No | No | 0 | 0 |
| tlg0559.tlg015 | Hero of Alexandria | Geodaesia [Sp.] | grc | 92 | No | No | 0 | 0 |
| tlg2200.tlg00548 | Libanius | Declamatio 48 | grc | 92 | No | No | 0 | 0 |
| tlg0527.tlg028 | Septuaginta | Odae | grc | 92 | No | No | 0 | 0 |
| stoa0033a.tlg028 | Pseudo-Aristotle | De mundo | grc | 91 | No | No | 0 | 0 |
| tlg0071.tlg001 | Pseudo-Arrianus | Anonymi (Arriani, ut fertur) periplus maris Erythraei | grc | 90 | No | No | 0 | 0 |
| tlg2200.tlg00538 | Libanius | Declamatio 38 | grc | 90 | No | No | 0 | 0 |
| tlg0627.tlg001 | Hippocrates | De prisca medicina | grc | 90 | No | No | 0 | 0 |
| tlg0093.tlg005 | Theophrastus | On Fire | grc | 90 | No | No | 0 | 0 |
| tlg1247.tlg001 | Cebes | Cebetis tabula | grc | 90 | No | No | 0 | 0 |
| tlg1181.tlg001 | Aristarchus of Samos | De magnitudinibus et distantiis solis et lunae | grc | 89 | No | No | 0 | 0 |
| tlg0087.tlg010 | Aelius Herodianus | Περὶ συντάξεως τῶν στοιχείων | grc | 88 | No | No | 0 | 0 |
| tlg0057.tlg046 | Galen | De morborum temporibus | grc | 88 | No | No | 0 | 0 |
| tlg2135.tlg001 | Alypius | Isagoge musica | grc | 88 | No | No | 0 | 0 |
| tlg0358.tlg002 | Nicomachus of Gerasa | Harmonicum enchiridion | grc | 88 | No | No | 0 | 0 |
| tlg0627.tlg003 | Hippocrates | Prognosticon | grc | 87 | No | No | 0 | 0 |
| tlg2021.tlg003 | Epiphanius | Anacephalaeosis [Sp.] | grc | 87 | No | No | 0 | 0 |
| tlg2200.tlg00547 | Libanius | Declamatio 47 | grc | 86 | No | No | 0 | 0 |
| tlg0592.tlg001 | Hermogenes | Progymnasmata [Dub.] | grc | 86 | No | No | 0 | 0 |
| tlg0057.tlg020 | Galen | De utilitate respirationis | grc | 86 | No | No | 0 | 0 |
| tlg0559.tlg011 | Hero of Alexandria | De mensuris | grc | 85 | No | No | 0 | 0 |
| tlg2022.tlg007 | Gregory of Nazianzus | Adversus Eunomianos (Orat. 27) | grc | 85 | No | No | 0 | 0 |
| tlg2034.tlg002 | Porphyrius | Vita Pythagorae | grc | 85 | No | No | 0 | 0 |
| tlg2042.tlg045 | Origen | Epistula ad Africanum | grc | 85 | No | No | 0 | 0 |
| tlg2200.tlg00509 | Libanius | Declamatio 9 | grc | 85 | No | No | 0 | 0 |
| tlg2200.tlg00452 | Libanius | Oratio 52 | grc | 85 | No | No | 0 | 0 |
| tlg0627.tlg011 | Hippocrates | Vectiarius | grc | 84 | No | No | 0 | 0 |
| tlg0086.tlg037 | Aristotle | De respiratione | grc | 84 | No | No | 0 | 0 |
| tlg2200.tlg00442 | Libanius | Oratio 42 | grc | 84 | No | No | 0 | 0 |
| tlg0086.tlg017 | Aristotle | De interpretatione | grc | 83 | No | No | 0 | 0 |
| tlg2137.tlg001 | Gaudentius | Harmonica introductio | grc | 83 | No | No | 0 | 0 |
| tlg9006.tlg001 | Gregory II, of Cyprus, Patriarch of Constantinople | Paroemiae | grc | 83 | No | No | 0 | 0 |
| tlg0541.tlg042 | Menander | Sententiae (corresponds to version Men Ar I) (Greek) | grc | 82 | No | No | 0 | 0 |
| tlg0086.tlg007 | Aristotle | De coloribus | grc | 82 | No | No | 0 | 0 |
| tlg0057.tlg001 | Galen | Adhortatio ad artes addiscendas | grc | 82 | No | No | 0 | 0 |
| tlg1701.tlg002 | Testamentum Abrahae | Testamentum Abrahae (recensio B) | grc | 82 | No | No | 0 | 0 |
| tlg2200.tlg008 | Libanius | Characteres Epistolici [Sp.] | grc | 82 | No | No | 0 | 0 |
| tlg1147.tlg003 | Antiphon of Athens | Fragmenta | grc | 82 | No | No | 0 | 0 |
| tlg0057.tlg023 | Galen | An in arteriis sanguis contineatur | grc | 81 | No | No | 0 | 0 |
| tlg2200.tlg00550 | Libanius | Declamatio 50 | grc | 81 | No | No | 0 | 0 |
| tlg2200.tlg00457 | Libanius | Oratio 57 | grc | 81 | No | No | 0 | 0 |
| tlg0093.ogl001 | Theophrastus | De odoribus | grc | 80 | No | No | 0 | 0 |
| tlg0527.tlg036 | Septuaginta | Osee | grc | 80 | No | No | 0 | 0 |
| tlg4072.tlg003 | Eutocius | Commentarius in libros de planorum aequilibriis | grc | 79 | No | No | 0 | 0 |
| tlg2200.tlg00503 | Libanius | Declamatio 3 | grc | 79 | No | No | 0 | 0 |
| tlg0555.tlg005 | Clement of Alexandria | Eclogae propheticae | grc | 79 | No | No | 0 | 0 |
| tlg0361.tlg001 | Cleonides | Introductio Harmonica | grc | 79 | No | No | 0 | 0 |
| tlg0061.tlg003 | Pseudo-Lucian | Demosthenis encomium | grc | 79 | No | No | 0 | 0 |
| tlg2200.tlg00541 | Libanius | Declamatio 41 | grc | 79 | No | No | 0 | 0 |
| tlg1264.tlg004 | Chrysippus | Fragmenta ad singulos libros relata | grc | 79 | No | No | 0 | 0 |
| tlg0627.tlg007 | Hippocrates | De capitis vulneribus | grc | 79 | No | No | 0 | 0 |
| tlg2200.tlg00510 | Libanius | Declamatio 10 | grc | 79 | No | No | 0 | 0 |
| tlg2200.tlg00522 | Libanius | Declamatio 22 | grc | 78 | No | No | 0 | 0 |
| tlg0731.tlg003 | Adamantius Judaeus | Physiognomonica (epitome Matritensis) | grc | 78 | No | No | 0 | 0 |
| tlg0086.tlg021 | Aristotle | De animalium motione | grc | 77 | No | No | 0 | 0 |
| tlg0627.tlg027 | Hippocrates | De morbo sacro | grc | 77 | No | No | 0 | 0 |
| tlg0018.tlg012 | Philo Judaeus | De Sobrietate | grc | 77 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00402 | Libanius | Oratio 2 | grc | 77 | No | No | 0 | 0 |
| tlg1309.tlg001 | Dialexeis | Fragmenta | grc | 76 | No | No | 0 | 0 |
| tlg0018.tlg007 | Philo Judaeus | De Gigantibus | grc | 76 | Yes | Yes | 1 | 1 |
| tlg1750.tlg001 | Vitae Prophetarum | De prophetarum vita et obitu (Dorothei recensio) | grc | 76 | No | No | 0 | 0 |
| tlg2200.tlg00514 | Libanius | Declamatio 14 | grc | 76 | No | No | 0 | 0 |
| tlg2200.tlg00519 | Libanius | Declamatio 19 | grc | 76 | No | No | 0 | 0 |
| tlg4102.tlg042 | Catenae (Novum Testamentum) | Catena in epistulam Petri ii (catena Andreae) (e cod. Oxon. coll. nov. 58) | grc | 76 | No | No | 0 | 0 |
| tlg0057.tlg031 | Galen | De usu pulsuum | grc | 76 | No | No | 0 | 0 |
| tlg0041.tlg001 | Chionis Epistulae | Epistulae | grc | 75 | No | No | 0 | 0 |
| tlg2200.tlg00539 | Libanius | Declamatio 39 | grc | 75 | No | No | 0 | 0 |
| tlg0086.tlg047 | Aristotle | De Xenophane, de Zenone, de Gorgia | grc | 74 | No | No | 0 | 0 |
| tlg2200.tlg00431 | Libanius | Oratio 31 | grc | 74 | No | No | 0 | 0 |
| tlg1188.tlg002 | Aristocles of Messene | Fragmenta | grc | 74 | No | No | 0 | 0 |
| tlg0093.tlg010x02 | Theophrastus | De Ventis | grc | 74 | No | No | 0 | 0 |
| tlg2200.tlg00433 | Libanius | Oratio 33 | grc | 74 | No | No | 0 | 0 |
| tlg0093.tlg010x01 | Theophrastus | De Odoribus | grc | 74 | No | No | 0 | 0 |
| tlg0559.tlg012 | Hero of Alexandria | Belopoeica | grc | 73 | No | No | 0 | 0 |
| tlg1193.tlg001 | Ariston of Chios | Testimonia et Fragmenta | grc | 73 | No | No | 0 | 0 |
| tlg1271.tlg002 | Clemens Romanus (Clement of Rome) | Epistula II ad Corinthios | grc | 73 | No | No | 0 | 0 |
| tlg0634.tlg001 | Xenocrates of Chalcedon | Fragmenta | grc | 73 | No | No | 0 | 0 |
| tlg2200.tlg00535 | Libanius | Declamatio 35 | grc | 72 | No | No | 0 | 0 |
| tlg0319.tlg004 | Critias | Fragmenta | grc | 72 | No | No | 0 | 0 |
| tlg2200.tlg00446 | Libanius | Oratio 46 | grc | 72 | No | No | 0 | 0 |
| tlg2601.tlg001 | Tiberius Rhetor | De figuris Demosthenicis | grc | 72 | No | No | 0 | 0 |
| tlg5023.tlg010 | Scholia in Euripidem | Vitae Euripidis | grc | 72 | No | No | 0 | 0 |
| tlg4102.tlg046 | Catenae (Novum Testamentum) | Catena in epistulam Juda (catena Andreae) (e cod. Oxon. coll. nov. 58) | grc | 72 | No | No | 0 | 0 |
| tlg0537.tlg010 | Epicurus | Epistula ad Herodotum | grc | 71 | No | No | 0 | 0 |
| tlg0087.tlg004 | Aelius Herodianus | Περὶ διχρόνων | grc | 71 | No | No | 0 | 0 |
| tlg0057.tlg103 | Galen | De consuetudinibus | grc | 70 | No | No | 0 | 0 |
| tlg2200.tlg00448 | Libanius | Oratio 48 | grc | 70 | No | No | 0 | 0 |
| tlg2136.tlg001 | Bacchius Geron | Isagoge artis musicae | grc | 70 | No | No | 0 | 0 |
| tlg0626.tlg002 | Heraclitus of Ephesus | Fragmenta | grc | 69 | No | No | 0 | 0 |
| tlg2049.tlg001 | Sallustius | De Deis et Mundo | grc | 69 | No | No | 0 | 0 |
| tlg2200.tlg00502 | Libanius | Declamatio 2 | grc | 69 | No | No | 0 | 0 |
| tlg2200.tlg00537 | Libanius | Declamatio 37 | grc | 69 | No | No | 0 | 0 |
| tlg2200.tlg00521 | Libanius | Declamatio 21 | grc | 69 | No | No | 0 | 0 |
| tlg1803.tlg001 | Bruti Epistulae | Epistulae | grc | 69 | No | No | 0 | 0 |
| tlg0026.tlg004 | Aeschines | Epistolae | grc | 68 | No | No | 0 | 0 |
| tlg0552.tlg007 | Archimedes | Quadratura parabolae | grc | 68 | No | No | 0 | 0 |
| tlg2200.tlg00427 | Libanius | Oratio 27 | grc | 67 | No | No | 0 | 0 |
| tlg0086.tlg043 | Aristotle | De spiritu | grc | 67 | No | No | 0 | 0 |
| tlg0527.tlg051 | Septuaginta | Threni seu Lamentationes | grc | 67 | No | No | 0 | 0 |
| tlg0527.tlg037 | Septuaginta | Amos | grc | 66 | No | No | 0 | 0 |
| tlg2042.tlg013 | Origen | De Engastrimytho (Homilia In I Reg. [I Sam.] 28.3-25) | grc | 66 | No | No | 0 | 0 |
| tlg5022.tlg003 | Scholia in Euclidem | Scholia in Euclidis optica (scholia vetera) | grc | 66 | No | No | 0 | 0 |
| tlg1146.tlg001 | Antipater Tarsensis | Testimonia et Fragmenta | grc | 66 | No | No | 0 | 0 |
| tlg4102.tlg036 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Titum (E Cod. Paris. Coislin. 204) | grc | 66 | No | No | 0 | 0 |
| tlg2200.tlg00520 | Libanius | Declamatio 20 | grc | 65 | No | No | 0 | 0 |
| tlg0092.tlg001 | Anonymi Geographiae Expositio Compendiaria | Geographiae expositio compendiaria | grc | 65 | No | No | 0 | 0 |
| tlg2200.tlg00524 | Libanius | Declamatio 24 | grc | 65 | No | No | 0 | 0 |
| tlg1750.tlg004 | Vitae Prophetarum | Index apostolorum discipulorumque Domini | grc | 65 | No | No | 0 | 0 |
| tlg1805.tlg001 | Vitae Homeri | Vitae Herodotea | grc | 65 | No | No | 0 | 0 |
| tlg2200.tlg00458 | Libanius | Oratio 58 | grc | 65 | No | No | 0 | 0 |
| tlg0552.tlg006 | Archimedes | Arenarius | grc | 65 | No | No | 0 | 0 |
| tlg2200.tlg00447 | Libanius | Oratio 47 | grc | 64 | No | No | 0 | 0 |
| tlg1210.tlg001 | Autolycus | De Sphaera Quae Movetur | grc | 64 | No | No | 0 | 0 |
| tlg0559.tlg004 | Hero of Alexandria | Mechanicorum fragmenta | grc | 64 | No | No | 0 | 0 |
| tlg2034.tlg005 | Porphyrius | Ad Marcellam | grc | 63 | No | No | 0 | 0 |
| tlg0057.tlg054 | Galen | De tumoribus praeter naturam | grc | 63 | No | No | 0 | 0 |
| tlg2200.tlg00545 | Libanius | Declamatio 45 | grc | 63 | No | No | 0 | 0 |
| tlg0057.tlg015 | Galen | De instrumento odoratus | grc | 63 | No | No | 0 | 0 |
| tlg0627.tlg019 | Hippocrates | De natura hominis | grc | 63 | No | No | 0 | 0 |
| tlg2200.tlg00518 | Libanius | Declamatio 18 | grc | 63 | No | No | 0 | 0 |
| tlg2200.tlg00529 | Libanius | Declamatio 29 | grc | 62 | No | No | 0 | 0 |
| tlg0559.tlg014 | Hero of Alexandria | Fragmenta Heroniana | grc | 62 | No | No | 0 | 0 |
| tlg2200.tlg00455 | Libanius | Oratio 55 | grc | 62 | No | No | 0 | 0 |
| tlg0057.tlg014 | Galen | De nervorum dissectione | grc | 61 | No | No | 0 | 0 |
| tlg1220.tlg001 | Batrachomyomachia | Batrachomyomachia | grc | 61 | No | No | 0 | 0 |
| tlg0627.tlg038 | Hippocrates | De superfoetatione | grc | 61 | No | No | 0 | 0 |
| tlg2042.tlg077 | Origen | Scholia in Matthaeum | grc | 61 | No | No | 0 | 0 |
| tlg2200.tlg00511 | Libanius | Declamatio 11 | grc | 61 | No | No | 0 | 0 |
| tlg1801.tlg001 | Parodica Anonyma | Incertorum fragmenta | grc | 61 | No | No | 0 | 0 |
| tlg0610.tlg001 | Alcidamas | Odysseus | grc | 60 | No | No | 0 | 0 |
| tlg0087.tlg035 | Aelius Herodianus | De Figuris | grc | 60 | No | No | 0 | 0 |
| tlg0565.tlg003 | Soranus | De Fasciis | grc | 60 | No | No | 0 | 0 |
| tlg1750.tlg002 | Vitae Prophetarum | De prophetarum vita et obitu (recensio anonyma) | grc | 59 | No | No | 0 | 0 |
| tlg0609.tlg001 | Tryphon I Grammaticus | De tropis | grc | 59 | No | No | 0 | 0 |
| tlg0093.ogl002 | Theophrastus | De signis tempestatum | grc | 59 | No | No | 0 | 0 |
| tlg0007.tlg146 | Plutarch | Παροιμίαι αἷς Ἀλεξανδρεῖς ἐχρῶντο | grc | 59 | No | No | 0 | 0 |
| tlg2200.tlg00463 | Libanius | Oratio 63 | grc | 59 | No | No | 0 | 0 |
| tlg1484.tlg001 | Martyrium Polycarpi | Martyrium Polycarpi | grc | 59 | No | No | 0 | 0 |
| tlg2200.tlg00445 | Libanius | Oratio 45 | grc | 59 | No | No | 0 | 0 |
| tlg0627.tlg028 | Hippocrates | De ulceribus | grc | 58 | No | No | 0 | 0 |
| tlg2200.tlg00508 | Libanius | Declamatio 8 | grc | 58 | No | No | 0 | 0 |
| tlg2200.tlg00451 | Libanius | Oratio 51 | grc | 58 | No | No | 0 | 0 |
| tlg0086.tlg004 | Aristotle | De audibilibus | grc | 58 | No | No | 0 | 0 |
| tlg0623.tlg001 | Cratetis Epistulae | Epistulae | grc | 57 | No | No | 0 | 0 |
| tlg2016.tlg001 | Martyrium Perpetuae et Felcitatis | The Passion of Perpetua and Felicitas | grc | 57 | No | No | 0 | 0 |
| tlg2200.tlg00429 | Libanius | Oratio 29 | grc | 57 | No | No | 0 | 0 |
| tlg1799.tlg008 | Euclid | Data (demonstrationes alterae) | grc | 56 | No | No | 0 | 0 |
| tlg0061.tlg007 | Pseudo-Lucian | Philopatris | grc | 56 | No | No | 0 | 0 |
| tlg0645.tlg002 | Justin Martyr | Apologia secunda | grc | 56 | No | No | 0 | 0 |
| tlg5022.tlg005 | Scholia in Euclidem | Scholia in Euclidis catoptrica (scholia vetera) | grc | 56 | No | No | 0 | 0 |
| tlg0627.tlg048 | Hippocrates | De natura ossium | grc | 55 | No | No | 0 | 0 |
| tlg2200.tlg00453 | Libanius | Oratio 53 | grc | 55 | No | No | 0 | 0 |
| tlg2042.tlg057 | Origen | Selecta in Job | grc | 55 | No | No | 0 | 0 |
| tlg2042.tlg050 | Origen | Selecta in Exodum | grc | 55 | No | No | 0 | 0 |
| tlg2200.tlg00449 | Libanius | Oratio 49 | grc | 55 | No | No | 0 | 0 |
| tlg0627.tlg043 | Hippocrates | De carnibus | grc | 55 | No | No | 0 | 0 |
| tlg0093.tlg004 | Theophrastus | De lapidibus | grc | 55 | No | No | 0 | 0 |
| tlg2200.tlg00405 | Libanius | Oratio 5 | grc | 55 | No | No | 0 | 0 |
| tlg0066.tlg001 | Heraclides, Criticus | Descriptio Graeciae | grc | 55 | No | No | 0 | 0 |
| tlg0057.tlg074 | Galen | Pro puero epileptico consilium | grc | 54 | No | No | 0 | 0 |
| tlg2200.tlg00528 | Libanius | Declamatio 28 | grc | 54 | No | No | 0 | 0 |
| tlg2640.tlg001 | Eusebius Myndius | Fragmenta | grc | 54 | No | No | 0 | 0 |
| tlg0057.tlg055 | Galen | De inaequali intemperie | grc | 54 | No | No | 0 | 0 |
| tlg0061.tlg008 | Pseudo-Lucian | Charidemus | grc | 54 | No | No | 0 | 0 |
| tlg0093.tlg010x03 | Theophrastus | De Signis Tempestatum | grc | 54 | No | No | 0 | 0 |
| tlg4003.tlg002 | Marcianus, of Heraclea | Menippi periplus maris interni (epitome Marciani) | grc | 53 | No | No | 0 | 0 |
| tlg2039.tlg005 | Diophantus Alexandrinus | Fragmentum [Sp.] (e cod. Paris. gr. 2448) | grc | 53 | No | No | 0 | 0 |
| tlg1416.tlg007 | Philo of Byblos | De diversis verborum significationibus (= Περὶ διαφόρους σημασίας κατ’ ἀλφάβητον) (epitome operis Herennii Philonis) | grc | 53 | No | No | 0 | 0 |
| tlg0057.tlg073 | Galen | Quos quibus catharticis medicamentis et quando purgare oporteat | grc | 53 | No | No | 0 | 0 |
| tlg2655.tlg002 | Damigeron | De lapidibus | grc | 53 | No | No | 0 | 0 |
| tlg2200.tlg00426 | Libanius | Oratio 26 | grc | 53 | No | No | 0 | 0 |
| tlg0057.tlg047 | Galen | De totius morbi temporibus | grc | 52 | No | No | 0 | 0 |
| tlg1271.tlg010 | Clemens Romanus (Clement of Rome) | Epistulae de virginitate [Sp.] | grc | 52 | No | No | 0 | 0 |
| tlg0636.tlg001 | Socrates Epistulae | Epistulae | grc | 52 | No | No | 0 | 0 |
| tlg0527.tlg050 | Septuaginta | Baruch | grc | 52 | No | No | 0 | 0 |
| stoa0146d.stoa001 | Hegemonius | Acta Archelai | grc | 51 | No | No | 0 | 0 |
| tlg2200.tlg00456 | Libanius | Oratio 56 | grc | 51 | No | No | 0 | 0 |
| tlg2200.tlg00434 | Libanius | Oratio 34 | grc | 51 | No | No | 0 | 0 |
| tlg0057.tlg052 | Galen | De comate secundum Hippocratem | grc | 51 | No | No | 0 | 0 |
| tlg0646.tlg004 | Pseudo-Justinus Martyr | Epistula ad Diognetum | grc | 51 | No | No | 0 | 0 |
| tlg0527.tlg031 | Septuaginta | Canticum | grc | 51 | No | No | 0 | 0 |
| tlg4072.tlg002 | Eutocius | Commentarius in dimensionem circuli | grc | 50 | No | No | 0 | 0 |
| tlg0628.tlg002 | Musonius Rufus | Minor Fragments | grc | 50 | No | No | 0 | 0 |
| tlg2200.tlg00527 | Libanius | Declamatio 27 | grc | 50 | No | No | 0 | 0 |
| tlg2200.tlg00450 | Libanius | Oratio 50 | grc | 50 | No | No | 0 | 0 |
| tlg0358.tlg004 | Nicomachus of Gerasa | Excerpta | grc | 50 | No | No | 0 | 0 |
| tlg0527.tlg038 | Septuaginta | Michaeas | grc | 49 | No | No | 0 | 0 |
| tlg2042.tlg014 | Origen | Fragmenta in Librum Primum Regnorum (In Catenis de Samuelis et Regnorum) | grc | 49 | No | No | 0 | 0 |
| tlg1799.tlg015 | Euclid | Sectio canonis [Sp.] | grc | 49 | No | No | 0 | 0 |
| tlg2200.tlg00435 | Libanius | Oratio 35 | grc | 49 | No | No | 0 | 0 |
| tlg0537.tlg011 | Epicurus | Epistula ad Pythoclem | grc | 49 | No | No | 0 | 0 |
| tlg0627.tlg021 | Hippocrates | De flatibus | grc | 48 | No | No | 0 | 0 |
| tlg0086.tlg019 | Aristotle | De lineis insecabilibus | grc | 48 | No | No | 0 | 0 |
| tlg0579.tlg010 | Orphica | Fragmenta | grc | 48 | No | No | 0 | 0 |
| tlg1562.tlg002 | Parmenides | Fragmenta | grc | 48 | No | No | 0 | 0 |
| tlg2200.tlg00507 | Libanius | Declamatio 7 | grc | 48 | No | No | 0 | 0 |
| tlg0057.tlg016 | Galen | De uteri dissectione | grc | 47 | No | No | 0 | 0 |
| tlg1487.tlg002 | Maximus, Astrologus | Carminum de actionum auspiciis reliquiae (epitome) | grc | 47 | No | No | 0 | 0 |
| tlg1252.tlg002 | Certamen Homeri et Hesiodi | Certamen Homeri et Hesiodi | grc | 47 | No | No | 0 | 0 |
| tlg0093.tlg006 | Theophrastus | Metaphysics | grc | 47 | No | No | 0 | 0 |
| tlg1622.tlg001 | Polycarp | Epistula ad Philippenses | grc | 47 | No | No | 0 | 0 |
| tlg2200.tlg00404 | Libanius | Oratio 4 | grc | 46 | No | No | 0 | 0 |
| tlg2200.tlg00440 | Libanius | Oratio 40 | grc | 46 | No | No | 0 | 0 |
| stoa0033a.tlg043 | Pseudo-Aristotle | De spiritu | grc | 46 | No | No | 0 | 0 |
| tlg0057.tlg072 | Galen | De purgantium medicamentorum facultate | grc | 46 | No | No | 0 | 0 |
| tlg0521.tlg008 | Epicharmus | Fragmenta | grc | 46 | No | No | 0 | 0 |
| tlg1311.tlg001 | Anonymous | Didache XII Apostolorum | grc | 45 | No | No | 0 | 0 |
| tlg0090.tlg001 | Agathemerus | Geographiae informatio | grc | 45 | Yes | Yes | 1 | 1 |
| tlg0081.tlg014 | Dionysius of Halicarnassus | De imitatione (fragmenta) | grc | 45 | No | No | 0 | 0 |
| tlg0552.tlg011 | Archimedes | Liber assumptorum | grc | 44 | No | No | 0 | 0 |
| tlg2200.tlg00432 | Libanius | Oratio 32 | grc | 44 | No | No | 0 | 0 |
| tlg0087.tlg002 | Aelius Herodianus | On Enclitics | grc | 44 | No | No | 0 | 0 |
| tlg2042.tlg053 | Origen | Selecta in Deuteronomium | grc | 43 | No | No | 0 | 0 |
| tlg2200.tlg00461 | Libanius | Oratio 61 | grc | 43 | No | No | 0 | 0 |
| tlg0627.tlg052 | Hippocrates | De crisibus | grc | 43 | No | No | 0 | 0 |
| tlg0048.tlg001 | Philip II, King of Macedonia | Epistulae | grc | 43 | No | No | 0 | 0 |
| tlg1763.tlg001 | Tryphon II Grammaticus | De tropis (olim sub auctore Gregorio Corintho) | grc | 42 | No | No | 0 | 0 |
| tlg1402.tlg003 | Hephaestion | On Poems | grc | 42 | No | No | 0 | 0 |
| tlg0086.tlg042 | Aristotle | De somno et vigilia | grc | 42 | No | No | 0 | 0 |
| tlg0533.tlg006 | Callimachus | Aetia | grc | 42 | No | No | 0 | 0 |
| tlg2200.tlg00428 | Libanius | Oratio 28 | grc | 41 | No | No | 0 | 0 |
| tlg0533.tlg009 | Callimachus | Hecala | grc | 41 | No | No | 0 | 0 |
| tlg0061.tlg006 | Pseudo-Lucian | Cynicus | grc | 40 | No | No | 0 | 0 |
| tlg0363.tlg011 | Claudius Ptolemaeus | Musica | grc | 40 | No | No | 0 | 0 |
| tlg2200.tlg00443 | Libanius | Oratio 43 | grc | 40 | No | No | 0 | 0 |
| tlg1271.tlg005 | Clemens Romanus (Clement of Rome) | Epistula Clementis ad Jacobum [Sp.] | grc | 40 | No | No | 0 | 0 |
| tlg0627.tlg008 | Hippocrates | De officina medici | grc | 40 | No | No | 0 | 0 |
| tlg0527.tlg010 | Septuaginta | Ruth | grc | 40 | No | No | 0 | 0 |
| tlg2959.tlg007 | Methodius | Fragmenta In Job (In Catenis) | grc | 40 | No | No | 0 | 0 |
| tlg2200.tlg00410 | Libanius | Oratio 10 | grc | 39 | No | No | 0 | 0 |
| tlg0057.tlg039 | Galen | De ptisana | grc | 39 | No | No | 0 | 0 |
| tlg2200.tlg00460 | Libanius | Oratio 60 | grc | 39 | No | No | 0 | 0 |
| tlg0086.tlg054 | Aristotle | Physica (textus alter) | grc | 39 | No | No | 0 | 0 |
| tlg0627.tlg018 | Hippocrates | De arte | grc | 39 | No | No | 0 | 0 |
| tlg4075.tlg002 | Marinus, 5th century | Commentarium in Euclidis data | grc | 39 | No | No | 0 | 0 |
| tlg0557.tlg005 | Epictetus | Gnomologium Epicteteum (e Stobaei libris 3‑4) | grc | 38 | No | No | 0 | 0 |
| tlg0086.tlg052 | Aristotle | De anima (codicis E fragmenta recensionis a vulgata diversae) | grc | 38 | No | No | 0 | 0 |
| tlg0530.tlg032 | Pseudo-Galen | De theriaca ad Pamphilianum | grc | 38 | No | No | 0 | 0 |
| tlg2200.tlg00438 | Libanius | Oratio 38 | grc | 38 | No | No | 0 | 0 |
| tlg1286.tlg001 | Hermetica | Poimandres | grc | 38 | No | No | 0 | 0 |
| tlg0593.1st1K002 | Gorgias of Leontini | Defense of Palamedes | grc | 38 | No | No | 0 | 0 |
| tlg1799.tlg014 | Euclid | Phaenomena (demonstrationes alterae recensionis b) | grc | 38 | No | No | 0 | 0 |
| tlg0317.tlg002 | Acta Joannis | Acta Joannis (recensio) | grc | 38 | No | No | 0 | 0 |
| tlg2200.tlg00403 | Libanius | Oratio 3 | grc | 38 | No | No | 0 | 0 |
| tlg1134.tlg001 | Anonymous Iamblichi | Fragmenta | grc | 37 | No | No | 0 | 0 |
| tlg1286.tlg010 | Hermetica | Κλείς | grc | 37 | No | No | 0 | 0 |
| tlg2200.tlg00437 | Libanius | Oratio 37 | grc | 37 | No | No | 0 | 0 |
| tlg1286.tlg011 | Hermetica | Νοῦ πρὸς Ἑρμῆν | grc | 37 | No | No | 0 | 0 |
| tlg0533.tlg007 | Callimachus | Iambi | grc | 37 | No | No | 0 | 0 |
| tlg0527.tlg039 | Septuaginta | Joel | grc | 36 | No | No | 0 | 0 |
| tlg2200.tlg00439 | Libanius | Oratio 39 | grc | 36 | No | No | 0 | 0 |
| tlg2039.tlg004 | Diophantus Alexandrinus | Fragmentum [Sp.] (e cod. Paris. 453) | grc | 36 | No | No | 0 | 0 |
| tlg0086.tlg016 | Aristotle | De insomniis | grc | 36 | No | No | 0 | 0 |
| tlg0610.perseus002 | Alcidamas | Peri Sophiston | grc | 36 | No | No | 0 | 0 |
| tlg0057.tlg082 | Galen | De sophismatis seu captionibus penes dictionem | grc | 36 | No | No | 0 | 0 |
| tlg5019.tlg002 | Scholia in Dionysium Periegetam | Scholia in Dionysii Periegetae orbis descriptionem (scholia vetera) | grc | 36 | No | No | 0 | 0 |
| tlg2632.tlg001 | Comarius | De lapide philosophorum | grc | 36 | No | No | 0 | 0 |
| tlg0627.tlg015 | Hippocrates | De humoribus | grc | 35 | No | No | 0 | 0 |
| tlg1596.tlg002 | Philolaus of Croton | Fragmenta | grc | 35 | No | No | 0 | 0 |
| tlg0527.tlg047 | Septuaginta | Malachias | grc | 35 | No | No | 0 | 0 |
| tlg2959.tlg005 | Methodius | De Creatis (Fragmenta Ap. Photium, Bibl. Cod. 235) | grc | 35 | No | No | 0 | 0 |
| tlg1286.tlg013 | Hermetica | Πρὸς τὸν υἱὸν Τὰτ ἐν ὄρει λόγος ἀπόκρυφος περὶ παλιγγενεσίας καὶ σιγῆς ἐπαγγελίας | grc | 35 | No | No | 0 | 0 |
| tlg2178.tlg004 | Cassius Longinus | Fragmenta | grc | 34 | No | No | 0 | 0 |
| tlg1390.tlg004 | Hecataeus of Abderita | Fragmenta | grc | 34 | No | No | 0 | 0 |
| tlg0093.tlg010x06 | Theophrastus | De Sudore | grc | 34 | No | No | 0 | 0 |
| tlg0537.tlg014 | Epicurus | Gnomologium Vaticanum Epicureum | grc | 34 | No | No | 0 | 0 |
| tlg0086.tlg024 | Aristotle | De memoria et reminiscentia | grc | 34 | No | No | 0 | 0 |
| tlg2949.tlg001 | Acta Barnabae | Acta Barnabae | grc | 34 | No | No | 0 | 0 |
| tlg0751.tlg005 | Pseudo-Hippocrates | Ἑρμηνεία περὶ ἐνεργῶν λίθων | grc | 34 | No | No | 0 | 0 |
| tlg0606.tlg001 | Rufus Soph. | Ars rhetorica | grc | 34 | No | No | 0 | 0 |
| tlg0628.tlg003 | Musonius Rufus | Spurious Letters | grc | 34 | No | No | 0 | 0 |
| tlg0059.tlg037 | Plato | Definitiones | grc | 34 | No | No | 0 | 0 |
| tlg2027.tlg002 | Valerius Apsines | Περὶ τῶν ἐσχηματισμένων προβλημάτων | grc | 34 | No | No | 0 | 0 |
| tlg4102.tlg037 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Philemonem (E Cod. Paris. Coislin. 204) | grc | 34 | No | No | 0 | 0 |
| tlg0627.tlg024a | Hippocrates | De genitura | grc | 33 | No | No | 0 | 0 |
| tlg2200.tlg00441 | Libanius | Oratio 41 | grc | 33 | No | No | 0 | 0 |
| tlg4026.tlg002 | Anonymi in Aristotelis Artem Rhetoricam | Fragmentum commentarii in Aristotelis rhetorica | grc | 33 | No | No | 0 | 0 |
| tlg2042.tlg052 | Origen | Selecta in Numeros | grc | 33 | No | No | 0 | 0 |
| tlg0087.tlg027 | Aelius Herodianus | Περὶ ῥηματικῶν ὀνομάτων | grc | 33 | No | No | 0 | 0 |
| tlg0057.tlg024 | Galen | De optima corporis nostri constitutione | grc | 32 | No | No | 0 | 0 |
| tlg2042.tlg070 | Origen | Adnotationes in Deuteronomium (fragmenta e catenis) | grc | 32 | No | No | 0 | 0 |
| tlg0527.tlg052 | Septuaginta | Epistula Jeremiae | grc | 32 | No | No | 0 | 0 |
| tlg1669.tlg004 | Serapion Astrologus | Fragmenta | grc | 32 | No | No | 0 | 0 |
| tlg0057.tlg034 | Galen | De parvae pilae exercitio | grc | 32 | No | No | 0 | 0 |
| tlg1367.tlg001 | Euripides Epistulae | Epistulae | grc | 32 | No | No | 0 | 0 |
| tlg0527.tlg044 | Septuaginta | Sophonias | grc | 31 | No | No | 0 | 0 |
| tlg1634.tlg002 | Prodicus | Fragmenta | grc | 31 | No | No | 0 | 0 |
| tlg1551.tlg002 | Oracula Sibyllina | Fragmenta | grc | 31 | No | No | 0 | 0 |
| tlg4037.tlg001 | Anonymi Paradoxographi | De Incredibilibus (excerpta Vaticana) | grc | 31 | Yes | Yes | 1 | 1 |
| tlg2034.tlg027 | Porphyrius | Historia philosophiae (fragmenta) | grc | 31 | No | No | 0 | 0 |
| tlg1286.tlg012 | Hermetica | Περὶ νοῦ κοινοῦ πρὸς Τάτ | grc | 31 | No | No | 0 | 0 |
| tlg0751.tlg034 | Pseudo-Hippocrates | De septimestri partu | grc | 31 | No | No | 0 | 0 |
| tlg2035.tlg003 | Athanasius of Alexandria | De decretis Nicaenae synodi | grc | 30 | No | No | 0 | 0 |
| tlg1805.tlg010 | Vitae Homeri | Sudae vita | grc | 30 | No | No | 0 | 0 |
| tlg0627.tlg050 | Hippocrates | De habitu decenti | grc | 30 | No | No | 0 | 0 |
| tlg0057.tlg002 | Galen | De optima doctrina | grc | 30 | No | No | 0 | 0 |
| tlg0627.tlg046 | Hippocrates | De alimento | grc | 30 | No | No | 0 | 0 |
| tlg1664.tlg001 | Seniores Alexandrini | Fragmenta | grc | 30 | No | No | 0 | 0 |
| tlg0527.tlg043 | Septuaginta | Habacuc | grc | 30 | No | No | 0 | 0 |
| tlg0627.tlg030 | Hippocrates | De fistulis | grc | 29 | No | No | 0 | 0 |
| tlg0627.tlg049 | Hippocrates | De medico | grc | 29 | No | No | 0 | 0 |
| tlg2200.tlg00436 | Libanius | Oratio 36 | grc | 29 | No | No | 0 | 0 |
| tlg2029.tlg001 | Anonymi summaria ratio geographiae in sphaera intelligendae | Anonymi summaria ratio geographiae in sphaera intelligendae | grc | 29 | No | No | 0 | 0 |
| tlg1347.tlg004 | Epimenides | Fragmenta | grc | 29 | No | No | 0 | 0 |
| tlg0627.tlg051 | Hippocrates | Praeceptiones | grc | 29 | No | No | 0 | 0 |
| tlg0627.tlg022 | Hippocrates | De liquidorum usu | grc | 29 | No | No | 0 | 0 |
| tlg2042.tlg051 | Origen | Selecta in Leviticum | grc | 28 | No | No | 0 | 0 |
| tlg0627.tlg020 | Hippocrates | De salubri diaeta | grc | 28 | No | No | 0 | 0 |
| tlg0527.tlg055 | Septuaginta | Susanna (Theodotionis versio) | grc | 28 | No | No | 0 | 0 |
| tlg0527.tlg041 | Septuaginta | Jonas | grc | 27 | No | No | 0 | 0 |
| tlg2200.tlg00551 | Libanius | Declamatio 51 | grc | 27 | No | No | 0 | 0 |
| tlg0070.tlg001 | Isidore, of Charax | Mansiones Parthicae | grc | 27 | No | No | 0 | 0 |
| tlg0357.tlg001 | Didymus Alexandrinus | Mensurae marmorum ac lignorum | grc | 27 | No | No | 0 | 0 |
| tlg0087.tlg018 | Aelius Herodianus | Μονόβιβλον περὶ τοῦ μὴ πάντα τὰ ῥήματα κλίνεσθαι εἰς πάντας τοὺς χρόνους | grc | 27 | No | No | 0 | 0 |
| tlg0627.tlg042 | Hippocrates | De glandulis | grc | 27 | No | No | 0 | 0 |
| tlg0069.tlg001 | Dionysius, Calliphontis | Descriptio Graeciae | grc | 27 | No | No | 0 | 0 |
| tlg0057.tlg048 | Galen | De typis | grc | 27 | No | No | 0 | 0 |
| tlg1287.tlg001 | Crantor | Fragmenta | grc | 27 | No | No | 0 | 0 |
| tlg2959.tlg006 | Methodius | Adversus Porphyrium (Fragmenta) | grc | 26 | No | No | 0 | 0 |
| tlg2691.tlg002 | Musaeus, Eleusinius | Fragmenta | grc | 26 | No | No | 0 | 0 |
| tlg0580.tlg001 | Paradoxographus Florentinus | Mirabilia de aquis | grc | 26 | No | No | 0 | 0 |
| tlg0057.tlg003 | Galen | Quod optimus medicus sit quoque philosophus | grc | 26 | No | No | 0 | 0 |
| tlg0086.tlg020 | Aristotle | De longitudine et brevitate vitae | grc | 26 | No | No | 0 | 0 |
| tlg1118.tlg003 | Pseudo-Dioscorides | De lapidibus | grc | 26 | No | No | 0 | 0 |
| tlg0086.tlg018 | Aristotle | De iuventute et senectute, De vita et morte | grc | 26 | No | No | 0 | 0 |
| tlg0527.tlg042 | Septuaginta | Nahum | grc | 26 | No | No | 0 | 0 |
| tlg0057.tlg084 | Galen | De substantia facultatum naturalium fragmentum | grc | 26 | No | No | 0 | 0 |
| tlg0537.tlg013 | Epicurus | Ratae Sententiae | grc | 25 | No | No | 0 | 0 |
| tlg1131.tlg001 | Anonymus Ad Avircium Marcellum contra Cataphrygas | Ad Avircium Marcellum contra Cataphrygas | grc | 25 | No | No | 0 | 0 |
| tlg0037.tlg001 | Anacharsis | Epistulae | grc | 25 | No | No | 0 | 0 |
| tlg0061.tlg005 | Pseudo-Lucian | Ocypus | grc | 24 | No | No | 0 | 0 |
| tlg1129.tlg001 | Anonymi de Barbarismo et Soloecismo | De barbarismo et soloecismo | grc | 24 | No | No | 0 | 0 |
| tlg2200.tlg00406 | Libanius | Oratio 6 | grc | 24 | No | No | 0 | 0 |
| tlg1286.tlg018 | Hermetica | Περὶ τῆς ὑπὸ τοῦ πάθους τοῦ σώματος ἐμποδιζομένης ψυχῆς | grc | 23 | No | No | 0 | 0 |
| tlg0593.1st1K001 | Gorgias of Leontini | Encomium of Helen | grc | 23 | No | No | 0 | 0 |
| tlg0031.tlg002 | New Testament | Gospel of Mark | grc | 23 | No | No | 0 | 0 |
| tlg0649.tlg002 | Lesbonax (Rhetorician) | Protrepticus A | grc | 23 | No | No | 0 | 0 |
| tlg0620.tlg002 | Archytas of Tarentum | Fragmenta | grc | 23 | No | No | 0 | 0 |
| tlg1699.tlg002 | Teles Megarenesis | Περὶ αὐταρκείας | grc | 23 | No | No | 0 | 0 |
| tlg0565.tlg002 | Soranus | De signis Fracturarum | grc | 23 | No | No | 0 | 0 |
| tlg1319.tlg002 | Diogenes of Apollonia | Fragmenta | grc | 23 | No | No | 0 | 0 |
| tlg0693.tlg002 | Albinus | Introduction to Plato's Dialogues | grc | 23 | No | No | 0 | 0 |
| tlg0527.tlg045 | Septuaginta | Aggaeus | grc | 22 | No | No | 0 | 0 |
| tlg0537.tlg012 | Epicurus | Epistula ad Menoeceum | grc | 22 | No | No | 0 | 0 |
| tlg2200.tlg00408 | Libanius | Oratio 8 | grc | 22 | No | No | 0 | 0 |
| tlg2050.tlg001 | Eunapius | Vitae Sophistarum | grc | 22 | No | No | 0 | 0 |
| tlg1802.tlg001 | Versus heroici | Versus heroici | grc | 22 | No | No | 0 | 0 |
| tlg0572.tlg001 | Gaius Romanus | Fragmenta | grc | 22 | No | No | 0 | 0 |
| tlg1286.tlg002 | Hermetica | Dialogus (sine titulo) | grc | 22 | No | No | 0 | 0 |
| tlg1286.tlg016 | Hermetica | Ὅροι Ἀσκληπιοῦ πρὸς Ἄμμωνα βασιλέα | grc | 22 | No | No | 0 | 0 |
| tlg2233.tlg002 | Pseudo-Polemon | Physiognomonica | grc | 21 | No | No | 0 | 0 |
| tlg0093.tlg010x04 | Theophrastus | De Lassitudine | grc | 21 | No | No | 0 | 0 |
| tlg2042.tlg084 | Origen | Fragmenta In Jeremiam (E Philocalia) | grc | 21 | No | No | 0 | 0 |
| tlg1434.tlg004 | Hippias of Elis | Fragmenta | grc | 21 | No | No | 0 | 0 |
| tlg0627.tlg053 | Hippocrates | De diebus criticis | grc | 21 | No | No | 0 | 0 |
| tlg2200.tlg00409 | Libanius | Oratio 9 | grc | 21 | No | No | 0 | 0 |
| tlg0057.tlg107 | Galen | De experientia medica | grc | 20 | No | No | 0 | 0 |
| tlg0565.tlg004 | Soranus | Vita Hippocratis | grc | 20 | No | No | 0 | 0 |
| tlg2972.tlg001 | Anonymi de Terrae Motibus | Anonymi Dissertatio De Terrae Motibus | grc | 20 | No | No | 0 | 0 |
| tlg1750.tlg003 | Vitae Prophetarum | De prophetarum vita et obitu (recensio scholiis Hesychii aliorumque patrum in prophetas adjecta) | grc | 20 | No | No | 0 | 0 |
| tlg0362.tlg001 | Carmina Delphis Inventa | Carmina Delphis Inventa | grc | 20 | No | No | 0 | 0 |
| tlg1699.tlg003 | Teles Megarenesis | Περὶ φυγῆς | grc | 20 | No | No | 0 | 0 |
| tlg1699.tlg004 | Teles Megarenesis | Περὶ συγκρίσεως πενίας καὶ πλούτου | grc | 20 | No | No | 0 | 0 |
| tlg2042.tlg054 | Origen | Selecta in Jesum Nave | grc | 20 | No | No | 0 | 0 |
| tlg0527.tlg054 | Septuaginta | Susanna (translatio Graeca) | grc | 20 | No | No | 0 | 0 |
| tlg4003.tlg003 | Marcianus, of Heraclea | Artemidori Geographia (Epitome Marciani) | grc | 20 | No | No | 0 | 0 |
| tlg1441.tlg001 | Iamblichus (Scr. Erot.) | Babyloniaca | grc | 20 | No | No | 0 | 0 |
| tlg0627.tlg029 | Hippocrates | De haemorrhoidibus | grc | 20 | No | No | 0 | 0 |
| tlg0358.tlg005 | Nicomachus of Gerasa | Problemata arithmetica | grc | 19 | No | No | 0 | 0 |
| tlg1402.tlg002 | Hephaestion | Introduction to Meter | grc | 19 | No | No | 0 | 0 |
| tlg0627.tlg045 | Hippocrates | De corde | grc | 19 | No | No | 0 | 0 |
| tlg0527.tlg059 | Septuaginta | Bel et Draco (Theodotionis versio) | grc | 19 | No | No | 0 | 0 |
| tlg3129.ogl001 | Theophylactus | Commentary on St. Cyril In XII Prophetas | grc | 19 | No | No | 0 | 0 |
| tlg0086.tlg008 | Aristotle | De divinatione per somnum | grc | 19 | No | No | 0 | 0 |
| tlg1486.tlg002 | Matron of Pitana | Fragmenta | grc | 19 | No | No | 0 | 0 |
| tlg1286.tlg005 | Hermetica | Πρὸς Τὰτ υἱόν ὅτι ἀφανὴς θεὸς φανερώτατός ἐστιν | grc | 19 | No | No | 0 | 0 |
| tlg2140.tlg001 | Iamblichus Alchemista | Fragmentum alchemica | grc | 19 | No | No | 0 | 0 |
| tlg0552.tlg013 | Archimedes | Fragmenta | grc | 19 | No | No | 0 | 0 |
| tlg1805.tlg002 | Vitae Homeri | Plutarchi vita | grc | 18 | No | No | 0 | 0 |
| tlg0527.tlg058 | Septuaginta | Bel et Draco (translatio Graeca) | grc | 18 | No | No | 0 | 0 |
| tlg1286.tlg009 | Hermetica | Περὶ νοήσεως καὶ αἰσθήσεως. [ὅτι ἐν μόνῳ τῷ θεῷ τὸ καλὸν καὶ ἀγαθόν ἐστιν, ἀλλαχόθι δὲ οὐδαμοῦ] | grc | 18 | No | No | 0 | 0 |
| tlg0627.tlg047 | Hippocrates | De visu | grc | 18 | No | No | 0 | 0 |
| tlg0086.tlg011 | Aristotle | Epistulae | grc | 18 | No | No | 0 | 0 |
| tlg0657.tlg001 | Crateuas | Fragmenta | grc | 18 | No | No | 0 | 0 |
| tlg1665.tlg001 | Seniores Apud Irenaeum | Reliquiae plurium anonymorum | grc | 17 | No | No | 0 | 0 |
| tlg4026.tlg003 | Anonymi in Aristotelis Artem Rhetoricam | Fragmentum paraphrasis in Aristotelis rhetorica | grc | 17 | No | No | 0 | 0 |
| tlg0061.tlg004 | Pseudo-Lucian | Halcyon | grc | 17 | No | No | 0 | 0 |
| tlg2178.tlg002 | Cassius Longinus | Excerpta | grc | 17 | No | No | 0 | 0 |
| tlg3135.tlg012 | Joannes Zonaras | Chronologia | grc | 17 | No | No | 0 | 0 |
| tlg0064.tlg001 | Hanno | Periplus Hannonis | grc | 17 | No | No | 0 | 0 |
| tlg1286.tlg004 | Hermetica | Πρὸς Τάτ ὁ κρατήρ ἡ μονάς | grc | 16 | No | No | 0 | 0 |
| tlg1699.tlg008 | Teles Megarenesis | Περὶ ἀπαθείας | grc | 16 | No | No | 0 | 0 |
| tlg4102.tlg045 | Catenae (Novum Testamentum) | Catena in epistulam Joannis iii (catena Andreae) (e cod. Oxon. coll. nov. 58) | grc | 16 | No | No | 0 | 0 |
| tlg0649.tlg003 | Lesbonax (Rhetorician) | Protrepticus B | grc | 16 | No | No | 0 | 0 |
| tlg0057.tlg071 | Galen | De hirudinibus, revulsione, cucurbitula, incisione et scarificatione | grc | 16 | No | No | 0 | 0 |
| tlg4086.tlg002 | Agathodaemon | Explanation and Commentary on the Oracle of Orpheus | grc | 16 | No | No | 0 | 0 |
| tlg1329.tlg001 | Dionysius Corinthius | Fragmenta | grc | 16 | No | No | 0 | 0 |
| tlg1402.tlg004 | Hephaestion | De Signis | grc | 16 | No | No | 0 | 0 |
| tlg1799.tlg013 | Euclid | Phaenomena (recensio b) | grc | 16 | No | No | 0 | 0 |
| tlg2200.tlg00407 | Libanius | Oratio 7 | grc | 15 | No | No | 0 | 0 |
| tlg4102.tlgX01 | Catenae (Novum Testamentum) | Prooemium Pseudo-Oecumenii In Apocalypsin Commentarii (E Cod.) | grc | 15 | No | No | 0 | 0 |
| tlg0591.1st1K002 | Antisthenes | Odysseus | grc | 15 | No | No | 0 | 0 |
| tlg0046.tlg001 | Niciae Epistula | Epistula | grc | 15 | No | No | 0 | 0 |
| tlg0093.tlg010x05 | Theophrastus | De Vertigine | grc | 15 | No | No | 0 | 0 |
| tlg0527.tlg040 | Septuaginta | Abdias | grc | 15 | No | No | 0 | 0 |
| tlg0057.tlg025 | Galen | De bono habitu | grc | 15 | No | No | 0 | 0 |
| tlg0045.tlg001 | Artaxerxis Epistulae | Epistulae | grc | 15 | No | No | 0 | 0 |
| tlg0087.tlg030 | Aelius Herodianus | Συμπόσιον | grc | 15 | No | No | 0 | 0 |
| tlg0087.tlg025 | Aelius Herodianus | De figuris | grc | 15 | No | No | 0 | 0 |
| tlg0552.tlg002 | Archimedes | Dimensio circuli | grc | 14 | No | No | 0 | 0 |
| tlg0627.tlg041 | Hippocrates | De dentitione | grc | 14 | No | No | 0 | 0 |
| tlg0057.tlg035 | Galen | De venereis | grc | 14 | No | No | 0 | 0 |
| tlg0627.tlg035 | Hippocrates | De octimestri partu | grc | 14 | No | No | 0 | 0 |
| tlg0633.tlg001 | Lysis | Epistula ad Hipparchum | grc | 14 | No | No | 0 | 0 |
| tlg0086.tlg046 | Aristotle | De ventorum situ et nominibus | grc | 14 | No | No | 0 | 0 |
| tlg1286.tlg014 | Hermetica | Ἀσκληπιῷ εὖ φρονεῖν | grc | 14 | No | No | 0 | 0 |
| tlg1271.tlg004 | Clemens Romanus (Clement of Rome) | Contestatio [Sp.] | grc | 14 | No | No | 0 | 0 |
| tlg1286.tlg006 | Hermetica | Ὅτι ἐν μόνῳ τῷ θεῷ τὸ ἀγαθόν ἐστιν, ἀλλαχόθι δὲ οὐδαμοῦ | grc | 13 | No | No | 0 | 0 |
| tlg0007.tlg147 | Plutarch | Ἐκλογὴ περὶ τῶν ἀδυνάτων | grc | 13 | No | No | 0 | 0 |
| ggm0001.ggm001 | Anonymous | Anametresis Pontou | grc | 13 | No | No | 0 | 0 |
| tlg1337.tlg003 | Dorotheus of Sidon | Fragmenta alia antiqua | grc | 13 | No | No | 0 | 0 |
| tlg2042.tlg066 | Origen | Adnotationes in Genesim | grc | 13 | No | No | 0 | 0 |
| tlg4102.tlg044 | Catenae (Novum Testamentum) | Catena in epistulam Joannis ii (catena Andreae) (e cod. Oxon. coll. nov. 58). | grc | 13 | No | No | 0 | 0 |
| tlg0057.tlg114 | Galen | De causis respirationis | grc | 13 | No | No | 0 | 0 |
| tlg5022.tlg007 | Scholia in Euclidem | Scholia in Euclidis data et catoptrica | grc | 13 | No | No | 0 | 0 |
| tlg1681.tlg001 | Solonis Epistulae | Epistulae | grc | 13 | No | No | 0 | 0 |
| tlg0044.tlg001 | Antiochus Epistolographus | Epistulae | grc | 12 | No | No | 0 | 0 |
| tlg2042.tlg068 | Origen | Adnotationes in Leviticum (fragmenta e catenis) | grc | 12 | No | No | 0 | 0 |
| tlg0057.tlg040 | Galen | De dignotione ex insomniis | grc | 12 | No | No | 0 | 0 |
| tlg1805.tlg003 | Vitae Homeri | Vita Proculea (e Chrestomathia) | grc | 12 | No | No | 0 | 0 |
| tlg4170.tlg001a | Vitae Pindari et varia de Pindaro | Vita Ambrosiana | grc | 12 | No | No | 0 | 0 |
| tlg4170.tlg001b | Vitae Pindari et varia de Pindaro | Vita Thomana et hypothesis Olympiorum | grc | 12 | No | No | 0 | 0 |
| tlg0627.tlg039 | Hippocrates | De exsectione foetus | grc | 12 | No | No | 0 | 0 |
| tlg0552.tlg012 | Archimedes | Problema bovinum | grc | 12 | No | No | 0 | 0 |
| tlg2200.tlg00444 | Libanius | Oratio 44 | grc | 12 | No | No | 0 | 0 |
| tlg0575.tlg001 | Moschion Gnomologus | Sententiae | grc | 12 | No | No | 0 | 0 |
| tlg1602.tlg001 | Philoxenus of Alexandria | Fragmenta | grc | 11 | No | No | 0 | 0 |
| tlg1805.tlg006 | Vitae Homeri | Vita quinta | grc | 11 | No | No | 0 | 0 |
| tlg1447.tlg009 | Irenaeus, Saint, Bishop of Lyon | Fragmenta Synodicae Epistulae. | grc | 11 | No | No | 0 | 0 |
| tlg1409.opp003 | Heraclides Ponticus | Epitoma to Res Publica Atheniensium | grc | 11 | No | No | 0 | 0 |
| tlg0575.tlg002 | Moschion Gnomologus | Hypothecae | grc | 11 | No | No | 0 | 0 |
| tlg0233.tlg001 | Hipponax | Fragmentum (128) | grc | 11 | No | No | 0 | 0 |
| tlg1699.tlg005 | Teles Megarenesis | Περὶ συγκρίσεως πενίας καὶ πλούτου | grc | 11 | No | No | 0 | 0 |
| tlg0039.tlg001 | Mithridatis Epistula | Epistula | grc | 11 | No | No | 0 | 0 |
| tlg0509.tlg001 | Myia | Epistula ad Phyllidem | grc | 11 | No | No | 0 | 0 |
| tlg1271.tlg003 | Clemens Romanus (Clement of Rome) | Epistula Petri ad Jacobum [Sp.] | grc | 10 | No | No | 0 | 0 |
| tlg0643.opp003 | Anonymus Londinensis | Iatrica Fragmenta Reliqua | grc | 10 | No | No | 0 | 0 |
| tlg1765.tlg004 | Vitae Aesopi | Vita Aesopi (fort. auctore Aphthonio) | grc | 10 | No | No | 0 | 0 |
| tlg1286.tlg003 | Hermetica | Hieros logos | grc | 10 | No | No | 0 | 0 |
| tlg0559.tlg005 | Hero of Alexandria | Catoptrica | grc | 10 | No | No | 0 | 0 |
| tlg0087.tlg020 | Aelius Herodianus | Μονόβιβλον περὶ τοῦ ἦν | grc | 10 | No | No | 0 | 0 |
| tlg0627.tlg014 | Hippocrates | Lex | grc | 10 | No | No | 0 | 0 |
| tlg1626.tlg001 | Polycrates Ephesius | Fragmentum Synodicae Epistulae | grc | 10 | No | No | 0 | 0 |
| tlg1402.tlg005 | Hephaestion | Fragments | grc | 10 | No | No | 0 | 0 |
| tlg1749.tlg001 | Vitae Hesiodi Particula | Vitae Hesiodi Particula | grc | 10 | No | No | 0 | 0 |
| tlg0591.1st1K001 | Antisthenes | Ajax | grc | 10 | No | No | 0 | 0 |
| tlg2042.tlg069 | Origen | Adnotationes in Numeros | grc | 10 | No | No | 0 | 0 |
| tlg0627.tlg037 | Hippocrates | De virginum morbis | grc | 10 | No | No | 0 | 0 |
| tlg1805.tlg005 | Vitae Homeri | Vita quinta | grc | 10 | No | No | 0 | 0 |
| tlg1286.tlg008 | Hermetica | Ὅτι οὐδὲν τῶν ὄντων ἀπόλλυται, ἀλλὰ τὰς μεταβολὰς ἀπωλείας καὶ θανάτους πλανώμενοι λέγουσιν | grc | 10 | No | No | 0 | 0 |
| tlg1264.tlg003 | Chrysippus | Fragmenta quae ad explicationem carminum Homericorum pertinent | grc | 9 | No | No | 0 | 0 |
| tlg2042.tlg055 | Origen | Selecta in Judices | grc | 9 | No | No | 0 | 0 |
| tlg0632.tlg002 | Pythagoras | Epistulae | grc | 9 | No | No | 0 | 0 |
| tlg0552.tlg009 | Archimedes | Stomachion | grc | 9 | No | No | 0 | 0 |
| tlg0087.tlg023 | Aelius Herodianus | Περὶ ἀντωνυμιῶν | grc | 9 | No | No | 0 | 0 |
| tlg1705.tlg001 | Thales | Epistulae | grc | 9 | No | No | 0 | 0 |
| tlg0627.tlg040 | Hippocrates | De anatomia | grc | 8 | No | No | 0 | 0 |
| tlg0083.tlg003 | Dionysius of Byzantium | De Bospori Navigatione | grc | 8 | No | No | 0 | 0 |
| tlg0087.tlg009a | Aelius Herodianus | Ἐκ τῶν Ἡρωδιανοῦ ὑπομνημάτων τῶν περὶ παθῶν Διδύμου | grc | 8 | No | No | 0 | 0 |
| tlg1805.tlg008 | Vitae Homeri | Tzetzae vita | grc | 8 | No | No | 0 | 0 |
| tlg2970.tlg001 | Severus Philosophus | Περὶ ψυχῆς (fragmentum) | grc | 8 | No | No | 0 | 0 |
| tlg1286.tlg007 | Hermetica | Ὅτι μέγιστον κακὸν ἐν ἀνθρώποις ἡ περὶ τοῦ θεοῦ ἀγνωσία | grc | 8 | No | No | 0 | 0 |
| tlg0087.tlg019 | Aelius Herodianus | Περὶ μετοχῶν | grc | 8 | No | No | 0 | 0 |
| tlg0557.tlg004 | Epictetus | Gnomologium Epicteteum (e Stobaei libris 1-2) | grc | 8 | No | No | 0 | 0 |
| tlg1699.tlg001 | Teles Megarenesis | Περὶ τοῦ δοκεῖν καὶ τοῦ εἶναι | grc | 8 | No | No | 0 | 0 |
| tlg2042.tlg061 | Origen | Fragmenta ex commentariis in Ezechielem | grc | 8 | No | No | 0 | 0 |
| tlg0629.tlg001 | Periander | Epistulae | grc | 8 | No | No | 0 | 0 |
| tlg2959.tlg010 | Methodius | Fragmenta Incerta [Sp.] | grc | 8 | No | No | 0 | 0 |
| tlg0643.tlg002 | Anonymus Londinensis | Anonymus Londinensis Fragmenta | grc | 8 | No | No | 0 | 0 |
| tlg2018.tlg008 | Eusebius of Caesarea | Epistula ad Flacillum | grc | 8 | No | No | 0 | 0 |
| tlg4170.tlg001c | Vitae Pindari et varia de Pindaro | Vita metrica | grc | 8 | No | No | 0 | 0 |
| tlg0618.tlg001 | Antigoni Epistula | Epistula | grc | 8 | No | No | 0 | 0 |
| tlg4170.tlg001d | Vitae Pindari et varia de Pindaro | Pentathlon et de novem lyricis | grc | 8 | No | No | 0 | 0 |
| tlg0074.tlg008 | Arrian | Epistula ad Lucium Gellium | grc | 7 | No | No | 0 | 0 |
| tlg2042.tlg067 | Origen | Adnotationes in Exodum | grc | 7 | No | No | 0 | 0 |
| tlg1699.tlg006 | Teles Megarenesis | Περὶ τοῦ μὴ εἶναι τέλος ἡδονήν | grc | 7 | No | No | 0 | 0 |
| tlg0627.tlg013 | Hippocrates | Iusiurandum | grc | 7 | No | No | 0 | 0 |
| tlg0093.tlg010x07 | Theophrastus | De Animi Defectione | grc | 7 | No | No | 0 | 0 |
| tlg2042.tlg015 | Origen | Fragmentum In Librum Primum Regnorum (In Catenis de Cantico Canticorum) | grc | 7 | No | No | 0 | 0 |
| tlg0639.tlg001 | Menecrates Medicus | Epistula | grc | 7 | No | No | 0 | 0 |
| tlg0666.tlg001 | Adrianus of Tyre | Declamatio | grc | 7 | No | No | 0 | 0 |
| tlg1699.tlg007 | Teles Megarenesis | Περὶ περιστάσεων | grc | 7 | No | No | 0 | 0 |
| tlg1799.tlg017 | Euclid | Epigramma | grc | 7 | No | No | 0 | 0 |
| tlg1765.tlg005 | Vitae Aesopi | Βιβλίον μυθικὸν τοῦ Αἰσώπου | grc | 7 | No | No | 0 | 0 |
| tlg2022.tlg060 | Gregory of Nazianzus | Carmina moralia | grc | 7 | No | No | 0 | 0 |
| tlg2042.tlg012 | Origen | Fragmentum In Lamentationes (In Catenis de Octateucho) | grc | 7 | No | No | 0 | 0 |
| tlg2042.tlg071 | Origen | Adnotationes in Jesu filium Nave (fragmenta e catenis) | grc | 7 | No | No | 0 | 0 |
| tlg0005.tlg003 | Theocritus | Syrinx | grc | 7 | No | No | 0 | 0 |
| tlg1805.tlg004 | Vitae Homeri | Vita quarta | grc | 7 | No | No | 0 | 0 |
| tlg0081.tlg007 | Dionysius of Halicarnassus | Libri secundi de antiquis oratoribus reliquiae | grc | 6 | No | No | 0 | 0 |
| tlg0087.tlg028 | Aelius Herodianus | Περὶ μονοσυλλάβων | grc | 6 | No | No | 0 | 0 |
| tlg0676.tlg001 | Aglaias, Byzantius | Remedy against Incipient Cataracts | grc | 6 | No | No | 0 | 0 |
| tlg2042.tlg072 | Origen | Adnotationes in Judices | grc | 6 | No | No | 0 | 0 |
| tlg1286.tlg017 | Hermetica | Dialogus (sine titulo) | grc | 6 | No | No | 0 | 0 |
| tlg1805.tlg007 | Vitae Homeri | Vita septima | grc | 6 | No | No | 0 | 0 |
| tlg2189.tlg003 | Callinicus | Fragmenta | grc | 6 | No | No | 0 | 0 |
| tlg1805.tlg009 | Vitae Homeri | Eustathii vita | grc | 6 | No | No | 0 | 0 |
| tlg0087.tlg006 | Aelius Herodianus | Περὶ Ἀττικῆς προσῳδίας | grc | 6 | No | No | 0 | 0 |
| tlg0087.tlg024 | Aelius Herodianus | Περὶ ἐπιρρημάτων | grc | 5 | No | No | 0 | 0 |
| tlg2138.tlg001 | Canticum Euripidis | Ex Orestis Stasimo I | grc | 5 | No | No | 0 | 0 |
| ogl0001.ogl001 | Pinytus, Saint, Bishop of Knossos | De Epistola Pinyti ad Dionysium | grc | 5 | No | No | 0 | 0 |
| tlg0542.tlg001 | Julius Pollux | Onomasticon | grc | 5 | No | No | 0 | 0 |
| tlg2959.tlg008 | Methodius | De Martyribus (Fragmenta) | grc | 5 | No | No | 0 | 0 |
| tlg0093.tlg010x08 | Theophrastus | De Nervorum Resolutione | grc | 5 | No | No | 0 | 0 |
| tlg2139.tlg001 | Epitaphium Sicili | Sicili Epitaphium | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg015 | Aelius Herodianus | Μονόβιβλον περὶ τοῦ ὕδωρ | grc | 4 | No | No | 0 | 0 |
| tlg2039.tlg003 | Diophantus Alexandrinus | Fragmentum [Sp.] (e cod. Paris. suppl. gr. 387, fol. 181r) | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg016 | Aelius Herodianus | Περὶ τοῦ ζώς | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg032 | Aelius Herodianus | Εἰς τὴν Ἀπολλωνίου εἰσαγωγήν | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg031 | Aelius Herodianus | Προτάσεις | grc | 4 | No | No | 0 | 0 |
| tlg1126.tlg003 | Anubion, Poeta Astrologus | Fragmenta | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg005 | Aelius Herodianus | Περὶ πνευμάτων | grc | 4 | No | No | 0 | 0 |
| tlg4086.tlg001 | Agathodaemon | Alchemical Fragment | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg017 | Aelius Herodianus | Περὶ συζυγιῶν | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg029 | Aelius Herodianus | Περὶ γάμου καὶ συμβιώσεως | grc | 4 | No | No | 0 | 0 |
| tlg0087.tlg014 | Aelius Herodianus | Εἰς τὸ περὶ γενῶν Ἀπολλωνίου ὑπόμνημα | grc | 4 | No | No | 0 | 0 |
| heb0001.heb010 | Hebrew Bible | Isaias | eng |  | Yes | Yes | 1 | 1 |
| tlg0086.tlg034 | Aristotle |  |  |  | No | No | 0 | 0 |
| tlg0527.tlg030 | Septuaginta | Ecclesiastes | grc |  | No | No | 0 | 0 |
| tlg0643.opp001 | Anonymus Londinensis | Preface to Anonymi Londinensis ex Aristotelis iatricis Menoniis et aliis medicis eclogae | lat |  | No | No | 0 | 0 |
| tlg0643.opp002 | Anonymus Londinensis | Epimetrum to Anonymi Londinensis ex Aristotelis iatricis Menoniis et aliis medicis eclogae | lat |  | No | No | 0 | 0 |
| tlg1286.tlg019 | Hermetica | Asclepius (verba Graeca solum) | grc |  | No | No | 0 | 0 |
| tlg1413.tlg001 | Heraclitus Paradoxographus | On Unbelievable Stories | eng |  | Yes | Yes | 1 | 1 |
| tlg2001.tlg043 | Themistius | In Libros Aristotelis De Caelo Paraphrasis | grc |  | No | No | 0 | 0 |
| tlg2001.tlg044 | Themistius | In Aristotelis Metaphysicorum | grc |  | No | No | 0 | 0 |
| tlg2042.tlg028 | Origen | Commentariorum Series In Evangelium Matthaei (Mt. 22.34-27.63) | grc |  | No | No | 0 | 0 |
| tlg2959.tlg003 | Methodius | De Resurrectione | grc |  | No | No | 0 | 0 |
| tlg2959.tlg004 | Methodius | De Lepra Ad Sistelium | grc |  | No | No | 0 | 0 |
| tlg2959.tlg011 | Methodius | In Genesim (In Catenis) | grc |  | No | No | 0 | 0 |
| tlg2959.tlg012 | Methodius | Sermo De Simeone Et Anna [Sp.] | grc |  | No | No | 0 | 0 |

## PTA (pta_data)

| Work ID | Author | Title | Language | Greek file size (KB) | English at local HEAD | English at remote HEAD | English files at local HEAD | English files at remote HEAD |
|---------|--------|-------|----------|----------------------|-----------------------|------------------------|-----------------------------|------------------------------|
| pta0004.pta001 | Theodoret of Cyrrhus | Interpretatio in Danielem | grc | 6,005 | No | No | 0 | 0 |
| pta0003.pta020 | Eusebius of Caesarea | Commentarii in Psalmos | grc | 4,009 | No | No | 0 | 0 |
| pta0005.pta001 | Cyrill of Alexandria | De adoratione et cultu in spiritu et ueritate | grc | 2,878 | No | No | 0 | 0 |
| pta0003.pta017 | Eusebius of Caesarea | Commentarius in Isaiam | grc | 2,538 | No | No | 0 | 0 |
| pta0005.pta002 | Cyrill of Alexandria | Glaphyra in Pentateuchum | grc | 1,880 | No | No | 0 | 0 |
| pta0012.pta001 | Sozomen | Historia ecclesiastica | grc | 1,725 | No | No | 0 | 0 |
| pta0022.pta001 | Athanasius of Alexandria | Contra gentes | grc | 1,347 | No | No | 0 | 0 |
| pta9999.pta065 | Bible | Evangelium secundum Lucam | grc | 1,308 | No | No | 0 | 0 |
| pta9999.pta067 | Bible | Acta apostolorum | grc | 1,218 | No | No | 0 | 0 |
| pta9999.pta063 | Bible | Evangelium secundum Matthaeum | grc | 1,171 | No | No | 0 | 0 |
| pta9999.pta066 | Bible | Evangelium secundum Ioannem | grc | 996 | No | No | 0 | 0 |
| pta0004.pta003 | Theodoret of Cyrrhus | Historia ecclesiastica | grc | 978 | No | No | 0 | 0 |
| pta0006.pta001 | Hesychius of Jerusalem | Commentarius magnus in Psalmos | grc | 969 | No | No | 0 | 0 |
| pta9999.pta031 | Bible | Psalmi | grc | 876 | No | No | 0 | 0 |
| pta9999.pta064 | Bible | Evangelium secundum Marcum | grc | 838 | No | No | 0 | 0 |
| pta0037.pta001 | Hippolytus of Rome | Commentarii in Danielem | grc | 810 | No | No | 0 | 0 |
| pta0036.pta001 | Anonymus of Cyzicus | Historia ecclesiastica | grc | 776 | No | No | 0 | 0 |
| pta0003.pta009 | Eusebius of Caesarea | De ecclesiastica theologia | grc | 699 | No | No | 0 | 0 |
| pta9999.pta001 | Bible | Genesis | grc | 671 | No | No | 0 | 0 |
| pta0001.pta072 | Severian of Gabala | Fragmenta in epistulas Pauli | grc | 628 | No | No | 0 | 0 |
| pta9999.pta053 | Bible | Jeremias | grc | 615 | No | No | 0 | 0 |
| pta9999.pta059 | Bible | Ezechiel | grc | 608 | No | No | 0 | 0 |
| pta9999.pta089 | Bible | Apocalypsis Ioannis | grc | 605 | No | No | 0 | 0 |
| pta0001.pta026 | Severian of Gabala | In illud: in principium erat verbum | grc | 596 | No | No | 0 | 0 |
| pta9999.pta052 | Bible | Isaias | grc | 584 | No | No | 0 | 0 |
| pta0002.pta161 |  | In epistulam ad Colossenses homiliae 1-12 | grc | 566 | No | No | 0 | 0 |
| pta9999.pta004 | Bible | Numeri | grc | 554 | No | No | 0 | 0 |
| pta9999.pta002 | Bible | Exodus | grc | 528 | No | No | 0 | 0 |
| pta9999.pta038 | Bible | Siracides | grc | 493 | No | No | 0 | 0 |
| pta0022.pta002 | Athanasius of Alexandria | De incarnatione | grc | 493 | No | No | 0 | 0 |
| pta0038.pta001 | Hermas | Pastor | grc | 489 | No | No | 0 | 0 |
| pta0007.pta008 | Origen | De oratione | grc | 488 | No | No | 0 | 0 |
| pta9999.pta005 | Bible | Deuteronomium | grc | 468 | No | No | 0 | 0 |
| pta9999.pta069 | Bible | Epistula Pauli ad Corinthios I | grc | 464 | No | No | 0 | 0 |
| pta9999.pta068 | Bible | Epistula Pauli ad Romanos | grc | 445 | No | No | 0 | 0 |
| pta9999.pta014 | Bible | Paralipomenon II | grc | 437 | No | No | 0 | 0 |
| pta9999.pta011 | Bible | Regnorum III | grc | 421 | No | No | 0 | 0 |
| pta0022.pta003 | Athanasius of Alexandria | De decretis Nicaenae synodi | grc | 420 | No | No | 0 | 0 |
| pta9999.pta023 | Bible | Machabaeorum I | grc | 413 | No | No | 0 | 0 |
| pta9999.pta009 | Bible | Regnorum I | grc | 403 | No | No | 0 | 0 |
| pta9999.pta003 | Bible | Leviticus | grc | 401 | No | No | 0 | 0 |
| pta9999.pta012 | Bible | Regnorum IV | grc | 382 | No | No | 0 | 0 |
| pta9999.pta013 | Bible | Paralipomenon I | grc | 370 | No | No | 0 | 0 |
| pta0003.pta007 | Eusebius of Caesarea | Contra Marcellum | grc | 367 | No | No | 0 | 0 |
| pta9999.pta010 | Bible | Regnorum II | grc | 361 | No | No | 0 | 0 |
| pta9999.pta036 | Bible | Job | grc | 360 | No | No | 0 | 0 |
| pta9999.pta006 | Bible | Josue | grc | 341 | No | No | 0 | 0 |
| pta9999.pta007 | Bible | Judices | grc | 326 | No | No | 0 | 0 |
| pta9999.pta033 | Bible | Proverbia | grc | 324 | No | No | 0 | 0 |
| pta9999.pta081 | Bible | Epistula Pauli ad Hebraeos | grc | 319 | No | No | 0 | 0 |
| pta9999.pta017 | Bible | Esdrae II | grc | 299 | No | No | 0 | 0 |
| pta9999.pta070 | Bible | Epistula Pauli ad Corinthios II | grc | 295 | No | No | 0 | 0 |
| pta9999.pta024 | Bible | Machabaeorum II | grc | 280 | No | No | 0 | 0 |
| pta9999.pta061 | Bible | Daniel | grc | 228 | No | No | 0 | 0 |
| pta0099.pta074 | Catenae | Catena in epistulam ad Colossenses | grc | 226 | No | No | 0 | 0 |
| pta0001.pta001 | Severian of Gabala | De fide et lege naturae | grc | 223 | No | No | 0 | 0 |
| pta0041.pta001 | Anonymus (Author of Vita Cononis) | Vita sancti Cononis Bidanae | grc | 221 | No | No | 0 | 0 |
| pta0001.pta025 | Severian of Gabala | De sigillis sermo | grc | 215 | No | No | 0 | 0 |
| pta0007.pta007 | Origen | Exhortatio ad martyrium | grc | 212 | No | No | 0 | 0 |
| pta9999.pta016 | Bible | Esdrae I | grc | 207 | No | No | 0 | 0 |
| pta0023.pta001 | Marcellus of Ancyra | Fragmenta | grc | 205 | No | No | 0 | 0 |
| pta9999.pta026 | Bible | Machabaeorum IV | grc | 201 | No | No | 0 | 0 |
| pta0001.pta028 | Severian of Gabala | In theophaniam | grc | 196 | Yes | Yes | 1 | 1 |
| pta9999.pta021 | Bible | Judith | grc | 194 | No | No | 0 | 0 |
| pta9999.pta037 | Bible | Sapientia Salomonis | grc | 181 | No | No | 0 | 0 |
| pta0001.pta008 | Severian of Gabala | Homilia de legislatore | grc | 180 | No | No | 0 | 0 |
| pta0022.pta010 | Athanasius of Alexandria | Apologia ad Constantium | grc | 172 | No | No | 0 | 0 |
| pta9999.pta072 | Bible | Epistula Pauli ad Ephesios | grc | 167 | No | No | 0 | 0 |
| pta0022.pta004 | Athanasius of Alexandria | De sententia Dionysii | grc | 163 | No | No | 0 | 0 |
| pta9999.pta071 | Bible | Epistula Pauli ad Galatas | grc | 160 | No | No | 0 | 0 |
| pta0001.pta003 | Severian of Gabala | In ascensionem domini nostri Iesu Christi et in principium Actorum | grc | 160 | No | No | 0 | 0 |
| pta0001.pta042 | Severian of Gabala | In illud: Genimina viperarum | grc | 158 | No | No | 0 | 0 |
| pta0003.pta018 | Eusebius of Caesarea | Hypomnema de Psalmis | grc | 150 | No | No | 0 | 0 |
| pta9999.pta022 | Bible | Tobias | grc | 149 | No | No | 0 | 0 |
| pta0001.pta011 | Severian of Gabala | De serpente homilia | grc | 148 | No | No | 0 | 0 |
| pta0039.pta001 | Anonymus (Pseudo-John Chrysostom) | Homilia de dominica die | grc | 145 | Yes | Yes | 1 | 1 |
| pta0001.pta004 | Severian of Gabala | De spiritu sancto | grc | 142 | No | No | 0 | 0 |
| pta0001.pta020 | Severian of Gabala | In incarnationem domini | grc | 141 | No | No | 0 | 0 |
| pta9999.pta085 | Bible | Epistula Ioannis I | grc | 141 | No | No | 0 | 0 |
| pta9999.pta020 | Bible | Esther | grc | 135 | No | No | 0 | 0 |
| pta9999.pta082 | Bible | Epistula Iacobi | grc | 134 | No | No | 0 | 0 |
| pta0001.pta009 | Severian of Gabala | In illud: In qua potestate haec facis | grc | 130 | No | No | 0 | 0 |
| pta9999.pta083 | Bible | Epistula Petri I | grc | 129 | No | No | 0 | 0 |
| pta0001.pta062 | Severian of Gabala | In cosmogoniam homilia 6 | grc | 129 | No | No | 0 | 0 |
| pta0001.pta036 | Severian of Gabala | In Noe et filios eius, de cherubim et in propthetam Oseam | grc | 127 | No | No | 0 | 0 |
| pta9999.pta025 | Bible | Machabaeorum III | grc | 127 | No | No | 0 | 0 |
| pta9999.pta039 | Bible | Psalmi Salomonis | grc | 126 | No | No | 0 | 0 |
| pta0001.pta018 | Severian of Gabala | In Chananaeam et Pharaonem | grc | 121 | No | No | 0 | 0 |
| pta0001.pta060 | Severian of Gabala | In cosmogoniam homilia 4 | grc | 121 | No | No | 0 | 0 |
| pta0001.pta050 | Severian of Gabala | De caeco nato | grc | 120 | No | No | 0 | 0 |
| pta9999.pta077 | Bible | Epistula Pauli ad Timotheum I | grc | 120 | No | No | 0 | 0 |
| pta0001.pta031 | Severian of Gabala | In illud: Pater, transeat a me calix iste | grc | 119 | No | No | 0 | 0 |
| pta9999.pta074 | Bible | Epistula Pauli ad Colossenses | grc | 119 | No | No | 0 | 0 |
| pta9999.pta073 | Bible | Epistula Pauli ad Philippenses | grc | 117 | No | No | 0 | 0 |
| pta0001.pta061 | Severian of Gabala | In cosmogoniam homilia 5 | grc | 116 | No | No | 0 | 0 |
| pta9999.pta032 | Bible | Odae | grc | 116 | No | No | 0 | 0 |
| pta9999.pta050 | Bible | Zacharias | grc | 114 | No | No | 0 | 0 |
| pta0001.pta014 | Severian of Gabala | In illud: Pone manum tuam | grc | 113 | No | No | 0 | 0 |
| pta9999.pta034 | Bible | Ecclesiastes | grc | 111 | No | No | 0 | 0 |
| pta0001.pta002 | Severian of Gabala | De paenitentia et compunctione | grc | 111 | No | No | 0 | 0 |
| pta0001.pta023 | Severian of Gabala | Contra Iudaeos in serpentem aeneum | grc | 110 | No | No | 0 | 0 |
| pta0001.pta010 | Severian of Gabala | Quomodo animam acceperit Adamus | grc | 110 | No | No | 0 | 0 |
| pta0001.pta019 | Severian of Gabala | In dictum apostoli: Non quod volo facio | grc | 109 | No | No | 0 | 0 |
| pta9999.pta075 | Bible | Epistula Pauli ad Thessalonicenses I | grc | 108 | No | No | 0 | 0 |
| pta0001.pta037 | Severian of Gabala | In Iudaeos et Graecos | grc | 107 | No | No | 0 | 0 |
| pta0040.pta001 | Anonymus (Pseudo-John Chrysostom / Pseudo-Basil of Caesarea) | Homilia de sancta dominica | grc | 106 | Yes | Yes | 1 | 1 |
| pta0001.pta006 | Severian of Gabala | In psalmum 96 | grc | 106 | No | No | 0 | 0 |
| pta0001.pta034 | Severian of Gabala | De centurione et contra Manichaeos et Apolinaristas | grc | 105 | No | No | 0 | 0 |
| pta0001.pta040 | Severian of Gabala | De caeco et Zacchaeo | grc | 103 | No | No | 0 | 0 |
| pta9999.pta040 | Bible | Osee | grc | 99 | No | No | 0 | 0 |
| pta0001.pta017 | Severian of Gabala | In illud: Quomodo scit litteras | grc | 98 | No | No | 0 | 0 |
| pta0001.pta029 | Severian of Gabala | In pretiosam et vivificam crucem | grc | 97 | No | No | 0 | 0 |
| pta9999.pta078 | Bible | Epistula Pauli ad Timotheum II | grc | 97 | No | No | 0 | 0 |
| pta0001.pta041 | Severian of Gabala | In illud: Quando ipsi subiciet omnia | grc | 96 | No | No | 0 | 0 |
| pta0001.pta005 | Severian of Gabala | De Christo pastore et ove | grc | 92 | No | No | 0 | 0 |
| pta0001.pta007 | Severian of Gabala | In psalmum 95 | grc | 89 | No | No | 0 | 0 |
| pta9999.pta084 | Bible | Epistula Petri II | grc | 88 | No | No | 0 | 0 |
| pta0001.pta024 | Severian of Gabala | De sacrificiis Caini | grc | 87 | No | No | 0 | 0 |
| pta0022.pta014 | Athanasius of Alexandria | Epistula ad Afros | grc | 86 | No | No | 0 | 0 |
| pta0001.pta059 | Severian of Gabala | In cosmogoniam homilia 3 | grc | 85 | No | No | 0 | 0 |
| pta0001.pta016 | Severian of Gabala | In filium prodigum | grc | 85 | No | No | 0 | 0 |
| pta9999.pta041 | Bible | Amos | grc | 80 | No | No | 0 | 0 |
| pta0001.pta057 | Severian of Gabala | In cosmogoniam homilia 1 | grc | 77 | No | No | 0 | 0 |
| pta0001.pta048 | Severian of Gabala | In Iob sermo 4 | grc | 77 | No | No | 0 | 0 |
| pta0001.pta047 | Severian of Gabala | In Iob sermo 3 | grc | 76 | No | No | 0 | 0 |
| pta0001.pta058 | Severian of Gabala | In cosmogoniam homilia 2 | grc | 75 | No | No | 0 | 0 |
| pta0001.pta038 | Severian of Gabala | In illud: Secundum imaginem et similitudinem | grc | 74 | No | No | 0 | 0 |
| pta0001.pta030 | Severian of Gabala | Homilia de pace | grc | 73 | No | No | 0 | 0 |
| pta0001.pta051 | Severian of Gabala | Encomium in sanctos martyres | grc | 71 | No | No | 0 | 0 |
| pta9999.pta054 | Bible | Baruch | grc | 70 | No | No | 0 | 0 |
| pta9999.pta055 | Bible | Threni seu Lamentationes | grc | 70 | No | No | 0 | 0 |
| pta0029.pta002 | Ps.-Athanasius of Alexandria | De sabbatis et circumcisione | grc | 69 | No | No | 0 | 0 |
| pta9999.pta076 | Bible | Epistula Pauli ad Thessalonicenses II | grc | 68 | No | No | 0 | 0 |
| pta0022.pta015 | Athanasius of Alexandria | Tomus ad Antiochenos | grc | 66 | No | No | 0 | 0 |
| pta0001.pta053 | Severian of Gabala | In accensionem domini | grc | 65 | No | No | 0 | 0 |
| pta0001.pta055 | Severian of Gabala | Oratio de exaltatione Crucis | grc | 63 | No | No | 0 | 0 |
| pta0001.pta012 | Severian of Gabala | Oratio in dedicationem pretiosae et uiuificae crucis | grc | 63 | No | No | 0 | 0 |
| pta9999.pta042 | Bible | Michaeas | grc | 62 | No | No | 0 | 0 |
| pta0001.pta021 | Severian of Gabala | In proditionem servatoris | grc | 62 | No | No | 0 | 0 |
| pta0001.pta027 | Severian of Gabala | In sanctam pentecosten | grc | 62 | No | No | 0 | 0 |
| pta9999.pta079 | Bible | Epistula Pauli ad Titum | grc | 62 | No | No | 0 | 0 |
| pta9999.pta035 | Bible | Canticum | grc | 60 | No | No | 0 | 0 |
| pta0001.pta049 | Severian of Gabala | De tribus pueris sermo | grc | 60 | No | No | 0 | 0 |
| pta0001.pta022 | Severian of Gabala | De fide | grc | 59 | No | No | 0 | 0 |
| pta0007.pta010 | Origen | Catholica in Psalmos | grc | 59 | No | No | 0 | 0 |
| pta0001.pta056 | Severian of Gabala | In Temptationem Domini Nostri Iesu Christi | grc | 57 | No | No | 0 | 0 |
| pta0001.pta035 | Severian of Gabala | Homilia in caecum natum | grc | 56 | No | No | 0 | 0 |
| pta0001.pta052 | Severian of Gabala | In postremum iudicium | grc | 55 | No | No | 0 | 0 |
| pta0022.pta013 | Athanasius of Alexandria | Epistula ad Dracontium | grc | 54 | No | No | 0 | 0 |
| pta9999.pta008 | Bible | Ruth | grc | 53 | No | No | 0 | 0 |
| pta0013.pta003 | Amphilochius of Iconium | Epistula synodalis | grc | 51 | No | No | 0 | 0 |
| pta0001.pta043 | Severian of Gabala | Homilia de Noe et de arca | grc | 48 | No | No | 0 | 0 |
| pta9999.pta088 | Bible | Epistula Iuda | grc | 47 | No | No | 0 | 0 |
| pta0003.pta019 | Eusebius of Caesarea | Prologi varii | grc | 46 | No | No | 0 | 0 |
| pta9999.pta043 | Bible | Joel | grc | 46 | No | No | 0 | 0 |
| pta0001.pta046 | Severian of Gabala | In Iob sermo 2 | grc | 45 | No | No | 0 | 0 |
| pta0001.pta045 | Severian of Gabala | In Iob sermo 1 | grc | 45 | No | No | 0 | 0 |
| pta0001.pta013 | Severian of Gabala | In Genesim sermo 2 | grc | 44 | No | No | 0 | 0 |
| pta0007.pta011 | Origen | Prologi varii in Psalmos | grc | 43 | No | No | 0 | 0 |
| pta9999.pta051 | Bible | Malachias | grc | 41 | No | No | 0 | 0 |
| pta0001.pta054 | Severian of Gabala | De cruce et latrone | grc | 41 | No | No | 0 | 0 |
| pta9999.pta080 | Bible | Epistula Pauli ad Philemonem | grc | 41 | No | No | 0 | 0 |
| pta0001.pta044 | Severian of Gabala | In Genesim sermo 1 | grc | 41 | No | No | 0 | 0 |
| pta9999.pta056 | Bible | Epistula Jeremiae | grc | 40 | No | No | 0 | 0 |
| pta0001.pta015 | Severian of Gabala | In meretricem et pharisaeum | grc | 40 | No | No | 0 | 0 |
| pta0030.pta016 | Eusebius (“Alexandrinus”) | De die dominica | grc | 39 | Yes | Yes | 1 | 1 |
| pta0001.pta032 | Severian of Gabala | Homilia de lotione pedum | grc | 39 | No | No | 0 | 0 |
| pta9999.pta048 | Bible | Sophonias | grc | 38 | No | No | 0 | 0 |
| pta0100.pta002 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 2: Briefe des Alexander von Alexandrien | grc | 38 | No | No | 0 | 0 |
| pta9999.pta047 | Bible | Habacuc | grc | 37 | No | No | 0 | 0 |
| pta9999.pta060 | Bible | Susanna | grc | 37 | No | No | 0 | 0 |
| pta9999.pta086 | Bible | Epistula Ioannis II | grc | 35 | No | No | 0 | 0 |
| pta9999.pta045 | Bible | Jonas | grc | 34 | No | No | 0 | 0 |
| pta9999.pta046 | Bible | Nahum | grc | 34 | No | No | 0 | 0 |
| pta9999.pta087 | Bible | Epistula Ioannis III | grc | 33 | No | No | 0 | 0 |
| pta9999.pta049 | Bible | Aggaeus | grc | 31 | No | No | 0 | 0 |
| pta0022.pta016 | Athanasius of Alexandria | Epistula ad Jovianum | grc | 31 | No | No | 0 | 0 |
| pta9999.pta062 | Bible | Bel et Draco | grc | 30 | No | No | 0 | 0 |
| pta0039.pta002 | Anonymus (Pseudo-John Chrysostom) | In paralyticum | grc | 30 | No | No | 0 | 0 |
| pta0022.pta017 | Athanasius of Alexandria | Petitiones Arianorum | grc | 30 | No | No | 0 | 0 |
| pta0039.pta003 | Anonymus (Pseudo-John Chrysostom) | In paralyticum | grc | 27 | No | No | 0 | 0 |
| pta0001.pta033 | Severian of Gabala | Homilia de quinque aetatibus mundi | grc | 23 | No | No | 0 | 0 |
| pta9999.pta044 | Bible | Abdias | grc | 22 | No | No | 0 | 0 |
| pta0022.pta012 | Athanasius of Alexandria | Epistula ad Palladium | grc | 19 | No | No | 0 | 0 |
| pta0022.pta011 | Athanasius of Alexandria | Epistula ad Ioannem et Antiochum | grc | 18 | No | No | 0 | 0 |
| pta0100.pta004 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 4: Brief des Eusebius von Nikomedien an Paulinus von Tyrus | grc | 17 | No | No | 0 | 0 |
| pta0100.pta001 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 1: Theologische Erklärung alexandrinischer Kleriker an Alexander von Alexandrien | grc | 17 | No | No | 0 | 0 |
| pta0100.pta010 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 10: Fragmente eines Briefes des Eusebius von Caesarea an Euphration von Balaneae | grc | 15 | No | No | 0 | 0 |
| pta0100.pta009 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 9: Fragment eines Briefes des Eusebius von Caesarea an Alexander von Alexandrien | grc | 15 | No | No | 0 | 0 |
| pta0100.pta005 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 5: Referate eines | grc | 13 | No | No | 0 | 0 |
| pta0100.pta008 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 8: Regeste eines Briefes | grc | 13 | No | No | 0 | 0 |
| pta0100.pta006 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 6: Fragment eines Briefes des Presbyters Georgius an Alexander von Alexandrien | grc | 12 | No | No | 0 | 0 |
| pta0100.pta007 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 7: Fragment eines Briefes des Presbyters Georgius an die »Arianer« in Alexandrien | grc | 11 | No | No | 0 | 0 |
| pta0100.pta003 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 3: Regest eines Rundbriefes einer Synode in Bithynien | grc | 11 | No | No | 0 | 0 |
| pta0001.pta063 | Severian of Gabala | De incarnatione |  |  | No | No | 0 | 0 |
| pta0001.pta064 | Severian of Gabala | De dogmate baptismoque | xcl |  | No | No | 0 | 0 |
| pta0001.pta065 | Severian of Gabala | De apostolis | xcl |  | No | No | 0 | 0 |
| pta0001.pta066 | Severian of Gabala | De pascha, deque catharis | xcl |  | No | No | 0 | 0 |
| pta0001.pta067 | Severian of Gabala | In illud: Libri aperti sunt | xcl |  | No | No | 0 | 0 |
| pta0001.pta068 | Severian of Gabala | In sanctum martyrem Acacium | xcl |  | No | No | 0 | 0 |
| pta0001.pta069 | Severian of Gabala | De aduentu domini super pullum | xcl |  | No | No | 0 | 0 |
| pta0001.pta073 | Severian of Gabala | Homilia de nativitate |  |  | No | No | 0 | 0 |
| pta0200.pta001 | John of Ephesus | Ecclesiastical History | syc |  | Yes | Yes | 2 | 2 |
| pta9999.pta015 | Bible | Prayer of Manasseh B | syc |  | No | No | 0 | 0 |
| pta9999.pta018 | Bible | Esdras 3 | syc |  | No | No | 0 | 0 |
| pta9999.pta019 | Bible | Esdras 4 | syc |  | No | No | 0 | 0 |
| pta9999.pta057 | Bible | Letter of Baruch A | syc |  | No | No | 0 | 0 |
| pta9999.pta058 | Bible | Apocalypse of Baruch | syc |  | No | No | 0 | 0 |

## OGA v0.2.0

| Work ID | Author | Title | Greek file size (KB) | English in bundled local snapshot | English in latest Zenodo release | English files in bundled local snapshot | English files in latest Zenodo release |
|---------|--------|-------|----------------------|-----------------------------------|----------------------------------|-----------------------------------------|----------------------------------------|
| tlg9010.tlg001 | Suda | Suidae lexicon | 17,296 | No | No | 0 | 0 |
| tlg5026.tlg001 | Scholia in Homerum | Scholia in Iliadem | 13,256 | No | No | 0 | 0 |
| tlg4013.tlg004 | Simplicius | In Aristotelis Physicorum Libros Commentaria | 6,316 | No | No | 0 | 0 |
| tlg0732.tlg004 | Alexander of Aphrodisias | In Aristotelis Metaphysica Commentaria | 5,623 | No | No | 0 | 0 |
| tlg0543.tlg001 | Polybius | Histories | 5,520 | No | No | 0 | 0 |
| tlg4090.tlg001 | Cyril of Alexandria | In XII Prophetas | 5,392 | No | No | 0 | 0 |
| tlg0526.tlg001 | Flavius Josephus | Jewish Antiquities | 5,023 | Yes | Yes | 1 | 1 |
| tlg3135.tlg001 | Joannes Zonaras | Epitome Historiarum | 4,937 | No | No | 0 | 0 |
| tlg0008.tlg001 | Athenaeus of Naucratis | Deipnosophistae | 4,913 | Yes | Yes | 1 | 1 |
| tlg4015.tlg009 | John Philoponus | In Aristotelis Physicorum Libros Commentaria | 4,738 | No | No | 0 | 0 |
| tlg0656.tlg001 | Dioscurides Pedianus | De materia medica | 4,425 | No | No | 0 | 0 |
| tlg0081.tlg001 | Dionysius of Halicarnassus | Antiquitates Romanae | 4,424 | No | No | 0 | 0 |
| tlg4013.tlg001 | Simplicius | In Aristotelis Quattuor Libros De Caelo Commentaria | 4,111 | No | No | 0 | 0 |
| tlg5023.tlg001 | Scholia in Euripidem | Scholia in Euripidem (scholia vetera) | 3,934 | No | No | 0 | 0 |
| tlg2021.tlg002 | Epiphanius | Panarion (Adversus Haereses) | 3,918 | No | No | 0 | 0 |
| tlg4029.tlg001 | Procopius | De Bellis | 3,784 | No | No | 0 | 0 |
| tlg0099.tlg001 | Strabo | Geography | 3,783 | Yes | Yes | 2 | 2 |
| tlg2045.tlg001 | Nonnus of Panopolis | Dionysiaca | 3,601 | No | No | 0 | 0 |
| tlg2018.tlg001 | Eusebius of Caesarea | Praeparatio Evangelica | 3,455 | No | No | 0 | 0 |
| tlg4031.tlg002 | Eustratius | In Aristotelis Ethica Nicomachea I Commentaria | 3,433 | No | No | 0 | 0 |
| tlg4015.tlg008 | John Philoponus | In Aristotelis Libros De Anima Commentaria | 3,298 | No | No | 0 | 0 |
| tlg2042.tlg005 | Origen | Commentarii In Evangelium Joannis | 3,203 | No | No | 0 | 0 |
| tlg0732.tlg006 | Alexander of Aphrodisias | In Aristotelis Topicorum Libros Octo Commentaria | 3,189 | No | No | 0 | 0 |
| tlg0385.tlg001 | Cassius Dio Cocceianus | Historia Romana | 3,178 | No | No | 0 | 0 |
| tlg0057.tlg017 | Galen | De usu partium corporis humani I-XI | 3,144 | No | No | 0 | 0 |
| tlg2000.tlg001 | Plotinus | Enneades | 3,072 | No | No | 0 | 0 |
| tlg0060.tlg001 | Diodorus Siculus | Historical Library | 3,067 | No | No | 0 | 0 |
| tlg0525.tlg001 | Pausanias | Description of Greece | 2,988 | Yes | Yes | 1 | 1 |
| tlg0016.tlg001 | Herodotus | Histories | 2,950 | Yes | Yes | 1 | 1 |
| tlg0363.tlg001 | Claudius Ptolemaeus | Syntaxis mathematica | 2,885 | No | No | 0 | 0 |
| pta0005.pta001 | Cyrill of Alexandria | De adoratione et cultu in spiritu et ueritate | 2,878 | No | No | 0 | 0 |
| tlg0003.tlg001 | Thucydides | History of the Peloponnesian War | 2,841 | Yes | Yes | 4 | 4 |
| tlg5026.tlg007 | Scholia in Homerum | Scholia in Odysseam | 2,788 | No | No | 0 | 0 |
| tlg2371.tlg001 | Chronicon Paschale | Chronicon Paschale | 2,733 | No | No | 0 | 0 |
| tlg0612.tlg001 | Dio Chrysostom | Orationes | 2,606 | No | No | 0 | 0 |
| tlg0057.tlg066 | Galen | De methodo medendi | 2,568 | No | No | 0 | 0 |
| pta0003.pta017 | Eusebius of Caesarea | Commentarius in Isaiam | 2,538 | No | No | 0 | 0 |
| tlg2200.tlg001 | Libanius | Epistulae | 2,527 | No | No | 0 | 0 |
| tlg4013.tlg003 | Simplicius | In Aristotelis Categorias Commentarium | 2,524 | No | No | 0 | 0 |
| tlg4015.tlg002 | John Philoponus | In Aristotelis Analytica Priora Commentaria | 2,496 | No | No | 0 | 0 |
| tlg0732.tlg005 | Alexander of Aphrodisias | In Aristotelis Analyticorum Priorum Librum I Commentarium | 2,462 | No | No | 0 | 0 |
| tlg0082.tlg004 | Apollonius Dyscolus | De constructione | 2,449 | No | No | 0 | 0 |
| tlg0544.tlg002 | Sextus Empiricus | Adversus Mathematicos | 2,449 | No | No | 0 | 0 |
| tlg4018.tlg001 | Asclepius | In Aristotelis Metaphysicorum Libros A-Z Commentaria | 2,432 | No | No | 0 | 0 |
| tlg0057.tlg076 | Galen | De compositione medicamentorum secundum locos libri X | 2,422 | No | No | 0 | 0 |
| tlg2703.tlg001 | Anna Comnena | Alexias | 2,420 | No | No | 0 | 0 |
| tlg4036.tlg001 | Proclus | In Platonis Rem Publicam Commentarii | 2,413 | No | No | 0 | 0 |
| tlg2018.tlg005 | Eusebius of Caesarea | Demonstratio Evangelica | 2,318 | No | No | 0 | 0 |
| tlg0057.tlg075 | Galen | De simplicium medicamentorum temperamentis ac facultatibus I-VI | 2,308 | No | No | 0 | 0 |
| tlg4015.tlg004 | John Philoponus | In Aristotelis Analytica Posteriora Commentaria | 2,243 | No | No | 0 | 0 |
| tlg2042.tlg001 | Origen | Contra Celsum | 2,196 | No | No | 0 | 0 |
| tlg2048.tlg001 | Sozomenus | Historia Ecclesiastica | 2,182 | No | No | 0 | 0 |
| tlg0057.tlg089 | Galen | In Hippocratis Epidemiarum I | 2,182 | No | No | 0 | 0 |
| tlg0526.tlg004 | Flavius Josephus | The Jewish War | 2,161 | Yes | Yes | 1 | 1 |
| tlg2040.tlg004 | Basil, Saint, Bishop of Caesarea | Epistulae | 2,090 | No | No | 0 | 0 |
| tlg1764.tlg001 | Vettius Valens | Anthologiarum libri | 2,065 | No | No | 0 | 0 |
| tlg0012.tlg001 | Homer | Iliad | 2,060 | Yes | Yes | 2 | 2 |
| tlg5037.tlg004 | Scholia in Sophoclem | Scholia in Sophoclem (scholia vetera) | 2,010 | No | No | 0 | 0 |
| tlg4102.tlg038 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Hebraeos (E Cod. Paris. Coislin. 204) | 1,996 | No | No | 0 | 0 |
| tlg1799.tlg001 | Euclid | Elementa | 1,957 | No | No | 0 | 0 |
| tlg5023.tlg016 | Scholia in Euripidem | Scholia in Euripidis Phoenissas (scholia vetera et scholia recentiora Thomae Magistri, Triclinii, Moschopuli et anonyma) | 1,938 | No | No | 0 | 0 |
| pta0005.pta002 | Cyrill of Alexandria | Glaphyra in Pentateuchum | 1,880 | No | No | 0 | 0 |
| tlg2034.tlg014 | Porphyrius | Quaestionum Homericanum ad Iliadem pertinentium reliquiae | 1,870 | No | No | 0 | 0 |
| tlg5023.tlg015 | Scholia in Euripidem | Scholia in Euripidis Orestem (scholia vetera et scholia recentiora Thomae Magistri, Triclinii, Moschopuli et anonyma) | 1,810 | No | No | 0 | 0 |
| tlg0087.tlg001 | Aelius Herodianus | De prosodia catholica | 1,787 | No | No | 0 | 0 |
| tlg4013.tlg005 | Simplicius | In Aristotelis Libros De Anima Commentaria [Sp.?] (fort. auctore Prisciano Lydo) | 1,786 | No | No | 0 | 0 |
| tlg4016.tlg003 | Ammonius | In Aristotelis Librum De Interpretatione Commentarius | 1,780 | No | No | 0 | 0 |
| tlg0057.tlg077 | Galen | De compositione medicamentorum per genera | 1,737 | No | No | 0 | 0 |
| pta0012.pta001 | Sozomen | Historia ecclesiastica | 1,725 | No | No | 0 | 0 |
| tlg5023.tlg014 | Scholia in Euripidem | Scholia in Euripidis Hecubam (scholia vetera et scholia recentiora Thomae Magistri, Triclinii, Moschopuli et anonyma) | 1,710 | No | No | 0 | 0 |
| tlg5034.tlg001a | Scholia in Pindarum | Scholia in Pindarum Olympian Odes | 1,694 | No | No | 0 | 0 |
| tlg2057.tlg002 | Socrates Scholasticus | Ecclesiastical history_Historica Ecclesiastica | 1,690 | No | No | 0 | 0 |
| tlg0004.tlg001 | Diogenes Laertius | Vitae philosophorum | 1,660 | Yes | Yes | 1 | 1 |
| tlg0563.tlg001 | Maximus of Tyre | Dialexeis | 1,656 | No | No | 0 | 0 |
| tlg4019.tlg003 | Olympiodorus | In Aristotelis Meteora Commentaria | 1,651 | No | No | 0 | 0 |
| tlg4015.tlg006 | John Philoponus | In Aristotelis Libros De Generatione Et Corruptione Commentaria | 1,649 | No | No | 0 | 0 |
| tlg0057.tlg092 | Galen | In Hippocratis Aphorismos Commentarii VII | 1,647 | No | No | 0 | 0 |
| tlg4102.tlg008 | Catenae (Novum Testamentum) | Catena In Acta (Catena Andreae) (e cod. Oxon. coll. nov. 58) | 1,606 | No | No | 0 | 0 |
| tlg1264.tlg001 | Chrysippus | Fragmenta Logica et Physica | 1,585 | No | No | 0 | 0 |
| tlg4102.tlg011 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Romanos (Typus Monacensis) (E Cod. Monac. gr. 412) | 1,565 | No | No | 0 | 0 |
| tlg0012.tlg002 | Homer | Odyssey | 1,560 | Yes | Yes | 2 | 2 |
| tlg0551.tlg017 | Appianus of Alexandria | Civil Wars | 1,557 | Yes | Yes | 1 | 1 |
| tlg2042.tlg030 | Origen | Commentarium In Evangelium Matthaei (Lib. 12-17) | 1,535 | No | No | 0 | 0 |
| tlg0057.tlg032 | Galen | De placitis Hippocratis et Platonis | 1,531 | No | No | 0 | 0 |
| tlg0059.tlg034 | Plato | Laws | 1,512 | Yes | Yes | 1 | 1 |
| tlg4033.tlg003 | Anonymi In Aristotelis Ethica Nicomachea | In Ethica Nicomachea Paraphrasis (Pseudepigraphum Olim A Constantino Palaeocappa confectum et olim sub auctore Heliodoro Prusensi vel Andronico Rhodio vel Olympiodoro) | 1,484 | No | No | 0 | 0 |
| tlg2046.tlg001 | Quintus Smyrnaeus | Fall of Troy | 1,479 | No | No | 0 | 0 |
| tlg2018.tlg002 | Eusebius of Caesarea | Historia Ecclesiastica | 1,454 | Yes | Yes | 1 | 1 |
| tlg0007.tlg112 | Plutarch | Quaestiones Convivales | 1,453 | Yes | Yes | 1 | 1 |
| tlg2115.tlg060 | Hippolytus | Refutatio Omnium Haeresium (= Philosophumena) | 1,435 | No | No | 0 | 0 |
| tlg4015.tlg007 | John Philoponus | In Libros De Generatione Animalium Commentaria | 1,410 | No | No | 0 | 0 |
| tlg0018.tlg024 | Philo Judaeus | De Specialibus Legibus (lib. i‑iv) | 1,392 | Yes | Yes | 1 | 1 |
| tlg4102.tlg012 | Catenae (Novum Testamentum) | Catena In Epistulam I Ad Corinthios (Typus Vaticanus) (e Cod. Paris. gr. 227) | 1,387 | No | No | 0 | 0 |
| tlg2042.tlg058 | Origen | Selecta in Psalmos [Dub.] | 1,384 | No | No | 0 | 0 |
| tlg0545.tlg001 | Aelian | De Natura Animalium | 1,368 | No | No | 0 | 0 |
| tlg2001.tlg039 | Themistius | In Aristotelis Physica Paraphrasis | 1,367 | No | No | 0 | 0 |
| pta0022.pta001 | Athanasius of Alexandria | Contra gentes | 1,347 | No | No | 0 | 0 |
| pta9999.pta065 | Bible | Evangelium secundum Lucam | 1,308 | No | No | 0 | 0 |
| tlg0059.tlg030 | Plato | Republic | 1,303 | Yes | Yes | 1 | 1 |
| tlg0057.tlg011 | Galen | De anatomicis administrationibus | 1,274 | No | No | 0 | 0 |
| tlg4026.tlg001 | Anonymi in Aristotelis Artem Rhetoricam | In Aristotelis artem rhetoricam commentarium | 1,269 | No | No | 0 | 0 |
| tlg0557.tlg001 | Epictetus | Discourses | 1,261 | Yes | Yes | 2 | 2 |
| tlg0732.tlg008 | Alexander of Aphrodisias | In Aristotelis Meteorologicorum Libros Commentaria | 1,257 | No | No | 0 | 0 |
| tlg0086.tlg014 | Aristotle | Historia animalium | 1,241 | No | No | 0 | 0 |
| tlg4102.tlgX02 | Catenae (Novum Testamentum) | Commentarius In Apocalypsin | 1,227 | No | No | 0 | 0 |
| tlg2001.tlg042 | Themistius | Quae Fertur In Aristotelis Analyticorum Priorum Librum I | 1,222 | No | No | 0 | 0 |
| tlg0644.tlg001 | Aristophanes of Byzantium | Historiae Animalium Epitome | 1,220 | No | No | 0 | 0 |
| tlg0616.tlg001 | Polyaenus Macedo | Strategemata | 1,220 | No | No | 0 | 0 |
| pta9999.pta067 | Bible | Acta apostolorum | 1,218 | No | No | 0 | 0 |
| tlg0087.tlg011 | Aelius Herodianus | Περὶ ὀρθογραφίας | 1,215 | No | No | 0 | 0 |
| tlg0615.tlg001 | Aspasius | In Ethica Nichomachea Commentaria | 1,199 | No | No | 0 | 0 |
| tlg4084.tlg001 | Zosimus | Historia Nova | 1,192 | No | No | 0 | 0 |
| tlg0074.tlg001 | Arrian | Ἀλεξάνδρου Ἀνάβασις | 1,176 | No | No | 0 | 0 |
| pta9999.pta063 | Bible | Evangelium secundum Matthaeum | 1,171 | No | No | 0 | 0 |
| tlg0057.tlg057 | Galen | De locis affectis | 1,155 | No | No | 0 | 0 |
| tlg0732.tlgX01 | Alexander of Aphrodisias | In Aristotelis Sophisticos Elenchos Commentarius [Sp.] | 1,142 | No | No | 0 | 0 |
| tlg4089.tlg003 | Theodoretus | Historia Ecclesiastica | 1,134 | No | No | 0 | 0 |
| tlg0032.tlg007 | Xenophon | Cyropaedia | 1,125 | Yes | Yes | 1 | 1 |
| tlg4015.tlg001 | John Philoponus | In Aristotelis Categorias Commentarium | 1,120 | No | No | 0 | 0 |
| tlg0057.tlg087 | Galen | In Hippocratis De victu acutorum | 1,119 | No | No | 0 | 0 |
| tlg0057.tlg036 | Galen | De sanitate tuenda | 1,098 | No | No | 0 | 0 |
| tlg0087.tlg009 | Aelius Herodianus | Περὶ παθῶν | 1,070 | No | No | 0 | 0 |
| tlg0638.tlg001 | Philostratus the Athenian | Life of Apollonius of Tyana | 1,068 | No | No | 0 | 0 |
| tlg4017.tlg001 | Syrianus | In Aristotelis Metaphysica Commentaria | 1,067 | No | No | 0 | 0 |
| tlg0001.tlg001 | Apollonius Rhodius | Argonautica | 1,042 | No | No | 0 | 0 |
| tlg4102.tlg001 | Catenae (Novum Testamentum) | Catena In Matthaeum (Catena Integra) (E Cod. Paris. Coislin. Gr. 23) | 1,041 | No | No | 0 | 0 |
| tlg0093.tlg001 | Theophrastus | Enquiry into Plants_Historia plantarum | 1,035 | No | No | 0 | 0 |
| tlg0086.tlg036 | Aristotle | Problemata | 1,003 | No | No | 0 | 0 |
| tlg0658.tlg001 | Heliodorus of Emesa | Aethiopica | 999 | No | No | 0 | 0 |
| tlg4016.tlg002 | Ammonius | In Aristotelis Categorias Commentarius | 996 | No | No | 0 | 0 |
| pta9999.pta066 | Bible | Evangelium secundum Ioannem | 996 | No | No | 0 | 0 |
| tlg0032.tlg001 | Xenophon | Hellenica | 986 | Yes | Yes | 1 | 1 |
| tlg4024.tlg001 | Agathias Scholasticus | Historiae | 986 | No | No | 0 | 0 |
| tlg0086.tlg025 | Aristotle | Metaphysics | 981 | Yes | Yes | 1 | 1 |
| pta0004.pta003 | Theodoret of Cyrrhus | Historia ecclesiastica | 978 | No | No | 0 | 0 |
| tlg4102.tlg005 | Catenae (Novum Testamentum) | Catena In Joannem (Catena Integra) (e codd. Paris. Coislin. 23 + Oxon. Bodl. Auct. T.1.4) | 971 | No | No | 0 | 0 |
| pta0006.pta001 | Hesychius of Jerusalem | Commentarius magnus in Psalmos | 969 | No | No | 0 | 0 |
| tlg4030.tlg001 | Sophonias | In Aristotelis Libros De Anima Paraphrasis | 961 | No | No | 0 | 0 |
| tlg0732.tlg007 | Alexander of Aphrodisias | In Librum De Sensu Commentarium | 950 | No | No | 0 | 0 |
| tlg2042.tlg019 | Origen | Philocalia | 948 | No | No | 0 | 0 |
| tlg1389.tlg001 | Harpocration | Lexicon in decem oratores Atticos | 941 | No | No | 0 | 0 |
| tlg2032.tlg001 | Pappus Alexandrinus | Synagoge | 936 | No | No | 0 | 0 |
| tlg1551.tlg001 | Oracula Sibyllina | Oracula | 934 | No | No | 0 | 0 |
| tlg2934.tlg066 | John of Damascus, Saint | Vita Barlaam et Joasaph | 934 | No | No | 0 | 0 |
| tlg4016.tlg001 | Ammonius | In Porphyrii Isagogen Sive Quinque Voces | 926 | No | No | 0 | 0 |
| tlg2733.tlg001 | Evagrius, Scholasticus | Historia Ecclesiastica | 921 | No | No | 0 | 0 |
| tlg2042.tlg079 | Origen | Commentarii in evangelium Joannis (lib. 19, 20, 28, 32) | 919 | No | No | 0 | 0 |
| tlg0086.tlg035 | Aristotle | Politics | 918 | Yes | Yes | 1 | 1 |
| tlg4015.tlg005 | John Philoponus | In Aristotelis Meteorologicorum Librum Primum Commentarium | 912 | No | No | 0 | 0 |
| tlg2768.tlg001 | Gelasius | Historia Ecclesiastica | 905 | No | No | 0 | 0 |
| tlg0093.tlg002 | Theophrastus | De causis plantarum_On the Causes of Plants | 903 | No | No | 0 | 0 |
| tlg1264.tlg002 | Chrysippus | Fragmenta Moralia | 902 | No | No | 0 | 0 |
| tlg5029.tlg001 | Scholia in Lucianum | Scholia in Lucianum | 898 | No | No | 0 | 0 |
| tlg0032.tlg006 | Xenophon | Anabasis | 886 | Yes | Yes | 1 | 1 |
| tlg1271.tlg006 | Clemens Romanus (Clement of Rome) | Homiliae [Sp.] | 883 | No | No | 0 | 0 |
| pta9999.pta031 | Bible | Psalmi | 880 | No | No | 0 | 0 |
| tlg0527.tlg027 | Septuaginta | Psalmi | 859 | Yes | Yes | 1 | 1 |
| tlg0553.tlg001 | Artemidorus | Ονειροκριτικά | 856 | No | No | 0 | 0 |
| tlg0555.tlg002 | Clement of Alexandria | Paedagogus | 841 | No | No | 0 | 0 |
| pta9999.pta064 | Bible | Evangelium secundum Marcum | 838 | No | No | 0 | 0 |
| tlg4020.tlg002 | Elias Neoplatonicus | Eliae (Olim Davidis) In Aristotelis Categorias Commentarium | 824 | No | No | 0 | 0 |
| tlg0732.tlg012 | Alexander of Aphrodisias | Quaestiones | 823 | No | No | 0 | 0 |
| tlg0732.tlg011 | Alexander of Aphrodisias | De anima libri mantissa | 820 | No | No | 0 | 0 |
| tlg0544.tlg001 | Sextus Empiricus | Pyrrhoniae Hypotyposes | 820 | Yes | Yes | 1 | 1 |
| pta0037.pta001 | Hippolytus of Rome | Commentarii in Danielem | 810 | No | No | 0 | 0 |
| tlg0627.tlg006 | Hippocrates | Epidemiarum | 806 | No | No | 0 | 0 |
| tlg0018.tlg022 | Philo Judaeus | De Vita Mosis (Lib. I-II) | 803 | Yes | Yes | 1 | 1 |
| tlg0565.tlg001 | Soranus | Gynaeciorum Libri IV | 800 | No | No | 0 | 0 |
| tlg4034.tlg002 | Michael of Ephesus | In Parva Naturalia Commentaria | 797 | No | No | 0 | 0 |
| tlg0086.tlg031 | Aristotle | Physica | 792 | No | No | 0 | 0 |
| tlg2042.tlg016 | Origen | Homiliae In Lucam | 788 | No | No | 0 | 0 |
| tlg0363.tlg007 | Claudius Ptolemaeus | Apotelesmatica (= Tetrabiblos) | 785 | No | No | 0 | 0 |
| pta0036.pta001 | Anonymus of Cyzicus | Historia ecclesiastica | 776 | No | No | 0 | 0 |
| tlg0645.tlg003 | Justin Martyr | Dialogue with Trypho | 769 | No | No | 0 | 0 |
| tlg0057.tlg095 | Galen | In Hippocratis De articulis | 759 | No | No | 0 | 0 |
| tlg2001.tlg040 | Themistius | In Aristotelis Libros De Anima Paraphrasis | 751 | No | No | 0 | 0 |
| tlg0086.tlg010 | Aristotle | Nicomachean Ethics | 748 | Yes | Yes | 1 | 1 |
| tlg2021.tlg001 | Epiphanius | Ancoratus | 740 | No | No | 0 | 0 |
| tlg2018.tlg020 | Eusebius of Caesarea | Vita Constantini | 736 | No | No | 0 | 0 |
| tlg0086.tlg001 | Aristotle | Analytica priora | 736 | No | No | 0 | 0 |
| tlg0057.tlg037 | Galen | De alimentorum facultatibus | 735 | No | No | 0 | 0 |
| tlg4102.tlg002 | Catenae (Novum Testamentum) | Catena In Marcum (Recensio ii) (E Codd. Oxon. Bodl. Laud. 33 + Paris. Coislin. 23 + Paris. gr. 178) | 733 | No | No | 0 | 0 |
| tlg4021.tlg002 | David the Invincible | In Porphyrii Isagogen Commentarium | 728 | No | No | 0 | 0 |
| tlg0057.tlg059 | Galen | De differentiis pulsuum | 724 | No | No | 0 | 0 |
| tlg5034.tlg001b | Scholia in Pindarum | Scholia in Pindarum Pythian Odes | 722 | No | No | 0 | 0 |
| tlg2018.tlg023 | Eusebius of Caesarea | Generalis elementaria introductio (= Eclogae propheticae) | 720 | No | No | 0 | 0 |
| tlg0087.tlg013 | Aelius Herodianus | Περὶ κλίσεως ὀνομάτων | 718 | No | No | 0 | 0 |
| tlg4089.tlg004 | Theodoretus | Historia Religiosa | 716 | No | No | 0 | 0 |
| tlg0527.tlg049 | Septuaginta | Jeremias | 715 | Yes | Yes | 1 | 1 |
| tlg0086.tlg038 | Aristotle | Rhetoric | 712 | Yes | Yes | 1 | 1 |
| tlg0057.tlg100 | Galen | In Hippocratis De fracturis | 711 | No | No | 0 | 0 |
| pta0003.pta009 | Eusebius of Caesarea | De ecclesiastica theologia | 699 | No | No | 0 | 0 |
| tlg0732.tlg010 | Alexander of Aphrodisias | De anima | 696 | No | No | 0 | 0 |
| tlg5023.tlg013 | Scholia in Euripidem | Scholia in Euripidis Hippolytum | 694 | No | No | 0 | 0 |
| tlg0057.tlg101 | Galen | In Hippocratis De officina medici | 689 | No | No | 0 | 0 |
| tlg0527.tlg048 | Septuaginta | Isaias | 689 | Yes | Yes | 5 | 5 |
| tlg0015.tlg001 | Herodian | Ab excessu divi Marci | 684 | No | No | 0 | 0 |
| tlg4102.tlg004 | Catenae (Novum Testamentum) | Catena In Lucam (Typus B) (e codd. Paris. Coislin. 23 + Oxon. Bodl. Misc. 182) | 679 | No | No | 0 | 0 |
| tlg2042.tlg021 | Origen | In Jeremiam (Homiliae 12-20) | 678 | No | No | 0 | 0 |
| tlg4019.tlg002 | Olympiodorus | In Categorias Commentarium | 674 | No | No | 0 | 0 |
| tlg0284.tlg046 | Aristides, Aelius | Orationes 46 | 672 | No | No | 0 | 0 |
| pta9999.pta001 | Bible | Genesis | 671 | No | No | 0 | 0 |
| tlg0532.tlg001 | Achilles Tatius | Leucippe and Clitophon | 662 | No | No | 0 | 0 |
| tlg0627.tlg036 | Hippocrates | De muliebribus | 655 | No | No | 0 | 0 |
| tlg4102.tlg010 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Romanos (Typus Vaticanus) (E Cod. Oxon. Bodl. Auct. E.2.20 [= Misc. 48]) | 648 | No | No | 0 | 0 |
| tlg0530.tlg029 | Pseudo-Galen | De remediis parabilibus | 643 | No | No | 0 | 0 |
| tlg0656.tlg002 | Dioscurides Pedianus | Euporista vel De simplicibus medicinis | 639 | No | No | 0 | 0 |
| tlg0592.tlg004 | Hermogenes | Περὶ ἰδεῶν λόγου | 638 | No | No | 0 | 0 |
| tlg2058.tlg001 | Philostorgius | Historia ecclesiastica (fragmenta ap. Photium) | 634 | No | No | 0 | 0 |
| tlg2959.tlg001 | Methodius | Symposium Sive Convivium Decem Virginum | 624 | No | No | 0 | 0 |
| tlg0057.tlg099 | Galen | In Hippocratis Prognosticum | 621 | No | No | 0 | 0 |
| tlg4027.tlg001 | Anonymi In Aristotelis Categorias | Paraphrasis Categoriarum | 620 | No | No | 0 | 0 |
| tlg0527.tlg053 | Septuaginta | Ezechiel | 619 | Yes | Yes | 1 | 1 |
| pta9999.pta053 | Bible | Jeremias | 615 | No | No | 0 | 0 |
| pta9999.pta059 | Bible | Ezechiel | 608 | No | No | 0 | 0 |
| tlg1724.tlg001 | Theon Smyrnaeus | De utilitate mathematicae | 606 | No | No | 0 | 0 |
| pta9999.pta089 | Bible | Apocalypsis Ioannis | 605 | No | No | 0 | 0 |
| tlg0527.tlg001 | Septuaginta | Genesis | 603 | Yes | Yes | 1 | 1 |
| tlg1194.tlg001 | Aristonicus of Alexandria | De signis Odysseae | 602 | No | No | 0 | 0 |
| tlg0086.tlg012 | Aristotle | De Generatione Animalium | 596 | No | No | 0 | 0 |
| tlg2018.tlg009 | Eusebius of Caesarea | De Ecclesiastica Theologia | 592 | No | No | 0 | 0 |
| pta9999.pta052 | Bible | Isaias | 584 | No | No | 0 | 0 |
| tlg0086.tlg044 | Aristotle | Topica | 581 | No | No | 0 | 0 |
| tlg4016.tlg004 | Ammonius | In Aristotelis Analyticorum Priorum Librum I Commentarium | 581 | No | No | 0 | 0 |
| tlg0096.tlg002 | Aesop | Fabulae | 578 | No | No | 0 | 0 |
| tlg0018.tlg002 | Philo Judaeus | Legum Allegoriarum Libri I-III | 576 | Yes | Yes | 1 | 1 |
| tlg0023.tlg001 | Oppian | Halieutica | 565 | No | No | 0 | 0 |
| tlg4020.tlg001 | Elias Neoplatonicus | In Porphyrii Isagogen | 562 | No | No | 0 | 0 |
| tlg0545.tlg002 | Aelian | Varia Historia | 559 | No | No | 0 | 0 |
| tlg0627.tlg023 | Hippocrates | De morbis i-iii | 559 | No | No | 0 | 0 |
| tlg0087.tlg007 | Aelius Herodianus | Περὶ Ἰλιακῆς προσῳδίας | 556 | No | No | 0 | 0 |
| tlg4034.tlg003 | Michael of Ephesus | In Libros De Partibus Animalium Commentaria | 556 | No | No | 0 | 0 |
| tlg4029.tlg002 | Procopius | Historia Arcana | 554 | No | No | 0 | 0 |
| pta9999.pta004 | Bible | Numeri | 554 | No | No | 0 | 0 |
| tlg0554.tlg001 | Chariton of Aphrodisias | De Chaerea et Callirhoe | 552 | No | No | 0 | 0 |
| tlg0018.tlg019 | Philo Judaeus | De Somniis (lib. i-ii) | 550 | Yes | Yes | 1 | 1 |
| tlg2023.tlg006 | Iamblichus | De Mysteriis | 549 | No | No | 0 | 0 |
| tlg0082.tlg001 | Apollonius Dyscolus | De pronominibus | 544 | No | No | 0 | 0 |
| tlg5034.tlg001c | Scholia in Pindarum | Scholia in Pindarum Nemean Odes | 543 | No | No | 0 | 0 |
| tlg0057.tlg056 | Galen | De difficultate respirationis | 528 | No | No | 0 | 0 |
| pta9999.pta002 | Bible | Exodus | 528 | No | No | 0 | 0 |
| tlg0057.tlg010 | Galen | De naturalibus facultatibus | 523 | Yes | Yes | 1 | 1 |
| tlg2042.tlg009 | Origen | In Jeremiam (Homiliae 1-11) | 522 | No | No | 0 | 0 |
| tlg0086.tlg030 | Aristotle | De partibus animalium | 516 | No | No | 0 | 0 |
| tlg0099.tlg004 | Strabo | Geographiae Chrestomathia | 515 | No | No | 0 | 0 |
| tlg0057.tlg062 | Galen | De praesagitione ex pulsibus | 512 | No | No | 0 | 0 |
| tlg0032.tlg002 | Xenophon | Memorabilia | 512 | Yes | Yes | 1 | 1 |
| tlg4102.tlg020 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Ephesios (Typus Parisinus) (E Cod. Coislin. 204) | 510 | No | No | 0 | 0 |
| tlg0057.tlg060 | Galen | De dignoscendis pulsibus | 508 | No | No | 0 | 0 |
| tlg1482.tlg001 | Cyranides | Cyranides | 506 | No | No | 0 | 0 |
| tlg0527.tlg004 | Septuaginta | Numbers | 500 | Yes | Yes | 1 | 1 |
| tlg2042.tlg006 | Origen | Fragmenta In Evangelium Joannis (In Catenis) | 495 | No | No | 0 | 0 |
| pta9999.pta038 | Bible | Siracides | 493 | No | No | 0 | 0 |
| tlg0562.tlg001 | Marcus Aurelius | Ad Se Ipsum | 493 | No | No | 0 | 0 |
| tlg4193.tlg012 | Anonymi In Aristotelis Sophisticos Elenchos | In Aristotelis Sophisticos Elenchos Paraphrasis | 489 | No | No | 0 | 0 |
| pta0038.pta001 | Hermas | Pastor | 489 | No | No | 0 | 0 |
| pta0007.pta008 | Origen | De oratione | 488 | No | No | 0 | 0 |
| tlg0086.tlg003 | Aristotle | Res Publica Atheniensium | 487 | No | No | 0 | 0 |
| tlg0527.tlg002 | Septuaginta | Exodus | 486 | Yes | Yes | 1 | 1 |
| tlg0057.tlg078 | Galen | De antidotis | 485 | No | No | 0 | 0 |
| tlg0559.tlg001 | Hero of Alexandria | Pneumatica | 483 | No | No | 0 | 0 |
| tlg0640.tlg001 | Alciphron | Epistulae | 480 | No | No | 0 | 0 |
| tlg0057.tlg044 | Galen | De symptomatum causis | 480 | No | No | 0 | 0 |
| tlg2001.tlg038 | Themistius | Analyticorum Posteriorum Paraphrasis | 477 | No | No | 0 | 0 |
| tlg0057.tlg064 | Galen | De crisibus | 477 | No | No | 0 | 0 |
| tlg0527.tlg005 | Septuaginta | Deuteronomium | 474 | Yes | Yes | 1 | 1 |
| tlg0005.tlg001 | Theocritus | Εἰδύλλια | 473 | No | No | 0 | 0 |
| tlg0082.tlg002 | Apollonius Dyscolus | De adverbiis | 469 | No | No | 0 | 0 |
| pta9999.pta005 | Bible | Deuteronomium | 468 | No | No | 0 | 0 |
| tlg1419.tlg001 | Hermas | The Shepherd of Hermas | 468 | Yes | Yes | 1 | 1 |
| tlg0059.tlg004 | Plato | Phaedo | 466 | Yes | Yes | 1 | 1 |
| tlg4102.tlg013 | Catenae (Novum Testamentum) | Catena In Epistulam II Ad Corinthios (Catena Pseudo-Oecumenii) | 465 | No | No | 0 | 0 |
| tlg2023.tlg002 | Iamblichus | Protrepticus | 465 | No | No | 0 | 0 |
| pta9999.pta069 | Bible | Epistula Pauli ad Corinthios I | 464 | No | No | 0 | 0 |
| tlg2034.tlg007 | Porphyrius | In Aristotelis Categorias Expositio Per Interrogationem Et Responsionem | 459 | No | No | 0 | 0 |
| tlg2034.tlg003 | Porphyrius | De abstinentia | 458 | No | No | 0 | 0 |
| tlg0057.tlg061 | Galen | De causis pulsuum | 456 | No | No | 0 | 0 |
| tlg4021.tlg001 | David the Invincible | Prolegomena philosophiae | 454 | No | No | 0 | 0 |
| tlg0086.tlg005 | Aristotle | De caelo | 447 | No | No | 0 | 0 |
| pta9999.pta068 | Bible | Epistula Pauli ad Romanos | 445 | No | No | 0 | 0 |
| tlg2023.tlg001 | Iamblichus | De Vita Pythagorica | 445 | No | No | 0 | 0 |
| tlg0358.tlg001 | Nicomachus of Gerasa | Introductio arithmetica | 442 | No | No | 0 | 0 |
| tlg0086.tlg026 | Aristotle | Meteorologica | 439 | No | No | 0 | 0 |
| tlg0548.tlg001 | Apollodorus | Library | 438 | Yes | Yes | 1 | 1 |
| pta9999.pta014 | Bible | Paralipomenon II | 437 | No | No | 0 | 0 |
| tlg1431.tlg003 | Hipparchus | In Arati et Eudoxi phaenomena commentariorum libri iii | 432 | No | No | 0 | 0 |
| tlg3118.tlg001 | Syntipas | Ιστορικον Συντιπα του Φιλοσοφου Ωραιοτατον Πανυ_Syntipas (translatio Michael Andreopuli) | 431 | No | No | 0 | 0 |
| tlg2042.tlg008 | Origen | De oratione | 428 | No | No | 0 | 0 |
| pta0022.pta002 | Athanasius of Alexandria | De incarnatione | 422 | No | No | 0 | 0 |
| tlg2042.tlg029 | Origen | Commentarium In Evangelium Matthaei (Lib. 10-11) | 421 | No | No | 0 | 0 |
| pta9999.pta011 | Bible | Regnorum III | 421 | No | No | 0 | 0 |
| tlg0555.tlg004 | Clement of Alexandria | Stromateis | 420 | No | No | 0 | 0 |
| pta0022.pta003 | Athanasius of Alexandria | De decretis Nicaenae synodi | 420 | No | No | 0 | 0 |
| tlg2200.tlg00401 | Libanius | Oratio 1 | 415 | No | No | 0 | 0 |
| tlg0059.tlg023 | Plato | Gorgias | 413 | Yes | Yes | 1 | 1 |
| pta9999.pta023 | Bible | Machabaeorum I | 413 | No | No | 0 | 0 |
| tlg4034.tlg006 | Michael of Ephesus | In Librum Quintum Ethicorum Nicomacheorum Commentarium | 411 | No | No | 0 | 0 |
| tlg0018.tlg031 | Philo Judaeus | Legatio Ad Gaium | 410 | Yes | Yes | 1 | 1 |
| tlg0081.tlg006 | Dionysius of Halicarnassus | De Demosthenis dictione | 409 | No | No | 0 | 0 |
| tlg0527.tlg013 | Septuaginta | Regnorum III (Regum I In Textu Masoretico) | 408 | Yes | Yes | 1 | 1 |
| tlg0638.tlg003 | Philostratus the Athenian | Lives of the Sophists | 406 | No | No | 0 | 0 |
| tlg2022.tlg003 | Gregory of Nazianzus | Christus Patiens [Dub.] (Fort. Auctore Constantino Manasse) | 404 | No | No | 0 | 0 |
| pta9999.pta009 | Bible | Regnorum I | 403 | No | No | 0 | 0 |
| pta9999.pta003 | Bible | Leviticus | 401 | No | No | 0 | 0 |
| tlg2003.tlg013 | Julian, Emperor of Rome | Epistolae | 399 | No | No | 0 | 0 |
| tlg1447.tlg001 | Irenaeus, Saint, Bishop of Lyon | Libros quinque adversus haereses | 398 | No | No | 0 | 0 |
| tlg0527.tlg023 | Septuaginta | Machabaeorum i | 397 | No | No | 0 | 0 |
| tlg0057.tlg085 | Galen | In Hippocratis De natura hominis | 395 | No | No | 0 | 0 |
| tlg9019.tlg001 | Stephanus of Alexandria | In Aristotelis Librum De Interpretatione Commentarium | 393 | No | No | 0 | 0 |
| tlg2036.tlg001 | Dexippus | In Aristotelis Categorias Commentarium | 393 | No | No | 0 | 0 |
| tlg0086.tlg022 | Aristotle | Magna Moralia | 391 | No | No | 0 | 0 |
| tlg2038.tlg001 | Acta Thomae | Acta Thomae | 390 | Yes | Yes | 1 | 1 |
| tlg0527.tlg008 | Septuaginta | Judices (Cod. Alexandrinus) | 387 | Yes | Yes | 1 | 1 |
| tlg0592.tlg003 | Hermogenes | Περὶ εὑρέσεως [Sp.] | 384 | No | No | 0 | 0 |
| tlg2035.tlg131 | Athanasius | Oratio II contra Arianos | 383 | No | No | 0 | 0 |
| tlg0059.tlg006 | Plato | Theaetetus | 383 | Yes | Yes | 1 | 1 |
| pta9999.pta012 | Bible | Regnorum IV | 382 | No | No | 0 | 0 |
| tlg0284.tlg045 | Aristides, Aelius | Orationes 45 | 381 | No | No | 0 | 0 |
| tlg0018.tlg025 | Philo Judaeus | De Virtutibus | 377 | Yes | Yes | 1 | 1 |
| tlg0006.tlg020 | Euripides | Fragmenta | 377 | No | No | 0 | 0 |
| tlg0057.tlg067 | Galen | Ad Glauconem de methodo medendi | 376 | No | No | 0 | 0 |
| tlg0019.tlg004 | Aristophanes | Wasps | 373 | No | No | 0 | 0 |
| tlg0018.tlg015 | Philo Judaeus | Quis Rerum Divinarum Heres Sit | 372 | Yes | Yes | 1 | 1 |
| tlg0284.tlg013 | Aristides, Aelius | Orationes 13 | 371 | No | No | 0 | 0 |
| pta9999.pta013 | Bible | Paralipomenon I | 370 | No | No | 0 | 0 |
| tlg0527.tlg011 | Septuaginta | Regnorum I (Samuelis I In Textu Masoretico) | 369 | Yes | Yes | 1 | 1 |
| tlg0526.tlg003 | Flavius Josephus | Against Apion | 369 | Yes | Yes | 1 | 1 |
| tlg0057.tlg065 | Galen | De diebus decretoriis | 369 | No | No | 0 | 0 |
| tlg3135.tlg011 | Joannes Zonaras | Argumenta | 368 | No | No | 0 | 0 |
| tlg0527.tlg016 | Septuaginta | Paralipomenon II sive Chronicon II | 368 | Yes | Yes | 1 | 1 |
| pta0003.pta007 | Eusebius of Caesarea | Contra Marcellum | 367 | No | No | 0 | 0 |
| stoa0121.stoa001 | Eutropius | Breviarium historiae romanae | 365 | No | No | 0 | 0 |
| tlg0007.tlg047 | Plutarch | Alexander | 365 | Yes | Yes | 1 | 1 |
| tlg0057.tlg009 | Galen | De temperamentis | 365 | No | No | 0 | 0 |
| tlg4102.tlg019 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Galatas (Typus Parisinus) (E Cod. Coislin. 204) | 363 | No | No | 0 | 0 |
| tlg0527.tlg032 | Septuaginta | Job | 361 | Yes | Yes | 1 | 1 |
| tlg0031.tlg003 | New Testament | Luke_Gospel of Luke_Gospel according to Luke | 361 | Yes | Yes | 1 | 1 |
| pta9999.pta010 | Bible | Regnorum II | 361 | No | No | 0 | 0 |
| pta9999.pta036 | Bible | Job | 360 | No | No | 0 | 0 |
| tlg0527.tlg003 | Septuaginta | Leviticus | 358 | Yes | Yes | 1 | 1 |
| tlg0527.tlg034 | Septuaginta | Ecclesiasticus sive Siracides (Sapientia Jesu filii Sirach) | 358 | No | No | 0 | 0 |
| tlg0031.tlg005 | New Testament | Acts_Acts of the Apostles | 357 | Yes | Yes | 1 | 1 |
| tlg0024.tlg001 | Oppian of Apamea | Cynegetica | 357 | No | No | 0 | 0 |
| tlg0732.tlg013 | Alexander of Aphrodisias | Ἠθικὰ προβλήματα [Sp.] | 357 | No | No | 0 | 0 |
| tlg1271.tlg012 | Clemens Romanus (Clement of Rome) | Pseudo‑Clementina (epitome de gestis Petri praemetaphrastica) [Sp.] | 355 | No | No | 0 | 0 |
| tlg0098.tlg001 | Zenobius Sophista | Epitome collectionum Lucilli Tarrhaei et Didymi | 355 | No | No | 0 | 0 |
| tlg1272.tlg001 | Cleomedes | De motu circulari corporum caelestium | 353 | No | No | 0 | 0 |
| tlg2023.tlg004 | Iamblichus | In Nicomachi Arithmeticam Introductionem | 353 | No | No | 0 | 0 |
| tlg0551.tlg009 | Appianus of Alexandria | Punic Wars | 352 | Yes | Yes | 1 | 1 |
| tlg5031.tlg001 | Scholia in Nicandrum | Scholia et glossae in Nicandri theriaca (scholia vetera et recentiora) | 350 | No | No | 0 | 0 |
| tlg0732.tlg014 | Alexander of Aphrodisias | De fato | 350 | No | No | 0 | 0 |
| tlg0057.tlg045 | Galen | De differentiis febrium | 349 | No | No | 0 | 0 |
| tlg0067.tlg001 | Agatharchides | De Rubro Mari | 348 | No | No | 0 | 0 |
| tlg0007.tlg089 | Plutarch | De Iside et Osiride | 347 | Yes | Yes | 2 | 2 |
| tlg2042.tlg017 | Origen | Fragmenta In Lucam (In Catenis) | 347 | No | No | 0 | 0 |
| tlg0086.tlg009 | Aristotle | Eudemian Ethics | 347 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00501 | Libanius | Declamatio 1 | 344 | No | No | 0 | 0 |
| tlg1443.tlg002 | Ignatius of Antioch | Epistulae interpolatae et epistulae suppositiciae (recensio longior) [Sp.] | 343 | No | No | 0 | 0 |
| tlg1271.tlg011 | Clemens Romanus (Clement of Rome) | Pseudo‑Clementina (epitome altera auctore Symeone Metaphrasta) [Sp.] | 343 | No | No | 0 | 0 |
| tlg0527.tlg015 | Septuaginta | Paralipomenon I sive Chronicon I | 342 | Yes | Yes | 1 | 1 |
| tlg0081.tlg016 | Dionysius of Halicarnassus | Ars Rhetorica | 342 | No | No | 0 | 0 |
| tlg0527.tlg014 | Septuaginta | Regnorum IV (Regum II In Textu Masoretico) | 342 | Yes | Yes | 1 | 1 |
| pta9999.pta006 | Bible | Josue | 341 | No | No | 0 | 0 |
| tlg0551.tlg014 | Appianus of Alexandria | Mithridatic Wars | 341 | Yes | Yes | 1 | 1 |
| tlg2034.tlg015 | Porphyrius | Zetemata codicis Vaticani | 339 | No | No | 0 | 0 |
| tlg4102.tlgX03 | Catenae (Novum Testamentum) | Commentarius In Apocalypsin (Pseudo-Oecumenii) (E Cod. Coislin.) | 339 | No | No | 0 | 0 |
| tlg2806.tlg001 | Marcus Diaconus | Vita Porphyrii episcopi Gazensis | 338 | No | No | 0 | 0 |
| tlg0284.tlg056 | Aristides, Aelius | Ars Rhetorica | 336 | No | No | 0 | 0 |
| tlg0627.tlg010 | Hippocrates | De articulis | 335 | No | No | 0 | 0 |
| tlg0019.tlg006 | Aristophanes | Birds | 335 | Yes | Yes | 1 | 1 |
| tlg0627.tlg031 | Hippocrates | De diaeta | 334 | No | No | 0 | 0 |
| tlg2018.tlg022 | Eusebius of Caesarea | De Laudibus Constantini | 333 | No | No | 0 | 0 |
| tlg0555.tlg001 | Clement of Alexandria | Protrepticus | 332 | No | No | 0 | 0 |
| tlg1383.tlg001 | Geminus | Elementa astronomia | 332 | No | No | 0 | 0 |
| tlg0007.tlg045 | Plutarch | Pompey | 329 | Yes | Yes | 1 | 1 |
| tlg0018.tlg020 | Philo Judaeus | De Abrahamo | 327 | Yes | Yes | 1 | 1 |
| pta9999.pta007 | Bible | Judices | 326 | No | No | 0 | 0 |
| tlg2583.tlg001 | Manetho Astrologus | Apotelesmatica | 325 | No | No | 0 | 0 |
| tlg0059.tlg031 | Plato | Timaeus | 324 | Yes | Yes | 1 | 1 |
| pta9999.pta033 | Bible | Proverbia | 324 | No | No | 0 | 0 |
| tlg0059.tlg010 | Plato | Philebus | 323 | Yes | Yes | 1 | 1 |
| tlg0026.tlg003 | Aeschines | Against Ctesiphon | 322 | Yes | Yes | 1 | 1 |
| tlg2586.tlg002 | Menander Rhetor | Περὶ ἐπιδεικτικῶν | 319 | No | No | 0 | 0 |
| pta9999.pta081 | Bible | Epistula Pauli ad Hebraeos | 319 | No | No | 0 | 0 |
| tlg2027.tlg001 | Valerius Apsines | Ars rhetorica | 318 | No | No | 0 | 0 |
| tlg2200.tlg00411 | Libanius | Oratio 11 | 317 | No | No | 0 | 0 |
| tlg0007.tlg081 | Plutarch | Regum et imperatorum apophthegmata | 317 | Yes | Yes | 2 | 2 |
| tlg0019.tlg011 | Aristophanes | Wealth | 317 | No | No | 0 | 0 |
| tlg0014.tlg019 | Demosthenes | On the False Embassy_De Falsa Legatione | 315 | Yes | Yes | 1 | 1 |
| tlg0527.tlg006 | Septuaginta | Josue Cod. Vaticanus + Cod. Alexandrinus) | 315 | Yes | Yes | 1 | 1 |
| tlg0527.tlg012 | Septuaginta | Regnorum II (Samuelis II In Textu Masoretico) | 314 | Yes | Yes | 1 | 1 |
| tlg2018.tlg011 | Eusebius of Caesarea | Onomasticon | 313 | No | No | 0 | 0 |
| tlg1304.tlg002 | Democritus | Fragmenta | 313 | No | No | 0 | 0 |
| tlg4072.tlg001 | Eutocius | Commentarii in libros de sphaera et cylindro | 313 | No | No | 0 | 0 |
| tlg1719.tlg001 | Theodosius of Bithynia | Sphaerica | 312 | No | No | 0 | 0 |
| tlg4102.tlg003 | Catenae (Novum Testamentum) | Supplementum et varietas lectionis ad commentarium Chrysostomi in evangelium sancti Matthaei (e cod. Oxon. Bodl. Auct. T.1.4) | 312 | No | No | 0 | 0 |
| tlg0019.tlg009 | Aristophanes | Frogs | 311 | No | No | 0 | 0 |
| tlg0018.tlg001 | Philo Judaeus | De Opificio Mundi | 310 | Yes | Yes | 1 | 1 |
| tlg2035.tlg132 | Athanasius | Oratio III contra Arianos | 310 | No | No | 0 | 0 |
| tlg0018.tlg021 | Philo Judaeus | De Josepho | 310 | Yes | Yes | 1 | 1 |
| tlg0014.tlg018 | Demosthenes | On the Crown_De Corona | 309 | Yes | Yes | 1 | 1 |
| tlg2035.tlg130 | Athanasius | Oratio I contra Arianos | 302 | No | No | 0 | 0 |
| tlg9004.tlg001 | Anonymi In Aristotelis Librum Alterum Analyticorum Posteriorum | Anonymi In Analyticorum Posteriorum Librum Alterum Commentarium | 301 | No | No | 0 | 0 |
| tlg0638.tlg004 | Philostratus the Athenian | Heroicus | 301 | No | No | 0 | 0 |
| pta9999.pta017 | Bible | Esdrae II | 299 | No | No | 0 | 0 |
| tlg0031.tlg001 | New Testament | Matthew_Gospel of Matthew_Gospel according to Matthew | 298 | Yes | Yes | 1 | 1 |
| tlg0059.tlg008 | Plato | Statesman | 298 | Yes | Yes | 1 | 1 |
| tlg0643.tlg001 | Anonymus Londinensis | Iatrica | 296 | No | No | 0 | 0 |
| tlg0530.tlg012 | Pseudo-Galen | Introductio seu medicus | 296 | No | No | 0 | 0 |
| tlg0019.tlg001 | Aristophanes | Acharnians | 296 | No | No | 0 | 0 |
| tlg0019.tlg010 | Aristophanes | Ecclesiazusae | 295 | No | No | 0 | 0 |
| pta9999.pta070 | Bible | Epistula Pauli ad Corinthios II | 295 | No | No | 0 | 0 |
| tlg1600.tlg001 | Philostratus Sophista | Imagines | 294 | No | No | 0 | 0 |
| tlg0527.tlg018 | Septuaginta | Esdras ii (Ezra et Nehemias in textu Masoretico) | 293 | Yes | Yes | 2 | 2 |
| tlg0059.tlg005 | Plato | Cratylus | 293 | Yes | Yes | 1 | 1 |
| tlg0057.tlg021 | Galen | De semine | 292 | No | No | 0 | 0 |
| tlg0552.tlg001 | Archimedes | De sphaera et cylindro | 292 | No | No | 0 | 0 |
| tlg2035.tlg002 | Athanasius | De Incarnatione Verbi | 291 | No | No | 0 | 0 |
| tlg0006.tlg016 | Euripides | Orestes | 291 | Yes | Yes | 1 | 1 |
| tlg0561.tlg001 | Longus | Daphnis and Chloe | 290 | No | No | 0 | 0 |
| tlg0006.tlg015 | Euripides | Phoenissae_The Phoenician Women | 289 | Yes | Yes | 1 | 1 |
| tlg0019.tlg003 | Aristophanes | Clouds | 288 | Yes | Yes | 1 | 1 |
| tlg0059.tlg007 | Plato | Sophist | 287 | Yes | Yes | 1 | 1 |
| tlg0053.tlg001 | Phalaridis Epistulae | Epistulae | 286 | No | No | 0 | 0 |
| tlg2200.tlg00459 | Libanius | Oratio 59 | 286 | No | No | 0 | 0 |
| tlg2018.tlg007 | Eusebius of Caesarea | Contra Marcellum | 285 | No | No | 0 | 0 |
| tlg0530.tlg043 | Pseudo-Galen | De optima secta ad Thrasybulum | 285 | No | No | 0 | 0 |
| tlg0007.tlg092 | Plutarch | De Defectu Oraculorum | 283 | Yes | Yes | 2 | 2 |
| tlg0006.tlg014 | Euripides | Helen_Helena | 281 | Yes | Yes | 1 | 1 |
| tlg0007.tlg082 | Plutarch | Apophthegmata Laconica | 280 | Yes | Yes | 2 | 2 |
| pta9999.pta024 | Bible | Machabaeorum II | 280 | No | No | 0 | 0 |
| tlg1725.tlg001 | Theophilus | Ad Autolycum | 280 | No | No | 0 | 0 |
| tlg0007.tlg058 | Plutarch | Antony | 279 | Yes | Yes | 1 | 1 |
| tlg0006.tlg010 | Euripides | Ion | 276 | Yes | Yes | 1 | 1 |
| tlg0317.tlg001 | Acta Joannis | Acta Joannis | 275 | Yes | Yes | 1 | 1 |
| tlg0010.tlg019 | Isocrates | Antidosis | 272 | Yes | Yes | 1 | 1 |
| tlg0018.tlg004 | Philo Judaeus | De Sacrificiis Abelis Et Caini | 271 | Yes | Yes | 1 | 1 |
| tlg0081.tlg012 | Dionysius of Halicarnassus | De Compositione Verborum | 271 | No | No | 0 | 0 |
| tlg0006.tlg018 | Euripides | Iphigenia in Aulis_Iphigenia Aulidensis | 271 | Yes | Yes | 1 | 1 |
| tlg0641.tlg001 | Xenophon of Ephesus | Ephesiaca | 271 | No | No | 0 | 0 |
| tlg0529.tlg002 | Arius Didymus | Liber de philosophorum sectis (epitome ap. Stobaeum) | 268 | No | No | 0 | 0 |
| tlg0526.tlg002 | Flavius Josephus | Life of Josephus | 267 | Yes | Yes | 1 | 1 |
| tlg0086.tlg013 | Aristotle | De generatione et corruptione | 267 | No | No | 0 | 0 |
| tlg0708.tlg001 | Ammonius Grammaticus | περὶ ὁμοίων καὶ διαφόρων λέξεων | 266 | No | No | 0 | 0 |
| tlg0094.tlg003 | Pseudo-Plutarch | Placita Philosophorum | 266 | Yes | Yes | 1 | 1 |
| tlg0086.tlg002 | Aristotle | De anima | 265 | No | No | 0 | 0 |
| tlg0097.tlg001 | Diogenianus of Heraclea | Paroemiae (epitome operis sub nomine Diogeniani) (e cod. Mazarinco) | 265 | No | No | 0 | 0 |
| tlg0527.tlg029 | Septuaginta | Proverbia | 265 | Yes | Yes | 1 | 1 |
| tlg0007.tlg113 | Plutarch | Amatorius | 264 | Yes | Yes | 1 | 1 |
| tlg4016.tlg005 | Ammonius | In Aristotelis analytica priora [Sp.] | 263 | No | No | 0 | 0 |
| tlg1286.tlg020 | Hermetica | Fragmenta | 263 | No | No | 0 | 0 |
| tlg0616.tlg002 | Polyaenus Macedo | Excerpta Polyaeni | 263 | No | No | 0 | 0 |
| tlg0019.tlg002 | Aristophanes | Knights | 263 | No | No | 0 | 0 |
| tlg0088.tlg001 | Aristoxenus | Ἁρμονικὰ στοιχεῖα | 263 | No | No | 0 | 0 |
| tlg0031.tlg004 | New Testament | John_Gospel of John_Gospel according to John | 262 | Yes | Yes | 1 | 1 |
| tlg2023.tlg003 | Iamblichus | De communi mathematica scientia | 262 | No | No | 0 | 0 |
| tlg1765.tlg003 | Vitae Aesopi | Vita Aesopi Pl vel Accursiana (sub auctore Maximo Planude) (recensio 1) | 260 | No | No | 0 | 0 |
| tlg0018.tlg018 | Philo Judaeus | De Mutatione Nominum | 260 | Yes | Yes | 1 | 1 |
| tlg0559.tlg010 | Hero of Alexandria | Stereometrica | 260 | No | No | 0 | 0 |
| tlg0552.tlg003 | Archimedes | De conoidibus et sphaeroidibus | 260 | No | No | 0 | 0 |
| tlg0059.tlg022 | Plato | Protagoras | 259 | Yes | Yes | 1 | 1 |
| tlg0057.tlg063 | Galen | Synopsis librorum suorum de pulsibus | 258 | No | No | 0 | 0 |
| tlg0057.tlg007 | Galen | Ars Medica | 257 | No | No | 0 | 0 |
| tlg5034.tlg001d | Scholia in Pindarum | Scholia in Pindarum Isthmian Odes | 257 | No | No | 0 | 0 |
| tlg1799.tlg007 | Euclid | Data | 256 | No | No | 0 | 0 |
| tlg0719.tlg002 | Aretaeus of Cappadocia | De causis et signis diuturnorum morborum libri duo | 256 | No | No | 0 | 0 |
| tlg2200.tlg00534 | Libanius | Declamatio 34 | 256 | No | No | 0 | 0 |
| tlg0059.tlg012 | Plato | Phaedrus | 256 | Yes | Yes | 1 | 1 |
| tlg0018.tlg029 | Philo Judaeus | De Aeternitate Mundi | 253 | Yes | Yes | 1 | 1 |
| tlg0085.tlg005 | Aeschylus | Agamemnon | 253 | Yes | Yes | 2 | 2 |
| tlg0627.tlg032 | Hippocrates | De affectionibus interioribus | 253 | No | No | 0 | 0 |
| tlg0032.tlg003 | Xenophon | Economics_Oeconomicus_Οἰκονομικός | 253 | Yes | Yes | 1 | 1 |
| tlg0527.tlg024 | Septuaginta | Machabaeorum ii | 252 | No | No | 0 | 0 |
| tlg5019.tlg001 | Scholia in Dionysium Periegetam | Scholia in Dionysii Byzantii per Bosporum navigationem (scholia vetera) | 252 | No | No | 0 | 0 |
| tlg0019.tlg005 | Aristophanes | Peace | 252 | No | No | 0 | 0 |
| tlg2200.tlg00464 | Libanius | Oratio 64 | 251 | No | No | 0 | 0 |
| tlg0007.tlg050 | Plutarch | Cato the Younger | 250 | Yes | Yes | 1 | 1 |
| tlg2959.tlg002 | Methodius | De Libero Arbitrio | 250 | No | No | 0 | 0 |
| tlg0019.tlg007 | Aristophanes | Lysistrata | 250 | No | No | 0 | 0 |
| tlg0007.tlg084a | Plutarch | Quaestiones Romanae | 248 | Yes | Yes | 2 | 2 |
| tlg0010.tlg021 | Isocrates | Panathenaicus | 248 | Yes | Yes | 1 | 1 |
| tlg1271.tlg001 | Clemens Romanus (Clement of Rome) | Epistula I ad Corinthios | 248 | Yes | Yes | 1 | 1 |
| tlg0007.tlg109 | Plutarch | De Genio Socratis | 247 | Yes | Yes | 1 | 1 |
| tlg4102.tlg021 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Philippenses (Typus Parisinus) (e cod. Coislin. 204) | 247 | No | No | 0 | 0 |
| tlg2042.tlg075 | Origen | Expositio in Proverbia (fragmenta e catenis) | 246 | No | No | 0 | 0 |
| tlg0018.tlg014 | Philo Judaeus | De Migratione Abrahami | 246 | Yes | Yes | 1 | 1 |
| tlg0059.tlg011 | Plato | Symposium | 246 | Yes | Yes | 1 | 1 |
| tlg0018.tlg011 | Philo Judaeus | De Ebrietate | 245 | Yes | Yes | 1 | 1 |
| tlg0087.tlg026 | Aelius Herodianus | Περὶ παρωνύμων | 245 | No | No | 0 | 0 |
| tlg0006.tlg013 | Euripides | Iphigenia in Tauris_Iphigenia Taurica | 243 | Yes | Yes | 1 | 1 |
| tlg0559.tlg006 | Hero of Alexandria | Metrica | 243 | No | No | 0 | 0 |
| tlg0033.tlg002 | Pindar | Pythian | 243 | Yes | Yes | 1 | 1 |
| tlg0007.tlg048 | Plutarch | Caesar | 240 | Yes | Yes | 1 | 1 |
| tlg0613.tlg001 | Demetrius of Phaleron | Libro de Elocutione | 240 | No | No | 0 | 0 |
| tlg0011.tlg007 | Sophocles | Oedipus at Colonus | 239 | Yes | Yes | 1 | 1 |
| tlg0341.tlg002 | Lycophron | Alexandra | 239 | No | No | 0 | 0 |
| tlg2001.tlg041 | Themistius | (Sophoniae) In Parva Naturalia Commentarium | 237 | No | No | 0 | 0 |
| tlg0006.tlg005 | Euripides | Hippolytus | 237 | Yes | Yes | 1 | 1 |
| tlg0019.tlg008 | Aristophanes | Thesmophoriazusae | 237 | No | No | 0 | 0 |
| tlg0081.tlg010 | Dionysius of Halicarnassus | De Thucydide | 235 | No | No | 0 | 0 |
| tlg0018.tlg017 | Philo Judaeus | De Fuga Et Inventione | 235 | Yes | Yes | 1 | 1 |
| tlg0007.tlg118 | Plutarch | Praecepta gerendae reipublicae | 234 | Yes | Yes | 2 | 2 |
| tlg0006.tlg009 | Euripides | Heracles_Hercules | 234 | Yes | Yes | 1 | 1 |
| tlg0026.tlg001 | Aeschines | Against Timarchus | 234 | Yes | Yes | 1 | 1 |
| tlg0545.tlg004 | Aelian | Fragmenta | 234 | No | No | 0 | 0 |
| tlg0018.tlg027 | Philo Judaeus | Quod Omnis Probus Liber Sit | 234 | Yes | Yes | 1 | 1 |
| tlg0059.tlg036 | Plato | Letters_Epistles | 234 | Yes | Yes | 1 | 1 |
| tlg0551.tlg007 | Appianus of Alexandria | Wars in Spain | 232 | Yes | Yes | 1 | 1 |
| tlg0059.tlg013 | Plato | Alcibiades 1 | 232 | Yes | Yes | 1 | 1 |
| tlg0074.tlg002 | Arrian | Indica | 232 | No | No | 0 | 0 |
| tlg0006.tlg003 | Euripides | Medea | 231 | Yes | Yes | 1 | 1 |
| tlg0087.tlg021 | Aelius Herodianus | Περὶ ῥημάτων | 231 | No | No | 0 | 0 |
| tlg0087.tlg033 | Aelius Herodianus | Περὶ μονήρους λέξεως | 227 | No | No | 0 | 0 |
| tlg1595.tlg221 | Philodemus | De Musica Librorum Quae Exstant | 227 | No | No | 0 | 0 |
| tlg0034.tlg001 | Lycurgus | Against Leocrates | 226 | Yes | Yes | 1 | 1 |
| tlg0006.tlg017 | Euripides | Bacchae | 225 | Yes | Yes | 1 | 1 |
| tlg0006.tlg012 | Euripides | Electra | 224 | Yes | Yes | 1 | 1 |
| tlg0719.tlg003 | Aretaeus of Cappadocia | De curatione acutorum morborum libri duo | 224 | No | No | 0 | 0 |
| tlg2948.tlg001 | Acta Philippi | Acta Philippi | 224 | Yes | Yes | 1 | 1 |
| pta9999.pta061 | Bible | Daniel | 223 | No | No | 0 | 0 |
| tlg0026.tlg002 | Aeschines | On the Embassy | 222 | Yes | Yes | 1 | 1 |
| tlg5031.tlg002 | Scholia in Nicandrum | Scholia et glossae in Nicandri alexipharmaca (scholia vetera et recentiora) | 222 | No | No | 0 | 0 |
| tlg0627.tlg017 | Hippocrates | Coa praesagia | 222 | No | No | 0 | 0 |
| tlg0007.tlg036 | Plutarch | Lucullus | 221 | Yes | Yes | 1 | 1 |
| pta0041.pta001 | Anonymus (Author of Vita Cononis) | Vita sancti Cononis Bidanae | 220 | No | No | 0 | 0 |
| tlg0018.tlg006 | Philo Judaeus | De Posteritate Caini | 219 | Yes | Yes | 1 | 1 |
| tlg0018.tlg026 | Philo Judaeus | De Praemiis Et Poenis Et De Exsecrationibus | 218 | Yes | Yes | 1 | 1 |
| tlg0018.tlg005 | Philo Judaeus | Quod Deterius Potiori Insidiari Soleat | 217 | Yes | Yes | 1 | 1 |
| tlg0592.tlg002 | Hermogenes | Περὶ στάσεων | 217 | No | No | 0 | 0 |
| tlg0093.tlg010x09 | Theophrastus | Fragmenta varia | 216 | No | No | 0 | 0 |
| tlg1414.tlg001 | Heraclitus | Allegoriae (= Quaestiones Homericae) | 216 | No | No | 0 | 0 |
| tlg0057.tlg008 | Galen | De elementis ex Hippocrate | 215 | No | No | 0 | 0 |
| tlg0014.tlg021 | Demosthenes | Against Meidias | 213 | Yes | Yes | 1 | 1 |
| pta0007.pta007 | Origen | Exhortatio ad martyrium | 212 | No | No | 0 | 0 |
| tlg0018.tlg013 | Philo Judaeus | De Confusione Linguarum | 212 | Yes | Yes | 1 | 1 |
| tlg0058.tlg001 | Aeneas Tacticus | Poliorcetica | 210 | No | No | 0 | 0 |
| tlg2018.tlg021 | Eusebius of Caesarea | Constantini imperatoris oratio ad coetum sanctorum | 210 | No | No | 0 | 0 |
| tlg0085.tlg001 | Aeschylus | Supplices | 210 | Yes | Yes | 1 | 1 |
| tlg2022.tlg008 | Gregory of Nazianzus | De Theologia (Orat. 28) | 210 | No | No | 0 | 0 |
| tlg0014.tlg023 | Demosthenes | Against Aristocrates | 210 | Yes | Yes | 1 | 1 |
| tlg0006.tlg011 | Euripides | The Trojan Women_Troades | 210 | Yes | Yes | 1 | 1 |
| tlg0018.tlg023 | Philo Judaeus | De Decalogo | 209 | Yes | Yes | 1 | 1 |
| tlg0007.tlg138 | Plutarch | De communibus notitiis adversus Stoicos | 209 | Yes | Yes | 1 | 1 |
| tlg0018.tlg008 | Philo Judaeus | Quod Deus Sit Immutabilis | 208 | Yes | Yes | 1 | 1 |
| tlg0057.tlg018 | Galen | De motu musculorum | 208 | No | No | 0 | 0 |
| tlg0006.tlg006 | Euripides | Andromache | 207 | Yes | Yes | 1 | 1 |
| tlg0007.tlg070 | Plutarch | Quomodo adulator ab amico internoscatur | 207 | Yes | Yes | 2 | 2 |
| tlg0062.tlg063 | Lucian of Samosata | Hermotimus | 207 | Yes | Yes | 2 | 2 |
| tlg0018.tlg030 | Philo Judaeus | In Flaccum | 207 | Yes | Yes | 1 | 1 |
| pta9999.pta016 | Bible | Esdrae I | 207 | No | No | 0 | 0 |
| tlg0007.tlg051 | Plutarch | Agis and Cleomenes | 206 | Yes | Yes | 1 | 1 |
| tlg0011.tlg004 | Sophocles | Oedipus Tyrannus | 206 | Yes | Yes | 1 | 1 |
| tlg0018.tlg009 | Philo Judaeus | De Agricultura | 206 | Yes | Yes | 1 | 1 |
| pta0023.pta001 | Marcellus of Ancyra | Fragmenta | 205 | No | No | 0 | 0 |
| tlg2042.tlg011 | Origen | Fragmenta In Lamentationes (In Catenis de Prophetis) | 205 | No | No | 0 | 0 |
| tlg3156.tlg001 | Anonymi Exegesis in Hesiodi Theogoniam | Exegesis in Hesiodi theogoniam | 205 | No | No | 0 | 0 |
| tlg4034.tlg005 | Michael of Ephesus | In librum de animalium incessu commentarium | 205 | No | No | 0 | 0 |
| tlg0560.tlg001 | Longinus | On the Sublime | 204 | No | No | 0 | 0 |
| tlg0006.tlg007 | Euripides | Hecuba | 204 | Yes | Yes | 1 | 1 |
| tlg0018.tlg016 | Philo Judaeus | De Congressu Eruditionis Gratia | 204 | Yes | Yes | 1 | 1 |
| tlg0059.tlg021 | Plato | Euthydemus | 203 | Yes | Yes | 1 | 1 |
| tlg0628.tlg001 | Musonius Rufus | Dissertationum a Lucio digestarum reliquiae | 203 | No | No | 0 | 0 |
| tlg0627.tlg033 | Hippocrates | De natura muliebri | 203 | No | No | 0 | 0 |
| tlg0059.tlg009 | Plato | Parmenides | 202 | Yes | Yes | 1 | 1 |
| tlg0006.tlg008 | Euripides | Suppliants_The Suppliant Maidens_Supplices | 202 | Yes | Yes | 1 | 1 |
| tlg0006.tlg002 | Euripides | Alcestis | 201 | Yes | Yes | 1 | 1 |
| pta9999.pta026 | Bible | Machabaeorum IV | 201 | No | No | 0 | 0 |
| tlg0018.tlg010 | Philo Judaeus | De Plantatione | 200 | Yes | Yes | 1 | 1 |
| tlg0014.tlg024 | Demosthenes | Against Timocrates | 199 | Yes | Yes | 1 | 1 |
| tlg1799.tlg009 | Euclid | Optica | 199 | No | No | 0 | 0 |
| tlg0062.tlg066 | Lucian of Samosata | Dialogi mortuorum | 199 | Yes | Yes | 2 | 2 |
| tlg0011.tlg005 | Sophocles | Electra | 199 | Yes | Yes | 1 | 1 |
| tlg0085.tlg006 | Aeschylus | Libation Bearers | 198 | Yes | Yes | 1 | 1 |
| tlg0627.tlg016 | Hippocrates | Prorrheticon I | 198 | No | No | 0 | 0 |
| tlg0031.tlg027 | New Testament | Revelation_Apocalypse_Revelation to John_Apocalypse of John_Book of Revelation | 198 | Yes | Yes | 1 | 1 |
| tlg0527.tlg057 | Septuaginta | Daniel (Theodotionis versio) | 197 | No | No | 0 | 0 |
| tlg2200.tlg00523 | Libanius | Declamatio 23 | 197 | No | No | 0 | 0 |
| tlg0011.tlg006 | Sophocles | Philoctetes | 196 | Yes | Yes | 1 | 1 |
| tlg0057.tlg102 | Galen | De musculorum dissectione ad tirones | 196 | No | No | 0 | 0 |
| tlg0627.tlg055 | Hippocrates | Epistulae, Decretum, Orationes | 196 | No | No | 0 | 0 |
| tlg0527.tlg056 | Septuaginta | Daniel (translatio Graeca) | 196 | Yes | Yes | 1 | 1 |
| tlg0645.tlg001 | Justin Martyr | Apologia I | 196 | No | No | 0 | 0 |
| tlg0033.tlg001 | Pindar | Olympian | 196 | Yes | Yes | 1 | 1 |
| tlg0648.tlg001 | Onasander | Strategicus | 195 | No | No | 0 | 0 |
| tlg0551.tlg013 | Appianus of Alexandria | Syrian Wars | 194 | Yes | Yes | 1 | 1 |
| pta9999.pta021 | Bible | Judith | 194 | No | No | 0 | 0 |
| tlg2200.tlg00505 | Libanius | Declamatio 5 | 194 | No | No | 0 | 0 |
| tlg0671.tlg001 | Philumenus | De venenatis animalibus eorumque remediis | 194 | No | No | 0 | 0 |
| tlg0732.tlg001 | Alexander of Aphrodisias | De mixtione | 194 | No | No | 0 | 0 |
| tlg0527.tlg026 | Septuaginta | Machabaeorum iv | 193 | No | No | 0 | 0 |
| tlg0653.tlg001 | Aratus Solensis | Phaenomena | 193 | No | No | 0 | 0 |
| tlg2200.tlg00504 | Libanius | Declamatio 4 | 192 | No | No | 0 | 0 |
| tlg4102.tlg034 | Catenae (Novum Testamentum) | Catena In Epistulam I Ad Timotheum (E Cod. Paris. Coislin. 204) | 192 | No | No | 0 | 0 |
| tlg1799.tlg012 | Euclid | Phaenomena | 192 | No | No | 0 | 0 |
| tlg0087.tlg008 | Aelius Herodianus | Περὶ Ὀδυσσειακῆς προσῳδίας | 191 | No | No | 0 | 0 |
| tlg0007.tlg031 | Plutarch | Caius Marius | 191 | Yes | Yes | 1 | 1 |
| tlg3118.tlg002 | Syntipas | Narrationes de Syntipa | 191 | No | No | 0 | 0 |
| tlg0007.tlg060 | Plutarch | Dion | 190 | Yes | Yes | 1 | 1 |
| tlg0007.tlg061 | Plutarch | Brutus | 190 | Yes | Yes | 1 | 1 |
| tlg0007.tlg057 | Plutarch | Demetrius | 190 | Yes | Yes | 1 | 1 |
| tlg0057.tlg033 | Galen | Thrasybulus sive utrum medicinae sit an gymnasticae hygieine | 190 | No | No | 0 | 0 |
| tlg0007.tlg068 | Plutarch | Quomodo adolescens poetas audire debeat | 188 | Yes | Yes | 2 | 2 |
| tlg0007.tlg033 | Plutarch | Sulla | 188 | Yes | Yes | 1 | 1 |
| tlg0086.tlg040 | Aristotle | De sophisticis elenchis | 187 | No | No | 0 | 0 |
| tlg4102.tlg022 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Colossenses (Typus Parisinus) (E Cod. Coislin. 204) | 186 | No | No | 0 | 0 |
| tlg0007.tlg129 | Plutarch | De sollertia animalium | 186 | Yes | Yes | 2 | 2 |
| tlg2003.tlg003 | Julian, Emperor of Rome | The Heroic Deeds of the Emperor Constantius, or on Kingship | 186 | No | No | 0 | 0 |
| tlg0007.tlg126 | Plutarch | De Facie Quae in orbe Lunae Apparet | 186 | Yes | Yes | 2 | 2 |
| tlg2022.tlg011 | Gregory of Nazianzus | De Spiritu Sancto (Orat. 31) | 184 | No | No | 0 | 0 |
| tlg0027.tlg001 | Andocides | On the Mysteries | 184 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00549 | Libanius | Declamatio 49 | 184 | No | No | 0 | 0 |
| tlg1799.tlg010 | Euclid | Opticorum recensio Theonis | 184 | No | No | 0 | 0 |
| tlg2041.tlg001 | Marcellus of Ankara | Fragmenta | 184 | No | No | 0 | 0 |
| tlg0011.tlg002 | Sophocles | Antigone | 183 | Yes | Yes | 1 | 1 |
| tlg0057.tlg079 | Galen | De theriaca ad Pisonem | 183 | No | No | 0 | 0 |
| tlg0007.tlg011 | Plutarch | Camillus | 182 | Yes | Yes | 1 | 1 |
| pta9999.pta037 | Bible | Sapientia Salomonis | 181 | No | No | 0 | 0 |
| tlg0086.tlg039 | Aristotle | De plantis | 181 | No | No | 0 | 0 |
| tlg0007.tlg055 | Plutarch | Cicero | 181 | Yes | Yes | 1 | 1 |
| tlg2233.tlg001 | Pseudo-Polemon | Physiognomonica (Epitome Adamantiana) | 181 | No | No | 0 | 0 |
| tlg4102.tlg007 | Catenae (Novum Testamentum) | Supplementum Et Varietas Lectionis Ad Catenam In Evangelium Sancti Joannis (e cod. Bodl. B.) | 181 | No | No | 0 | 0 |
| tlg5022.tlg002 | Scholia in Euclidem | Scholia in Euclidis Data | 181 | No | No | 0 | 0 |
| tlg2200.tlg00540 | Libanius | Declamatio 40 | 181 | No | No | 0 | 0 |
| tlg0011.tlg001 | Sophocles | Trachiniae | 181 | Yes | Yes | 1 | 1 |
| tlg0527.tlg020 | Septuaginta | Judith | 180 | No | No | 0 | 0 |
| tlg0007.tlg063 | Plutarch | Aratus | 180 | Yes | Yes | 1 | 1 |
| tlg0085.tlg002 | Aeschylus | Persians | 180 | Yes | Yes | 1 | 1 |
| tlg0527.tlg017 | Septuaginta | Esdras i (liber apocryphus) | 179 | No | No | 0 | 0 |
| tlg0007.tlg136 | Plutarch | De Stoicorum repugnantiis | 179 | Yes | Yes | 1 | 1 |
| tlg4174.tlg001 | Paraphrases in Dioynsium Periegetam | Paraphrases in Dioynsium Periegetam | 179 | No | No | 0 | 0 |
| tlg0007.tlg044 | Plutarch | Agesilaus | 179 | Yes | Yes | 1 | 1 |
| tlg0559.tlg007 | Hero of Alexandria | Dioptra | 178 | No | No | 0 | 0 |
| tlg0627.tlg009 | Hippocrates | De fracturis | 178 | No | No | 0 | 0 |
| tlg0057.tlg050 | Galen | De plenitudine | 178 | No | No | 0 | 0 |
| tlg0007.tlg107 | Plutarch | De Sera Numinis Vindicta | 178 | Yes | Yes | 1 | 1 |
| tlg0693.tlg001 | Albinus | Epitome doctrinae Platonicae sive Διδασκαλικός_Handbook of Platonism | 178 | No | No | 0 | 0 |
| tlg0199.tlg001 | Bacchylides | Epinicians | 177 | Yes | Yes | 1 | 1 |
| tlg0086.tlg034 | Aristotle | Poetics | 177 | Yes | Yes | 1 | 1 |
| tlg0085.tlg004 | Aeschylus | Seven Against Thebes | 177 | Yes | Yes | 1 | 1 |
| tlg0007.tlg076 | Plutarch | Consolatio ad Apollonium | 176 | Yes | Yes | 2 | 2 |
| tlg1210.tlg002 | Autolycus | De Ortibus et Occasibus | 175 | No | No | 0 | 0 |
| tlg0627.tlg012 | Hippocrates | Aphorismi | 175 | No | No | 0 | 0 |
| tlg0007.tlg012 | Plutarch | Pericles | 174 | Yes | Yes | 1 | 1 |
| tlg0085.tlg007 | Aeschylus | Eumenides | 174 | Yes | Yes | 1 | 1 |
| tlg0086.tlg027 | Aristotle | Mirabilium auscultationes | 174 | No | No | 0 | 0 |
| tlg0006.tlg004 | Euripides | Heracleidae | 174 | Yes | Yes | 1 | 1 |
| tlg2042.tlg048 | Origen | Selecta in Genesim | 174 | No | No | 0 | 0 |
| pta0022.pta010 | Athanasius of Alexandria | Apologia ad Constantium | 172 | No | No | 0 | 0 |
| tlg0085.tlg003 | Aeschylus | Prometheus Bound | 172 | Yes | Yes | 1 | 1 |
| tlg1269.tlg002 | Cleanthes | Testimonia et Fragmenta | 172 | No | No | 0 | 0 |
| tlg9007.tlg001 | Appendix Proverbiorum | Appendix Proverbiorum | 171 | No | No | 0 | 0 |
| tlg0007.tlg039 | Plutarch | Crassus | 170 | Yes | Yes | 1 | 1 |
| tlg0057.tlg006 | Galen | De constitutione artis medicae ad Patrophilum | 170 | No | No | 0 | 0 |
| tlg1443.tlg001 | Ignatius of Antioch | Epistulae vii genuinae | 169 | Yes | Yes | 1 | 1 |
| tlg0018.tlg003 | Philo Judaeus | De Cherubim | 169 | Yes | Yes | 1 | 1 |
| tlg0007.tlg015 | Plutarch | Alcibiades | 169 | Yes | Yes | 1 | 1 |
| tlg0010.tlg011 | Isocrates | Panegyricus | 169 | Yes | Yes | 1 | 1 |
| tlg0731.tlg001 | Adamantius Judaeus | Physiognomonica | 169 | No | No | 0 | 0 |
| tlg2003.tlg001 | Julian, Emperor of Rome | Panegyric in Honor of the Emperor Constantinus | 168 | No | No | 0 | 0 |
| tlg2042.tlg010 | Origen | Fragmenta In Jeremiam (In Catenis) | 168 | No | No | 0 | 0 |
| tlg2042.tlg007 | Origen | Exhortatio ad martyrium | 167 | No | No | 0 | 0 |
| tlg0007.tlg091 | Plutarch | De Pythiae oraculis | 167 | Yes | Yes | 2 | 2 |
| tlg0057.tlg070 | Galen | De curandi ratione per venae sectionem | 167 | No | No | 0 | 0 |
| pta9999.pta072 | Bible | Epistula Pauli ad Ephesios | 167 | No | No | 0 | 0 |
| tlg0006.tlg001 | Euripides | Cyclops | 166 | Yes | Yes | 1 | 1 |
| tlg0082.tlg003 | Apollonius Dyscolus | De Conjuctionibus | 166 | No | No | 0 | 0 |
| tlg0022.tlg001 | Nicander of Colophon | Theriaca | 166 | No | No | 0 | 0 |
| tlg0527.tlg033 | Septuaginta | Sapientia Salomonis | 165 | No | No | 0 | 0 |
| tlg0007.tlg083 | Plutarch | Mulierum virtutes | 165 | Yes | Yes | 2 | 2 |
| tlg0057.tlg038 | Galen | De rebus boni malique suci | 165 | No | No | 0 | 0 |
| tlg4003.tlg001 | Marcianus, of Heraclea | Periplus maris exteri | 165 | No | No | 0 | 0 |
| tlg1320.tlg001 | Diogenes Babylonius | Testimonia et Fragmenta | 164 | No | No | 0 | 0 |
| tlg0007.tlg030 | Plutarch | Pyrrhus | 164 | Yes | Yes | 1 | 1 |
| tlg0552.tlg004 | Archimedes | De lineis spiralibus | 164 | No | No | 0 | 0 |
| tlg0559.tlg002 | Hero of Alexandria | De automatis | 164 | No | No | 0 | 0 |
| tlg0062.tlg012 | Lucian of Samosata | Verae historiae | 163 | Yes | Yes | 3 | 3 |
| pta0022.pta004 | Athanasius of Alexandria | De sententia Dionysii | 163 | No | No | 0 | 0 |
| tlg0059.tlg024 | Plato | Meno | 162 | Yes | Yes | 1 | 1 |
| tlg4102.tlg041 | Catenae (Novum Testamentum) | Catena in epistulam Petri i (catena Andreae) (e cod. Oxon. coll. nov. 58) | 161 | No | No | 0 | 0 |
| tlg0006.tlg019 | Euripides | Rhesus | 161 | Yes | Yes | 2 | 2 |
| pta9999.pta071 | Bible | Epistula Pauli ad Galatas | 160 | No | No | 0 | 0 |
| pta0001.pta003 | Severian of Gabala | In ascensionem domini nostri Iesu Christi et in principium Actorum | 160 | No | No | 0 | 0 |
| tlg0057.tlg083 | Galen | De praenotione ad Epigenem | 160 | No | No | 0 | 0 |
| tlg0530.tlg006 | Pseudo-Galen | Ad Gaurum quomodo animetur fetus | 159 | No | No | 0 | 0 |
| tlg2200.tlg00517 | Libanius | Declamatio 17 | 159 | No | No | 0 | 0 |
| tlg5023.tlg012 | Scholia in Euripidem | Scholia in Euripidis Troiades | 158 | No | No | 0 | 0 |
| tlg0057.tlg081 | Galen | Institutio logica | 158 | No | No | 0 | 0 |
| pta0001.pta042 | Severian of Gabala | In illud: Genimina viperarum | 158 | No | No | 0 | 0 |
| tlg0007.tlg079 | Plutarch | Septem sapientium convivium | 157 | Yes | Yes | 2 | 2 |
| tlg0033.tlg003 | Pindar | Nemean | 157 | Yes | Yes | 1 | 1 |
| tlg1799.tlg016 | Euclid | Fragmenta | 157 | No | No | 0 | 0 |
| tlg0007.tlg019 | Plutarch | Aemilius Paulus | 156 | Yes | Yes | 1 | 1 |
| tlg0614.tlg001 | Babrius | Fabulae Aesopeae | 156 | No | No | 0 | 0 |
| tlg2003.tlg017 | Julian, Emperor of Rome | Κατὰ Γαλιλαίων | 156 | No | No | 0 | 0 |
| tlg0007.tlg004 | Plutarch | Lycurgus | 156 | Yes | Yes | 1 | 1 |
| tlg0607.tlg001 | Aelius Theon | Προγυμνάσματα | 155 | No | No | 0 | 0 |
| tlg0007.tlg021 | Plutarch | Pelopidas | 155 | Yes | Yes | 1 | 1 |
| tlg0032.tlg004 | Xenophon | Symposium_Banquet | 155 | Yes | Yes | 1 | 1 |
| tlg0065.tlg001 | Scylax of Caryanda | Periplus Scylacis | 155 | No | No | 0 | 0 |
| tlg4102.tlg043 | Catenae (Novum Testamentum) | Catena in epistulam Joannis i (catena Andreae) (e cod. Oxon. coll. nov. 58) | 155 | No | No | 0 | 0 |
| tlg2018.tlg010 | Eusebius of Caesarea | De Theophania (Fragmenta) | 155 | No | No | 0 | 0 |
| tlg0074.tlg005 | Arrian | Tactica | 154 | No | No | 0 | 0 |
| tlg1205.tlg001 | Athenagoras | Legatio sive Supplicatio pro Christianis | 154 | No | No | 0 | 0 |
| tlg4034.tlg004 | Michael of Ephesus | In libros de animalium motione commentarium | 154 | No | No | 0 | 0 |
| tlg0014.tlg020 | Demosthenes | Against Leptines | 153 | Yes | Yes | 1 | 1 |
| tlg0062.tlg044 | Lucian of Samosata | Toxaris vel amicitia | 152 | Yes | Yes | 3 | 3 |
| tlg2042.tlg078 | Origen | Scholia in Lucam (fragmenta e cod. Venet. 28) | 152 | No | No | 0 | 0 |
| tlg2586.tlg001 | Menander Rhetor | Διαίρεσις τῶν ἐπιδεικτικῶν | 152 | No | No | 0 | 0 |
| tlg0548.tlg002 | Apollodorus | Epitome | 152 | Yes | Yes | 1 | 1 |
| tlg0007.tlg016 | Plutarch | Caius Marcius Coriolanus | 152 | Yes | Yes | 1 | 1 |
| tlg0057.tlg069 | Galen | De venae sectione adversus Erasistrateos Romae degentes | 151 | No | No | 0 | 0 |
| tlg0029.tlg004 | Dinarchus | Against Demosthenes | 151 | Yes | Yes | 1 | 1 |
| tlg4102.tlg040 | Catenae (Novum Testamentum) | Catena In Epistulam Jacobi (Catena Andreae) | 151 | No | No | 0 | 0 |
| tlg0007.tlg002 | Plutarch | Romulus | 151 | Yes | Yes | 1 | 1 |
| tlg1766.tlg001 | Tatianus | Oratio ad Graecos | 151 | No | No | 0 | 0 |
| tlg0527.tlg019 | Septuaginta | Esther | 150 | Yes | Yes | 1 | 1 |
| tlg1701.tlg001 | Testamentum Abrahae | Testamentum Abrahae (recensio A) | 150 | No | No | 0 | 0 |
| tlg0284.tlg054 | Aristides, Aelius | Orationes 54 | 149 | No | No | 0 | 0 |
| tlg0007.tlg018 | Plutarch | Timoleon | 149 | Yes | Yes | 1 | 1 |
| tlg0086.tlg048 | Aristotle | Divisiones Aristoteleae | 149 | No | No | 0 | 0 |
| tlg0057.tlg096 | Galen | De Humero iis Modis Prolapso quos Hippocrates non Vidit | 149 | No | No | 0 | 0 |
| tlg0007.tlg038 | Plutarch | Nicias | 148 | Yes | Yes | 1 | 1 |
| pta0001.pta011 | Severian of Gabala | De serpente homilia | 148 | No | No | 0 | 0 |
| tlg0007.tlg140 | Plutarch | Adversus Coloten | 148 | Yes | Yes | 1 | 1 |
| tlg0007.tlg139 | Plutarch | Non Posse Suaviter Vivi Secundum Epicurum | 148 | Yes | Yes | 1 | 1 |
| tlg2022.tlg010 | Gregory of Nazianzus | De Filio (Orat. 30) | 148 | No | No | 0 | 0 |
| tlg0011.tlg003 | Sophocles | Ajax | 147 | Yes | Yes | 1 | 1 |
| tlg0031.tlg006 | New Testament | Romans_Epistle to the Romans_Letter to the Romans | 146 | Yes | Yes | 1 | 1 |
| tlg0719.tlg001 | Aretaeus of Cappadocia | De causis et signis acutorum morborum libri duo | 146 | No | No | 0 | 0 |
| tlg0057.tlg051 | Galen | De tremore, palpitatione, convulsione et rigore | 146 | No | No | 0 | 0 |
| tlg4019.tlg001 | Olympiodorus | Prolegomena | 145 | No | No | 0 | 0 |
| tlg0530.tlg005 | Pseudo-Galen | De fasciis | 145 | No | No | 0 | 0 |
| tlg0284.tlg049 | Aristides, Aelius | Orationes 49 | 144 | No | No | 0 | 0 |
| tlg0007.tlg123 | Plutarch | De Heroditi malignate | 144 | Yes | Yes | 1 | 1 |
| tlg0081.tlg013 | Dionysius of Halicarnassus | De compositione verborum (epitome) | 143 | No | No | 0 | 0 |
| tlg2200.tlg00544 | Libanius | Declamatio 44 | 143 | No | No | 0 | 0 |
| tlg1325.tlg001 | Diogenes Sinopensis Epistulae | Epistulae | 143 | No | No | 0 | 0 |
| tlg1402.tlg001 | Hephaestion | Enchridion de Metris | 142 | No | No | 0 | 0 |
| tlg0007.tlg007 | Plutarch | Solon | 142 | Yes | Yes | 1 | 1 |
| tlg0007.tlg117 | Plutarch | An seni respublica gerenda sit | 142 | Yes | Yes | 2 | 2 |
| tlg0007.tlg121 | Plutarch | Vitae decem oratorum | 142 | Yes | Yes | 2 | 2 |
| tlg0007.tlg022 | Plutarch | Marcellus | 142 | Yes | Yes | 1 | 1 |
| pta9999.pta085 | Bible | Epistula Ioannis I | 141 | No | No | 0 | 0 |
| tlg1595.tlg370 | Philodemus | Volumina Rhetorica | 141 | No | No | 0 | 0 |
| tlg2200.tlg00506 | Libanius | Declamatio 6 | 141 | No | No | 0 | 0 |
| tlg2022.tlg009 | Gregory of Nazianzus | De Filio (Orat. 29) | 140 | No | No | 0 | 0 |
| tlg2200.tlg00513 | Libanius | Declamatio 13 | 140 | No | No | 0 | 0 |
| pta0001.pta004 | Severian of Gabala | De spiritu sancto | 139 | No | No | 0 | 0 |
| tlg0007.tlg052 | Plutarch | Tiberius and Caius Gracchus | 139 | Yes | Yes | 1 | 1 |
| tlg1487.tlg001 | Maximus, Astrologus | Περὶ καταρχῶν_Carminum de actionum auspiciis reliquiae | 139 | No | No | 0 | 0 |
| tlg0551.tlg008 | Appianus of Alexandria | Hannibalic War | 139 | Yes | Yes | 1 | 1 |
| tlg0018.tlg028 | Philo Judaeus | De Vita Contemplativa | 139 | Yes | Yes | 1 | 1 |
| tlg2035.tlg117 | Athanasius | Oratio quarta contra Arianos [Sp.] | 138 | No | No | 0 | 0 |
| tlg0007.tlg024 | Plutarch | Aristides | 138 | Yes | Yes | 1 | 1 |
| tlg0086.tlg006 | Aristotle | Categoriae | 138 | No | No | 0 | 0 |
| tlg0555.tlg006 | Clement of Alexandria | Quis dives salvetur | 138 | No | No | 0 | 0 |
| tlg0093.tlg009 | Theophrastus | Characters | 138 | No | No | 0 | 0 |
| tlg2200.tlg00530 | Libanius | Declamatio 30 | 138 | No | No | 0 | 0 |
| tlg0014.tlg062 | Demosthenes | Exordia | 136 | Yes | Yes | 1 | 1 |
| tlg0031.tlg007 | New Testament | 1 Corinthians_First Corinthians_First Epistle to the Corinthians_First Letter to the Corinthians | 136 | Yes | Yes | 1 | 1 |
| tlg0010.tlg020 | Isocrates | To Philip | 135 | Yes | Yes | 1 | 1 |
| tlg0007.tlg134 | Plutarch | De animae procreatione in Timaeo | 135 | Yes | Yes | 1 | 1 |
| tlg0627.tlg026 | Hippocrates | De locis in homine | 135 | No | No | 0 | 0 |
| tlg0007.tlg032 | Plutarch | Lysander | 135 | Yes | Yes | 1 | 1 |
| pta9999.pta020 | Bible | Esther | 135 | No | No | 0 | 0 |
| tlg0057.tlg027 | Galen | Quod animi mores corporis temperamenta sequantur | 135 | No | No | 0 | 0 |
| tlg0007.tlg010 | Plutarch | Themistocles | 135 | Yes | Yes | 1 | 1 |
| tlg0032.tlg014 | Xenophon | On Hunting | 135 | Yes | Yes | 1 | 1 |
| pta9999.pta082 | Bible | Epistula Iacobi | 134 | No | No | 0 | 0 |
| tlg0007.tlg025 | Plutarch | Marcus Cato | 134 | Yes | Yes | 1 | 1 |
| tlg0284.tlg048 | Aristides, Aelius | Orationes 48 | 134 | No | No | 0 | 0 |
| tlg0020.tlg001 | Hesiod | Theogony | 133 | Yes | Yes | 1 | 1 |
| tlg4102.tlg023 | Catenae (Novum Testamentum) | Catena In Epistulam I Ad Thessalonicenses (Typus Parisinus) | 133 | No | No | 0 | 0 |
| tlg0007.tlg077 | Plutarch | De tuenda sanitate praecepta | 133 | Yes | Yes | 2 | 2 |
| tlg0007.tlg097 | Plutarch | De fraterno amore | 132 | Yes | Yes | 2 | 2 |
| tlg2042.tlg044 | Origen | Fragmenta in Psalmos 1-150 [Dub.] | 132 | No | No | 0 | 0 |
| tlg4102.tlg024 | Catenae (Novum Testamentum) | Catena In Epistulam II Ad Thessalonicenses (Typus Parisinus) | 131 | No | No | 0 | 0 |
| tlg0087.tlg022 | Aelius Herodianus | Περὶ τῶν εἰς μι | 131 | No | No | 0 | 0 |
| tlg2042.tlg073 | Origen | Homiliae in Job (fragmenta in catenis, typus II) | 131 | No | No | 0 | 0 |
| tlg0061.tlg001 | Pseudo-Lucian | Asinus | 130 | Yes | Yes | 1 | 1 |
| tlg0059.tlg025 | Plato | Greater Hippias_Hippias Major | 130 | Yes | Yes | 1 | 1 |
| tlg0014.tlg059 | Demosthenes | Theomnestus and Apollodorus Against Neaera | 130 | Yes | Yes | 1 | 1 |
| tlg5023.tlg011 | Scholia in Euripidem | Scholia in Euripidis Rhesum | 130 | No | No | 0 | 0 |
| tlg0592.tlg005 | Hermogenes | Περὶ μεθόδου δεινότητος [Sp.] | 130 | No | No | 0 | 0 |
| pta9999.pta083 | Bible | Epistula Petri I | 129 | No | No | 0 | 0 |
| tlg0062.tlg069 | Lucian of Samosata | Dialogi meretricii | 129 | Yes | Yes | 2 | 2 |
| pta0001.pta020 | Severian of Gabala | In incarnationem domini | 128 | No | No | 0 | 0 |
| tlg0007.tlg013 | Plutarch | Fabius Maximus | 128 | Yes | Yes | 1 | 1 |
| tlg0062.tlg068 | Lucian of Samosata | Dialogi deorum | 128 | Yes | Yes | 2 | 2 |
| tlg0007.tlg049 | Plutarch | Phocion | 128 | Yes | Yes | 1 | 1 |
| pta9999.pta025 | Bible | Machabaeorum III | 127 | No | No | 0 | 0 |
| tlg2200.tlg00516 | Libanius | Declamatio 16 | 127 | No | No | 0 | 0 |
| tlg0010.tlg017 | Isocrates | On the Peace | 127 | Yes | Yes | 1 | 1 |
| tlg0057.tlg094 | Galen | Adversus ea quae Juliano in Hippocratis Aphorismos enuntiata sunt | 127 | No | No | 0 | 0 |
| pta0001.pta036 | Severian of Gabala | In Noe et filios eius, de cherubim et in propthetam Oseam | 127 | No | No | 0 | 0 |
| pta9999.pta039 | Bible | Psalmi Salomonis | 126 | No | No | 0 | 0 |
| pta9999.pta022 | Bible | Tobias | 126 | No | No | 0 | 0 |
| tlg0007.tlg001 | Plutarch | Theseus | 126 | Yes | Yes | 1 | 1 |
| tlg0028.tlg005 | Antiphon | On the murder of Herodes | 126 | Yes | Yes | 1 | 1 |
| tlg0057.tlg022 | Galen | De foetuum formatione | 125 | No | No | 0 | 0 |
| tlg2200.tlg00543 | Libanius | Declamatio 43 | 125 | No | No | 0 | 0 |
| tlg0084.tlg001 | Dionysius Periegetes | Orbis Descriptio | 125 | No | No | 0 | 0 |
| tlg0007.tlg087 | Plutarch | De Alexandri magni fortuna aut virtute | 125 | Yes | Yes | 2 | 2 |
| tlg4102.tlg006 | Catenae (Novum Testamentum) | Supplementum et varietas lectionis ad catenam in evangelium sancti Lucae (e cod. Oxon. Bodl. Laud. 33) | 124 | No | No | 0 | 0 |
| pta0001.pta062 | Severian of Gabala | In cosmogoniam homilia 6 | 124 | No | No | 0 | 0 |
| tlg0086.tlg023 | Aristotle | Mechanica | 124 | No | No | 0 | 0 |
| tlg0552.tlg010 | Archimedes | Ad Eratosthenem methodus | 124 | No | No | 0 | 0 |
| tlg2003.tlg007 | Julian, Emperor of Rome | To the Cynic Heracleios | 123 | No | No | 0 | 0 |
| tlg0007.tlg005 | Plutarch | Numa | 123 | Yes | Yes | 1 | 1 |
| tlg0086.tlg015 | Aristotle | De animalium incessu | 123 | No | No | 0 | 0 |
| pta0001.pta009 | Severian of Gabala | In illud: In qua potestate haec facis | 123 | No | No | 0 | 0 |
| tlg2018.tlg003 | Eusebius of Caesarea | De Martyribus Palaestinae (Recensio Brevior) | 122 | No | No | 0 | 0 |
| tlg1216.tlg001 | Barnabae epistula | Barnabae epistula | 122 | Yes | Yes | 1 | 1 |
| tlg0007.tlg084b | Plutarch | Quaestiones Graecae | 122 | Yes | Yes | 2 | 2 |
| tlg1205.tlg002 | Athenagoras | De Resurrectione | 122 | No | No | 0 | 0 |
| tlg2003.tlg012 | Julian, Emperor of Rome | Misopogon | 121 | No | No | 0 | 0 |
| tlg2042.tlg074 | Origen | Excerpta in Psalmos [Dub.] | 121 | No | No | 0 | 0 |
| tlg0057.tlg013 | Galen | De venarum arteriarumque dissectione | 121 | No | No | 0 | 0 |
| tlg0094.tlg002 | Pseudo-Plutarch | De musica | 121 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00526 | Libanius | Declamatio 26 | 121 | No | No | 0 | 0 |
| pta0001.pta018 | Severian of Gabala | In Chananaeam et Pharaonem | 121 | No | No | 0 | 0 |
| tlg0627.tlg025 | Hippocrates | De affectionibus | 121 | No | No | 0 | 0 |
| tlg0564.tlg001 | Rufus of Ephesus | De renum et vesicae affectionibus | 121 | No | No | 0 | 0 |
| tlg0637.tlg001 | Socraticorum Epistulae | Epistulae | 121 | No | No | 0 | 0 |
| tlg2200.tlg00462 | Libanius | Oratio 62 | 120 | No | No | 0 | 0 |
| tlg2034.tlg006 | Porphyrius | Isagoge Sive Quinque Voces | 120 | No | No | 0 | 0 |
| pta9999.pta077 | Bible | Epistula Pauli ad Timotheum I | 120 | No | No | 0 | 0 |
| tlg0627.tlg002 | Hippocrates | De aere, aquis, locis | 120 | No | No | 0 | 0 |
| tlg0059.tlg002 | Plato | Apology | 120 | Yes | Yes | 1 | 1 |
| tlg0057.tlg028 | Galen | De propriorum animi cuiuslibet affectuum dignotione et curatione | 120 | No | No | 0 | 0 |
| tlg0732.tlg003 | Alexander of Aphrodisias | De febribus [Sp.] | 119 | No | No | 0 | 0 |
| pta0001.pta031 | Severian of Gabala | In illud: Pater, transeat a me calix iste | 119 | No | No | 0 | 0 |
| tlg0059.tlg018 | Plato | Charmides | 119 | Yes | Yes | 1 | 1 |
| tlg0031.tlg019 | New Testament | Hebrews_To the Hebrews_Letter to the Hebrews_Epistle to the Hebrews | 119 | Yes | Yes | 1 | 1 |
| tlg0057.tlg093 | Galen | Adversus Lycum | 119 | No | No | 0 | 0 |
| pta9999.pta074 | Bible | Epistula Pauli ad Colossenses | 119 | No | No | 0 | 0 |
| tlg0055.tlg001 | Themistocles | Epistulae | 118 | No | No | 0 | 0 |
| tlg0552.tlg008 | Archimedes | De corporibus fluitantibus | 118 | No | No | 0 | 0 |
| tlg0007.tlg096 | Plutarch | De Tranquillitate Animi | 118 | Yes | Yes | 2 | 2 |
| tlg0059.tlg019 | Plato | Laches | 118 | Yes | Yes | 1 | 1 |
| tlg1463.tlg001 | Liber Enoch | Apocalypsis Enochi | 118 | No | No | 0 | 0 |
| tlg0062.tlg045 | Lucian of Samosata | De saltatione | 117 | Yes | Yes | 2 | 2 |
| pta9999.pta073 | Bible | Epistula Pauli ad Philippenses | 117 | No | No | 0 | 0 |
| tlg0061.tlg002 | Pseudo-Lucian | Amores | 116 | No | No | 0 | 0 |
| tlg0555.tlg007 | Clement of Alexandria | Excerpta ex Theodoto | 116 | No | No | 0 | 0 |
| tlg0284.tlg053 | Aristides, Aelius | Orationes 53 | 116 | No | No | 0 | 0 |
| pta9999.pta032 | Bible | Odae | 116 | No | No | 0 | 0 |
| tlg5022.tlg004 | Scholia in Euclidem | Scholia in opticorum recensionem Theonis (scholia vetera) | 115 | No | No | 0 | 0 |
| tlg0062.tlg030 | Lucian of Samosata | De parasito sive artem esse parasiticam | 115 | Yes | Yes | 2 | 2 |
| pta9999.pta050 | Bible | Zacharias | 114 | No | No | 0 | 0 |
| tlg2200.tlg00536 | Libanius | Declamatio 36 | 114 | No | No | 0 | 0 |
| pta0001.pta014 | Severian of Gabala | In illud: Pone manum tuam | 113 | No | No | 0 | 0 |
| tlg0719.tlg004 | Aretaeus of Cappadocia | De curatione diuturnorum morborum libri duo | 113 | No | No | 0 | 0 |
| pta0001.pta060 | Severian of Gabala | In cosmogoniam homilia 4 | 113 | No | No | 0 | 0 |
| tlg1548.tlg001 | Oenomaus of Gadara | Fragmenta | 113 | No | No | 0 | 0 |
| tlg0057.tlg012 | Galen | De ossibus ad tirones | 112 | No | No | 0 | 0 |
| tlg2200.tlg00454 | Libanius | Oratio 54 | 112 | No | No | 0 | 0 |
| tlg0284.tlg014 | Aristides, Aelius | Orationes 14 | 112 | No | No | 0 | 0 |
| pta0001.pta050 | Severian of Gabala | De caeco nato | 112 | No | No | 0 | 0 |
| tlg0655.tlg001 | Parthenius of Nicaea | Narrationes Amatoriae | 111 | No | No | 0 | 0 |
| tlg4102.tlg035 | Catenae (Novum Testamentum) | Catena In Epistulam II Ad Timotheum (E Cod. Paris. Coislin. 204) | 111 | No | No | 0 | 0 |
| tlg0527.tlg046 | Septuaginta | Zacharias | 111 | Yes | Yes | 1 | 1 |
| tlg0647.tlg001 | Tryphiodorus | The Taking of Ilios | 111 | No | No | 0 | 0 |
| tlg0022.tlg002 | Nicander of Colophon | Alexipharmaca | 111 | No | No | 0 | 0 |
| pta9999.pta034 | Bible | Ecclesiastes | 111 | No | No | 0 | 0 |
| tlg0032.tlg009 | Xenophon | Agesilaus | 111 | Yes | Yes | 1 | 1 |
| pta0001.pta002 | Severian of Gabala | De paenitentia et compunctione | 111 | No | No | 0 | 0 |
| tlg0627.tlg024b | Hippocrates | De natura pueri | 110 | No | No | 0 | 0 |
| tlg0081.tlg003 | Dionysius of Halicarnassus | De Lysia | 110 | No | No | 0 | 0 |
| tlg0093.tlg003 | Theophrastus | De sensu et sensibilibus | 110 | No | No | 0 | 0 |
| tlg0007.tlg064 | Plutarch | Artaxerxes | 109 | Yes | Yes | 1 | 1 |
| tlg0007.tlg101 | Plutarch | De Garrulitate | 109 | Yes | Yes | 2 | 2 |
| tlg0057.tlg029 | Galen | De animi cuiuslibet peccatorum dignotione et curatione | 109 | No | No | 0 | 0 |
| tlg0550.tlg001 | Apollonius of Perga | Conica | 109 | No | No | 0 | 0 |
| pta0001.pta019 | Severian of Gabala | In dictum apostoli: Non quod volo facio | 109 | No | No | 0 | 0 |
| tlg1799.tlg011 | Euclid | Catoptrica (recensio Theonis?) | 109 | No | No | 0 | 0 |
| tlg0062.tlg038 | Lucian of Samosata | Alexander | 109 | Yes | Yes | 2 | 2 |
| tlg0062.tlg025 | Lucian of Samosata | Piscator | 108 | Yes | Yes | 2 | 2 |
| tlg0086.tlg041 | Aristotle | De sensu et sensibilibus | 108 | No | No | 0 | 0 |
| pta0001.pta061 | Severian of Gabala | In cosmogoniam homilia 5 | 108 | No | No | 0 | 0 |
| tlg0007.tlg067 | Plutarch | De liberis educandis | 108 | Yes | Yes | 2 | 2 |
| tlg1692.tlg005 | Speusippus | Fragmenta | 108 | No | No | 0 | 0 |
| pta9999.pta075 | Bible | Epistula Pauli ad Thessalonicenses I | 108 | No | No | 0 | 0 |
| tlg0007.tlg094 | Plutarch | De Virtute Morali | 108 | Yes | Yes | 2 | 2 |
| tlg0057.tlg041 | Galen | De morborum differentiis | 108 | No | No | 0 | 0 |
| tlg0087.tlg012 | Aelius Herodianus | Περὶ ὀνομάτων | 107 | No | No | 0 | 0 |
| pta0001.pta037 | Severian of Gabala | In Iudaeos et Graecos | 107 | No | No | 0 | 0 |
| tlg0527.tlg025 | Septuaginta | Machabaeorum iii | 107 | No | No | 0 | 0 |
| tlg0062.tlg053 | Lucian of Samosata | Quomodo historia conscribenda sit | 107 | Yes | Yes | 2 | 2 |
| tlg0062.tlg018 | Lucian of Samosata | Juppiter Tragoedus | 107 | Yes | Yes | 3 | 3 |
| tlg0057.tlg043 | Galen | De symptomatum differentiis | 106 | No | No | 0 | 0 |
| tlg0057.tlg086 | Galen | In Hippocratis vel Polybi Opus de Salubri Victus Ratione Privatorum Commentarius | 106 | No | No | 0 | 0 |
| pta0040.pta001 | Anonymus (Pseudo-John Chrysostom / Pseudo-Basil of Caesarea) | Homilia de sancta dominica | 106 | Yes | Yes | 1 | 1 |
| tlg2003.tlg011 | Julian, Emperor of Rome | Hymn to King Helios Dedicated to Sallust | 106 | No | No | 0 | 0 |
| tlg0007.tlg054 | Plutarch | Demosthenes | 106 | Yes | Yes | 1 | 1 |
| tlg4024.tlg002 | Agathias Scholasticus | Epigrammata | 106 | No | No | 0 | 0 |
| tlg0059.tlg020 | Plato | Lysis | 106 | Yes | Yes | 1 | 1 |
| tlg0527.tlg035 | Septuaginta | Psalmi Salomonis | 106 | No | No | 0 | 0 |
| pta0001.pta034 | Severian of Gabala | De centurione et contra Manichaeos et Apolinaristas | 105 | No | No | 0 | 0 |
| pta0001.pta006 | Severian of Gabala | In psalmum 96 | 105 | No | No | 0 | 0 |
| tlg2042.tlg086 | Origen | Homiliae in Job (fragmenta in catenis, typus I+II) (e codd. Vat.) | 105 | No | No | 0 | 0 |
| tlg0638.tlg006 | Philostratus the Athenian | Epistulae et dialexeis | 105 | No | No | 0 | 0 |
| tlg0077.tlg001 | Stadiasmus Magni Maris | Stadiasmus Magni Maris | 105 | No | No | 0 | 0 |
| tlg0552.tlg005 | Archimedes | De planorum aequilibriis | 104 | No | No | 0 | 0 |
| tlg0057.tlg030 | Galen | De atra bile | 104 | No | No | 0 | 0 |
| tlg1553.tlg001 | Palaiphatos | De Incredibilibus | 104 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00531 | Libanius | Declamatio 31 | 104 | No | No | 0 | 0 |
| tlg0057.tlg049 | Galen | Adversus eos qui de typis scripserunt vel de circuitibus | 104 | No | No | 0 | 0 |
| tlg0007.tlg095 | Plutarch | De cohibenda ira | 104 | Yes | Yes | 2 | 2 |
| tlg2200.tlg00533 | Libanius | Declamatio 33 | 104 | No | No | 0 | 0 |
| tlg0094.tlg001 | Pseudo-Plutarch | De Fluviis | 104 | Yes | Yes | 2 | 2 |
| tlg2200.tlg00542 | Libanius | Declamatio 42 | 103 | No | No | 0 | 0 |
| pta0001.pta025 | Severian of Gabala | De sigillis sermo | 103 | No | No | 0 | 0 |
| tlg0007.tlg042 | Plutarch | Sertorius | 103 | Yes | Yes | 1 | 1 |
| tlg0086.tlg029 | Aristotle | Economics | 103 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00515 | Libanius | Declamatio 15 | 103 | No | No | 0 | 0 |
| tlg0057.tlg019 | Galen | De Victu Attenuante_De victu attenuante | 103 | No | No | 0 | 0 |
| tlg0527.tlg021 | Septuaginta | Tobias (Cod. Vaticanus + Cod. Alexandrinus) | 103 | No | No | 0 | 0 |
| tlg2200.tlg00532 | Libanius | Declamatio 32 | 103 | No | No | 0 | 0 |
| pta0001.pta040 | Severian of Gabala | De caeco et Zacchaeo | 103 | No | No | 0 | 0 |
| tlg0062.tlg033 | Lucian of Samosata | De mercede | 103 | Yes | Yes | 2 | 2 |
| tlg0057.tlg004 | Galen | De sectis ad eos qui introducuntur | 102 | No | No | 0 | 0 |
| tlg2200.tlg00430 | Libanius | Oratio 30 | 102 | No | No | 0 | 0 |
| tlg0032.tlg013 | Xenophon | On the Art of Horsemanship | 102 | Yes | Yes | 1 | 1 |
| tlg0284.tlg026 | Aristides, Aelius | Orationes 26 | 101 | No | No | 0 | 0 |
| tlg2200.tlg00512 | Libanius | Declamatio 12 | 101 | No | No | 0 | 0 |
| tlg9006.tlg016 | Gregory II, of Cyprus, Patriarch of Constantinople | Declamatio de Atheniensium defensio (ad Libanii declamationem antilogia) | 101 | No | No | 0 | 0 |
| tlg0007.tlg090 | Plutarch | De E apud Delphos | 101 | Yes | Yes | 2 | 2 |
| tlg0627.tlg004 | Hippocrates | De diaeta in morbis acutis | 101 | No | No | 0 | 0 |
| tlg0540.tlg012 | Lysias | Against Eratosthenes_Against Eratosthenes, who had been One of the Thirty: Spoken by Lysias Himself | 101 | Yes | Yes | 1 | 1 |
| tlg0733.tlg001 | Cassius Iatrosophista | Quaestiones medicae et problemata physica | 101 | No | No | 0 | 0 |
| pta0001.pta023 | Severian of Gabala | Contra Iudaeos in serpentem aeneum | 101 | No | No | 0 | 0 |
| pta0001.pta008 | Severian of Gabala | Homilia de legislatore | 100 | No | No | 0 | 0 |
| tlg0068.tlg001 | Pseudo-Scymnus | Ad Nicomedem regem, vv. 1-980 | 100 | No | No | 0 | 0 |
| tlg0057.tlg042 | Galen | De causis morborum | 100 | No | No | 0 | 0 |
| tlg1486.tlg001 | Matron of Pitana | Convivium Atticum | 100 | No | No | 0 | 0 |
| tlg2003.tlg002 | Julian, Emperor of Rome | Panegyric on the Empress Eusebia | 99 | No | No | 0 | 0 |
| tlg0559.tlg016 | Hero of Alexandria | Liber geeponicus [Sp.] | 99 | No | No | 0 | 0 |
| tlg0010.tlg016 | Isocrates | Archidamus | 99 | Yes | Yes | 1 | 1 |
| tlg0057.tlg068 | Galen | De venae sectione adversus Erasistratum | 99 | No | No | 0 | 0 |
| tlg2003.tlg010 | Julian, Emperor of Rome | The Caesars | 99 | No | No | 0 | 0 |
| tlg2042.tlg076 | Origen | Scholia in Canticum canticorum | 99 | No | No | 0 | 0 |
| tlg0057.tlg058 | Galen | De pulsibus ad tirones | 99 | No | No | 0 | 0 |
| pta9999.pta040 | Bible | Osee | 99 | No | No | 0 | 0 |
| tlg0033.tlg004 | Pindar | Isthmean | 98 | Yes | Yes | 1 | 1 |
| tlg0007.tlg065 | Plutarch | Galba | 98 | Yes | Yes | 1 | 1 |
| tlg0007.tlg035 | Plutarch | Cimon | 98 | Yes | Yes | 1 | 1 |
| tlg0062.tlg022 | Lucian of Samosata | Timon | 98 | Yes | Yes | 2 | 2 |
| tlg1617.tlg001 | Marcus Antonius Polemon | Declamationes | 98 | No | No | 0 | 0 |
| tlg0556.tlg001 | Asclepiodotus | Tactica | 98 | No | No | 0 | 0 |
| pta0001.pta017 | Severian of Gabala | In illud: Quomodo scit litteras | 97 | No | No | 0 | 0 |
| tlg0086.tlg032 | Aristotle | Physiognomonica | 97 | No | No | 0 | 0 |
| tlg2200.tlg00546 | Libanius | Declamatio 46 | 97 | No | No | 0 | 0 |
| tlg0540.tlg013 | Lysias | Against Agoratus_Against Agoratus: In Pursuance of a Writ | 97 | Yes | Yes | 1 | 1 |
| tlg0074.tlg003 | Arrian | Cynegeticus | 97 | No | No | 0 | 0 |
| pta0001.pta029 | Severian of Gabala | In pretiosam et vivificam crucem | 97 | No | No | 0 | 0 |
| pta9999.pta078 | Bible | Epistula Pauli ad Timotheum II | 97 | No | No | 0 | 0 |
| tlg0007.tlg008 | Plutarch | Publicola | 97 | Yes | Yes | 1 | 1 |
| tlg0075.tlg001 | Pseudo-Arrianus | Anonymi (Arriani, ut fertur) periplus ponti Euxini | 97 | No | No | 0 | 0 |
| tlg0062.tlg031 | Lucian of Samosata | Philopseudes sive incredulus | 96 | Yes | Yes | 2 | 2 |
| pta0001.pta041 | Severian of Gabala | In illud: Quando ipsi subiciet omnia | 96 | No | No | 0 | 0 |
| tlg0057.tlg053 | Galen | De marcore | 95 | No | No | 0 | 0 |
| tlg0007.tlg133 | Plutarch | Platonicae quaestiones | 95 | Yes | Yes | 1 | 1 |
| tlg5022.tlg006 | Scholia in Euclidem | Scholia in Euclidis phaenomena | 95 | No | No | 0 | 0 |
| tlg2178.tlg001 | Cassius Longinus | Ars rhetorica | 95 | No | No | 0 | 0 |
| tlg0062.tlg034 | Lucian of Samosata | Anacharsis | 95 | Yes | Yes | 2 | 2 |
| tlg0627.tlg005 | Hippocrates | De diaeta acutorum (spurium) | 94 | No | No | 0 | 0 |
| tlg2200.tlg00525 | Libanius | Declamatio 25 | 93 | No | No | 0 | 0 |
| tlg0652.tlg001 | Philostratus Minor | Imagines | 93 | No | No | 0 | 0 |
| tlg1542.tlg001 | Numenius of Apamea | Fragmenta | 93 | No | No | 0 | 0 |
| tlg0559.tlg015 | Hero of Alexandria | Geodaesia [Sp.] | 92 | No | No | 0 | 0 |
| tlg2200.tlg00548 | Libanius | Declamatio 48 | 92 | No | No | 0 | 0 |
| pta0001.pta005 | Severian of Gabala | De Christo pastore et ove | 92 | No | No | 0 | 0 |
| tlg0527.tlg028 | Septuaginta | Odae | 91 | No | No | 0 | 0 |
| stoa0033a.tlg028 | Pseudo-Aristotle | De mundo | 91 | No | No | 0 | 0 |
| tlg0014.tlg025 | Demosthenes | Against Aristogeiton I | 91 | Yes | Yes | 1 | 1 |
| tlg0031.tlg008 | New Testament | 2 Corinthians_Second Corinthians_Second Epistle to the Corinthians_Second Letter to the Corinthians | 91 | Yes | Yes | 1 | 1 |
| tlg0020.tlg002 | Hesiod | Works and Days | 91 | Yes | Yes | 1 | 1 |
| tlg0007.tlg071 | Plutarch | Quomodo quis suos in virtute sentiat profectus | 91 | Yes | Yes | 2 | 2 |
| tlg0032.tlg008 | Xenophon | Hiero | 91 | Yes | Yes | 1 | 1 |
| tlg0007.tlg110 | Plutarch | De exilio | 91 | Yes | Yes | 1 | 1 |
| tlg0081.tlg004 | Dionysius of Halicarnassus | De Isocrate | 91 | No | No | 0 | 0 |
| tlg0071.tlg001 | Pseudo-Arrianus | Anonymi (Arriani, ut fertur) periplus maris Erythraei | 90 | No | No | 0 | 0 |
| tlg0062.tlg019 | Lucian of Samosata | Gallus | 90 | Yes | Yes | 3 | 3 |
| tlg2200.tlg00538 | Libanius | Declamatio 38 | 90 | No | No | 0 | 0 |
| tlg0627.tlg001 | Hippocrates | De prisca medicina | 90 | No | No | 0 | 0 |
| tlg0007.tlg028 | Plutarch | Titus Flamininus | 90 | Yes | Yes | 1 | 1 |
| tlg0062.tlg041 | Lucian of Samosata | De Syria dea | 90 | Yes | Yes | 1 | 1 |
| tlg0093.tlg005 | Theophrastus | De igne_On Fire | 90 | No | No | 0 | 0 |
| tlg1247.tlg001 | Cebes | Cebetis tabula | 90 | No | No | 0 | 0 |
| tlg0062.tlg026 | Lucian of Samosata | Bis accusatus sive tribunalia | 89 | Yes | Yes | 2 | 2 |
| tlg1181.tlg001 | Aristarchus of Samos | De magnitudinibus et distantiis solis et lunae | 89 | No | No | 0 | 0 |
| pta0001.pta007 | Severian of Gabala | In psalmum 95 | 89 | No | No | 0 | 0 |
| tlg0032.tlg012 | Xenophon | On the Cavalry Commander | 89 | Yes | Yes | 1 | 1 |
| tlg0059.tlg035 | Plato | Epinomis | 88 | Yes | Yes | 1 | 1 |
| tlg0087.tlg010 | Aelius Herodianus | Περὶ συντάξεως τῶν στοιχείων | 88 | No | No | 0 | 0 |
| tlg0057.tlg046 | Galen | De morborum temporibus | 88 | No | No | 0 | 0 |
| tlg0007.tlg027 | Plutarch | Philopoemen | 88 | Yes | Yes | 1 | 1 |
| tlg0014.tlg043 | Demosthenes | Against Macartatus | 88 | Yes | Yes | 1 | 1 |
| tlg2135.tlg001 | Alypius | Isagoge musica | 88 | No | No | 0 | 0 |
| tlg0014.tlg063 | Demosthenes | Letters | 88 | Yes | Yes | 1 | 1 |
| pta9999.pta084 | Bible | Epistula Petri II | 88 | No | No | 0 | 0 |
| tlg0059.tlg001 | Plato | Euthyphro | 88 | Yes | Yes | 1 | 1 |
| tlg0358.tlg002 | Nicomachus of Gerasa | Harmonicum enchiridion | 88 | No | No | 0 | 0 |
| tlg0007.tlg069 | Plutarch | De recta ratione audiendi | 87 | Yes | Yes | 2 | 2 |
| tlg0627.tlg003 | Hippocrates | Prognosticon | 87 | No | No | 0 | 0 |
| tlg2021.tlg003 | Epiphanius | Anacephalaeosis [Sp.] | 87 | No | No | 0 | 0 |
| pta0001.pta024 | Severian of Gabala | De sacrificiis Caini | 87 | No | No | 0 | 0 |
| pta0022.pta014 | Athanasius of Alexandria | Epistula ad Afros | 86 | No | No | 0 | 0 |
| tlg2200.tlg00547 | Libanius | Declamatio 47 | 86 | No | No | 0 | 0 |
| tlg0592.tlg001 | Hermogenes | Progymnasmata [Dub.] | 86 | No | No | 0 | 0 |
| tlg0057.tlg020 | Galen | De utilitate respirationis | 86 | No | No | 0 | 0 |
| tlg0559.tlg011 | Hero of Alexandria | De mensuris | 85 | No | No | 0 | 0 |
| tlg2022.tlg007 | Gregory of Nazianzus | Adversus Eunomianos (Orat. 27) | 85 | No | No | 0 | 0 |
| tlg2034.tlg002 | Porphyrius | Vita Pythagorae | 85 | No | No | 0 | 0 |
| tlg0284.tlg042 | Aristides, Aelius | Orationes 42 | 85 | No | No | 0 | 0 |
| tlg2042.tlg045 | Origen | Epistula ad Africanum | 85 | No | No | 0 | 0 |
| pta0001.pta016 | Severian of Gabala | In filium prodigum | 85 | No | No | 0 | 0 |
| tlg2200.tlg00509 | Libanius | Declamatio 9 | 85 | No | No | 0 | 0 |
| tlg0557.tlg002 | Epictetus | The Handbook_Encheiridion_Ἐγχειρίδιον | 85 | Yes | Yes | 2 | 2 |
| tlg0007.tlg041 | Plutarch | Eumenes | 85 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00452 | Libanius | Oratio 52 | 85 | No | No | 0 | 0 |
| tlg0627.tlg011 | Hippocrates | Vectiarius | 84 | No | No | 0 | 0 |
| tlg0086.tlg037 | Aristotle | De respiratione | 84 | No | No | 0 | 0 |
| tlg2200.tlg00442 | Libanius | Oratio 42 | 84 | No | No | 0 | 0 |
| tlg0086.tlg017 | Aristotle | De interpretatione | 83 | No | No | 0 | 0 |
| tlg2137.tlg001 | Gaudentius | Harmonica introductio | 83 | No | No | 0 | 0 |
| tlg0062.tlg065 | Lucian of Samosata | Navigium | 83 | Yes | Yes | 2 | 2 |
| tlg2003.tlg009 | Julian, Emperor of Rome | To the Uneducated Cynics | 83 | No | No | 0 | 0 |
| tlg0062.tlg021 | Lucian of Samosata | Icaromenippus | 83 | Yes | Yes | 2 | 2 |
| pta0001.pta059 | Severian of Gabala | In cosmogoniam homilia 3 | 83 | No | No | 0 | 0 |
| tlg9006.tlg001 | Gregory II, of Cyprus, Patriarch of Constantinople | Paroemiae | 83 | No | No | 0 | 0 |
| tlg0541.tlg042 | Menander | Sententiae (corresponds to version Men Ar I) (Greek) | 82 | No | No | 0 | 0 |
| tlg0086.tlg007 | Aristotle | De coloribus | 82 | No | No | 0 | 0 |
| tlg0057.tlg001 | Galen | Adhortatio ad artes addiscendas | 82 | No | No | 0 | 0 |
| tlg2040.tlg002 | Basil, Saint, Bishop of Caesarea | De legendis gentilium libris | 82 | No | No | 0 | 0 |
| tlg0017.tlg003 | Isaeus | On The Estate Of Pyrrhus | 82 | Yes | Yes | 1 | 1 |
| tlg1701.tlg002 | Testamentum Abrahae | Testamentum Abrahae (recensio B) | 82 | No | No | 0 | 0 |
| tlg2200.tlg008 | Libanius | Characteres Epistolici [Sp.] | 82 | No | No | 0 | 0 |
| tlg0284.tlg034 | Aristides, Aelius | Orationes 34 | 82 | No | No | 0 | 0 |
| tlg1147.tlg003 | Antiphon of Athens | Fragmenta | 82 | No | No | 0 | 0 |
| tlg0014.tlg045 | Demosthenes | Against Stephanus I | 82 | Yes | Yes | 1 | 1 |
| tlg0057.tlg023 | Galen | An in arteriis sanguis contineatur | 81 | No | No | 0 | 0 |
| tlg2200.tlg00550 | Libanius | Declamatio 50 | 81 | No | No | 0 | 0 |
| tlg2003.tlg008 | Julian, Emperor of Rome | Hymn to the Mother of the Gods | 81 | No | No | 0 | 0 |
| tlg2200.tlg00457 | Libanius | Oratio 57 | 81 | No | No | 0 | 0 |
| pta9999.pta041 | Bible | Amos | 80 | No | No | 0 | 0 |
| tlg0093.ogl001 | Theophrastus | De odoribus | 80 | No | No | 0 | 0 |
| tlg0527.tlg036 | Septuaginta | Osee | 80 | Yes | Yes | 1 | 1 |
| tlg4072.tlg003 | Eutocius | Commentarius in libros de planorum aequilibriis | 79 | No | No | 0 | 0 |
| tlg2200.tlg00503 | Libanius | Declamatio 3 | 79 | No | No | 0 | 0 |
| tlg0555.tlg005 | Clement of Alexandria | Eclogae propheticae | 79 | No | No | 0 | 0 |
| tlg0361.tlg001 | Cleonides | Introductio Harmonica | 79 | No | No | 0 | 0 |
| tlg0061.tlg003 | Pseudo-Lucian | Demosthenis encomium | 79 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00541 | Libanius | Declamatio 41 | 79 | No | No | 0 | 0 |
| tlg1264.tlg004 | Chrysippus | Fragmenta ad singulos libros relata | 79 | No | No | 0 | 0 |
| tlg0627.tlg007 | Hippocrates | De capitis vulneribus | 79 | No | No | 0 | 0 |
| tlg2200.tlg00510 | Libanius | Declamatio 10 | 79 | No | No | 0 | 0 |
| tlg2200.tlg00522 | Libanius | Declamatio 22 | 78 | No | No | 0 | 0 |
| tlg0284.tlg033 | Aristides, Aelius | Orationes 33 | 78 | No | No | 0 | 0 |
| tlg0032.tlg010 | Xenophon | Constitution of the Lacedaimonians | 78 | Yes | Yes | 1 | 1 |
| tlg0007.tlg085 | Plutarch | Parallela minora | 78 | Yes | Yes | 2 | 2 |
| tlg0007.tlg106 | Plutarch | De Se Ipsum Citra Invidiam Laudando | 78 | Yes | Yes | 1 | 1 |
| tlg0731.tlg003 | Adamantius Judaeus | Physiognomonica (epitome Matritensis) | 78 | No | No | 0 | 0 |
| tlg0086.tlg021 | Aristotle | De animalium motione | 77 | No | No | 0 | 0 |
| tlg0062.tlg015 | Lucian of Samosata | Symposium | 77 | Yes | Yes | 2 | 2 |
| pta0001.pta048 | Severian of Gabala | In Iob sermo 4 | 77 | No | No | 0 | 0 |
| tlg0627.tlg027 | Hippocrates | De morbo sacro | 77 | No | No | 0 | 0 |
| tlg0018.tlg012 | Philo Judaeus | De Sobrietate | 77 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00402 | Libanius | Oratio 2 | 77 | No | No | 0 | 0 |
| tlg0014.tlg022 | Demosthenes | Against Androtion | 77 | Yes | Yes | 1 | 1 |
| tlg1309.tlg001 | Dialexeis | Fragmenta | 76 | No | No | 0 | 0 |
| tlg0018.tlg007 | Philo Judaeus | De Gigantibus | 76 | Yes | Yes | 1 | 1 |
| tlg1750.tlg001 | Vitae Prophetarum | De prophetarum vita et obitu (Dorothei recensio) | 76 | No | No | 0 | 0 |
| tlg0014.tlg047 | Demosthenes | Against Evergus and Mnesibulus | 76 | Yes | Yes | 1 | 1 |
| pta0001.pta047 | Severian of Gabala | In Iob sermo 3 | 76 | No | No | 0 | 0 |
| tlg2200.tlg00514 | Libanius | Declamatio 14 | 76 | No | No | 0 | 0 |
| tlg2200.tlg00519 | Libanius | Declamatio 19 | 76 | No | No | 0 | 0 |
| tlg4102.tlg042 | Catenae (Novum Testamentum) | Catena in epistulam Petri ii (catena Andreae) (e cod. Oxon. coll. nov. 58) | 76 | No | No | 0 | 0 |
| tlg0081.tlg005 | Dionysius of Halicarnassus | De Isaeo | 76 | No | No | 0 | 0 |
| tlg0057.tlg031 | Galen | De usu pulsuum | 76 | No | No | 0 | 0 |
| tlg0074.tlg004 | Arrian | Periplus Ponti Euxini | 75 | No | No | 0 | 0 |
| tlg0010.tlg015 | Isocrates | Evagoras | 75 | Yes | Yes | 1 | 1 |
| tlg0010.tlg018 | Isocrates | Areopagiticus | 75 | Yes | Yes | 1 | 1 |
| tlg0041.tlg001 | Chionis Epistulae | Epistulae | 75 | No | No | 0 | 0 |
| tlg2200.tlg00539 | Libanius | Declamatio 39 | 75 | No | No | 0 | 0 |
| tlg0007.tlg127 | Plutarch | De primo frigido | 75 | Yes | Yes | 2 | 2 |
| tlg0062.tlg052 | Lucian of Samosata | Abdicatus | 75 | Yes | Yes | 2 | 2 |
| tlg0062.tlg055 | Lucian of Samosata | Saturnalia | 75 | Yes | Yes | 2 | 2 |
| tlg0086.tlg047 | Aristotle | De Xenophane, de Zenone, de Gorgia | 74 | No | No | 0 | 0 |
| tlg2200.tlg00431 | Libanius | Oratio 31 | 74 | No | No | 0 | 0 |
| tlg1188.tlg002 | Aristocles of Messene | Fragmenta | 74 | No | No | 0 | 0 |
| tlg0093.tlg010x02 | Theophrastus | De Ventis | 74 | No | No | 0 | 0 |
| tlg2200.tlg00433 | Libanius | Oratio 33 | 74 | No | No | 0 | 0 |
| tlg0093.tlg010x01 | Theophrastus | De Odoribus | 74 | No | No | 0 | 0 |
| pta0001.pta038 | Severian of Gabala | In illud: Secundum imaginem et similitudinem | 74 | No | No | 0 | 0 |
| tlg0559.tlg012 | Hero of Alexandria | Belopoeica | 73 | No | No | 0 | 0 |
| tlg1193.tlg001 | Ariston of Chios | Testimonia et Fragmenta | 73 | No | No | 0 | 0 |
| tlg0284.tlg024 | Aristides, Aelius | Orationes 24 | 73 | No | No | 0 | 0 |
| pta0001.pta057 | Severian of Gabala | In cosmogoniam homilia 1 | 73 | No | No | 0 | 0 |
| pta0001.pta030 | Severian of Gabala | Homilia de pace | 73 | No | No | 0 | 0 |
| tlg0028.tlg006 | Antiphon | On the Choreutes | 73 | Yes | Yes | 1 | 1 |
| tlg1271.tlg002 | Clemens Romanus (Clement of Rome) | Epistula II ad Corinthios | 73 | Yes | Yes | 1 | 1 |
| tlg0059.tlg014 | Plato | Alcibiades 2 | 73 | Yes | Yes | 1 | 1 |
| tlg0634.tlg001 | Xenocrates of Chalcedon | Fragmenta | 73 | No | No | 0 | 0 |
| tlg2200.tlg00535 | Libanius | Declamatio 35 | 72 | No | No | 0 | 0 |
| tlg0059.tlg026 | Plato | Lesser Hippias_Hippias Minor | 72 | Yes | Yes | 1 | 1 |
| tlg0007.tlg102 | Plutarch | De curiositate | 72 | Yes | Yes | 2 | 2 |
| tlg0319.tlg004 | Critias | Fragmenta | 72 | No | No | 0 | 0 |
| tlg2200.tlg00446 | Libanius | Oratio 46 | 72 | No | No | 0 | 0 |
| tlg2601.tlg001 | Tiberius Rhetor | De figuris Demosthenicis | 72 | No | No | 0 | 0 |
| tlg0059.tlg028 | Plato | Menexenus | 72 | Yes | Yes | 1 | 1 |
| tlg5023.tlg010 | Scholia in Euripidem | Vitae Euripidis | 72 | No | No | 0 | 0 |
| tlg4102.tlg046 | Catenae (Novum Testamentum) | Catena in epistulam Juda (catena Andreae) (e cod. Oxon. coll. nov. 58) | 72 | No | No | 0 | 0 |
| pta0001.pta058 | Severian of Gabala | In cosmogoniam homilia 2 | 71 | No | No | 0 | 0 |
| tlg0013.tlg004 | Homeric Hymns | Hymn 4 to Hermes | 71 | Yes | Yes | 1 | 1 |
| tlg0062.tlg067 | Lucian of Samosata | Dialogi Marini | 71 | Yes | Yes | 2 | 2 |
| tlg0551.tlg012 | Appianus of Alexandria | Illyrian Wars | 71 | Yes | Yes | 1 | 1 |
| tlg0537.tlg010 | Epicurus | Epistula ad Herodotum | 71 | No | No | 0 | 0 |
| tlg0087.tlg004 | Aelius Herodianus | Περὶ διχρόνων | 71 | No | No | 0 | 0 |
| tlg0007.tlg108 | Plutarch | De Fato | 71 | Yes | Yes | 1 | 1 |
| tlg0540.tlg002 | Lysias | Funeral Oration | 71 | Yes | Yes | 1 | 1 |
| tlg0059.tlg032 | Plato | Critias | 70 | Yes | Yes | 1 | 1 |
| tlg0057.tlg103 | Galen | De consuetudinibus | 70 | No | No | 0 | 0 |
| tlg0007.tlg125 | Plutarch | Quaestiones Naturales | 70 | Yes | Yes | 1 | 1 |
| tlg0062.tlg016 | Lucian of Samosata | Cataplus | 70 | Yes | Yes | 3 | 3 |
| tlg0284.tlg043 | Aristides, Aelius | Orationes 43 | 70 | No | No | 0 | 0 |
| tlg2200.tlg00448 | Libanius | Oratio 48 | 70 | No | No | 0 | 0 |
| pta9999.pta054 | Bible | Baruch | 70 | No | No | 0 | 0 |
| tlg2136.tlg001 | Bacchius Geron | Isagoge artis musicae | 70 | No | No | 0 | 0 |
| tlg0007.tlg078 | Plutarch | Conjugalia Praecepta | 70 | Yes | Yes | 2 | 2 |
| pta9999.pta055 | Bible | Threni seu Lamentationes | 70 | No | No | 0 | 0 |
| tlg0062.tlg042 | Lucian of Samosata | De Morte Peregrini | 70 | Yes | Yes | 2 | 2 |
| tlg2003.tlg005 | Julian, Emperor of Rome | Letter to the Senate and the People of Athens | 69 | No | No | 0 | 0 |
| tlg0626.tlg002 | Heraclitus of Ephesus | Fragmenta | 69 | No | No | 0 | 0 |
| tlg0081.tlg015 | Dionysius of Halicarnassus | Epistula ad Pompeium Geminum | 69 | No | No | 0 | 0 |
| tlg2049.tlg001 | Sallustius | De Deis et Mundo | 69 | No | No | 0 | 0 |
| tlg2200.tlg00502 | Libanius | Declamatio 2 | 69 | No | No | 0 | 0 |
| tlg0013.tlg003 | Homeric Hymns | Hymn 3 to Delian and Pythian Apollo | 69 | Yes | Yes | 1 | 1 |
| tlg0062.tlg024 | Lucian of Samosata | Vitarum auctio | 69 | Yes | Yes | 3 | 3 |
| tlg2200.tlg00537 | Libanius | Declamatio 37 | 69 | No | No | 0 | 0 |
| tlg0007.tlg086 | Plutarch | De fortuna Romanorum | 69 | Yes | Yes | 2 | 2 |
| tlg0017.tlg006 | Isaeus | On the Estate of Philoctemon | 69 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00521 | Libanius | Declamatio 21 | 69 | No | No | 0 | 0 |
| tlg0030.tlg003 | Hyperides | Against Athenogenes | 69 | Yes | Yes | 1 | 1 |
| tlg1803.tlg001 | Bruti Epistulae | Epistulae | 69 | No | No | 0 | 0 |
| tlg0026.tlg004 | Aeschines | Epistolae | 68 | No | No | 0 | 0 |
| pta9999.pta076 | Bible | Epistula Pauli ad Thessalonicenses II | 68 | No | No | 0 | 0 |
| tlg0007.tlg104 | Plutarch | De Vitioso Pudore | 68 | Yes | Yes | 1 | 1 |
| pta0001.pta001 | Severian of Gabala | De fide et lege naturae | 68 | No | No | 0 | 0 |
| tlg0552.tlg007 | Archimedes | Quadratura parabolae | 68 | No | No | 0 | 0 |
| tlg0062.tlg023 | Lucian of Samosata | Contemplantes | 68 | Yes | Yes | 2 | 2 |
| tlg0007.tlg080 | Plutarch | De Superstitione | 68 | Yes | Yes | 2 | 2 |
| tlg0059.tlg027 | Plato | Ion | 68 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00427 | Libanius | Oratio 27 | 67 | No | No | 0 | 0 |
| tlg0086.tlg043 | Aristotle | De spiritu | 67 | No | No | 0 | 0 |
| tlg0014.tlg058 | Demosthenes | Against Theocrines | 67 | Yes | Yes | 1 | 1 |
| pta0001.pta051 | Severian of Gabala | Encomium in sanctos martyres | 67 | No | No | 0 | 0 |
| tlg0284.tlg023 | Aristides, Aelius | Orationes 23 | 67 | No | No | 0 | 0 |
| tlg0527.tlg051 | Septuaginta | Threni seu Lamentationes | 67 | Yes | Yes | 1 | 1 |
| tlg0007.tlg088 | Plutarch | De gloria Atheniensium | 67 | Yes | Yes | 2 | 2 |
| tlg0527.tlg037 | Septuaginta | Amos | 66 | Yes | Yes | 1 | 1 |
| tlg2042.tlg013 | Origen | De Engastrimytho (Homilia In I Reg. [I Sam.] 28.3-25) | 66 | No | No | 0 | 0 |
| tlg5022.tlg003 | Scholia in Euclidem | Scholia in Euclidis optica (scholia vetera) | 66 | No | No | 0 | 0 |
| tlg1146.tlg001 | Antipater Tarsensis | Testimonia et Fragmenta | 66 | No | No | 0 | 0 |
| tlg4102.tlg036 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Titum (E Cod. Paris. Coislin. 204) | 66 | No | No | 0 | 0 |
| tlg0007.tlg066 | Plutarch | Otho | 66 | Yes | Yes | 1 | 1 |
| tlg0059.tlg003 | Plato | Crito | 66 | Yes | Yes | 1 | 1 |
| pta0022.pta015 | Athanasius of Alexandria | Tomus ad Antiochenos | 66 | No | No | 0 | 0 |
| tlg0014.tlg057 | Demosthenes | Against Eubulides | 65 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00520 | Libanius | Declamatio 20 | 65 | No | No | 0 | 0 |
| tlg0092.tlg001 | Anonymi Geographiae Expositio Compendiaria | Geographiae expositio compendiaria | 65 | No | No | 0 | 0 |
| tlg0014.tlg027 | Demosthenes | Against Aphobus I | 65 | Yes | Yes | 1 | 1 |
| tlg0013.tlg002 | Homeric Hymns | Hymn 2 to Demeter | 65 | Yes | Yes | 1 | 1 |
| tlg0014.tlg050 | Demosthenes | Apollodorus Against Polycles | 65 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00524 | Libanius | Declamatio 24 | 65 | No | No | 0 | 0 |
| tlg1750.tlg004 | Vitae Prophetarum | Index apostolorum discipulorumque Domini | 65 | No | No | 0 | 0 |
| tlg1805.tlg001 | Vitae Homeri | Vitae Herodotea | 65 | No | No | 0 | 0 |
| tlg2200.tlg00458 | Libanius | Oratio 58 | 65 | No | No | 0 | 0 |
| tlg0552.tlg006 | Archimedes | Arenarius | 65 | No | No | 0 | 0 |
| tlg0014.tlg010 | Demosthenes | Fourth Philippic_Philippic 4 | 64 | Yes | Yes | 1 | 1 |
| tlg0062.tlg007 | Lucian of Samosata | Nigrinus | 64 | Yes | Yes | 2 | 2 |
| tlg2200.tlg00447 | Libanius | Oratio 47 | 64 | No | No | 0 | 0 |
| tlg1210.tlg001 | Autolycus | De Sphaera Quae Movetur | 64 | No | No | 0 | 0 |
| tlg0533.tlg004 | Callimachus | Epigrams and Fragments | 64 | No | No | 0 | 0 |
| tlg0559.tlg004 | Hero of Alexandria | Mechanicorum fragmenta | 64 | No | No | 0 | 0 |
| tlg4081.tlg001 | Colluthus of Lycopolis | The Rape of Helen | 64 | No | No | 0 | 0 |
| tlg2034.tlg005 | Porphyrius | Ad Marcellam | 63 | No | No | 0 | 0 |
| pta0001.pta055 | Severian of Gabala | Oratio de exaltatione Crucis | 63 | No | No | 0 | 0 |
| tlg0057.tlg054 | Galen | De tumoribus praeter naturam | 63 | No | No | 0 | 0 |
| tlg2200.tlg00545 | Libanius | Declamatio 45 | 63 | No | No | 0 | 0 |
| tlg0057.tlg015 | Galen | De instrumento odoratus | 63 | No | No | 0 | 0 |
| tlg0627.tlg019 | Hippocrates | De natura hominis | 63 | No | No | 0 | 0 |
| tlg2200.tlg00518 | Libanius | Declamatio 18 | 63 | No | No | 0 | 0 |
| tlg0540.tlg019 | Lysias | On the Property of Aristophanes_On the Property of Aristophanes: Against the Treasury | 63 | Yes | Yes | 1 | 1 |
| tlg0081.tlg009 | Dionysius of Halicarnassus | De Dinarcho | 62 | No | No | 0 | 0 |
| tlg0017.tlg011 | Isaeus | On the Estate of Hagnias | 62 | Yes | Yes | 1 | 1 |
| pta9999.pta042 | Bible | Michaeas | 62 | No | No | 0 | 0 |
| tlg2200.tlg00529 | Libanius | Declamatio 29 | 62 | No | No | 0 | 0 |
| tlg0010.tlg002 | Isocrates | Against Callimachus | 62 | Yes | Yes | 1 | 1 |
| tlg0559.tlg014 | Hero of Alexandria | Fragmenta Heroniana | 62 | No | No | 0 | 0 |
| tlg0010.tlg014 | Isocrates | Nicocles or the Cyprians | 62 | Yes | Yes | 1 | 1 |
| tlg0010.tlg009 | Isocrates | Helen | 62 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00455 | Libanius | Oratio 55 | 62 | No | No | 0 | 0 |
| pta9999.pta079 | Bible | Epistula Pauli ad Titum | 62 | No | No | 0 | 0 |
| pta0001.pta027 | Severian of Gabala | In sanctam pentecosten | 62 | No | No | 0 | 0 |
| tlg0027.tlg004 | Andocides | Against Alcibiades | 62 | Yes | Yes | 1 | 1 |
| tlg0199.tlg002 | Bacchylides | Dithyrambs | 61 | Yes | Yes | 1 | 1 |
| tlg0017.tlg005 | Isaeus | On the Estate of Dicaeogenes | 61 | Yes | Yes | 1 | 1 |
| tlg0057.tlg014 | Galen | De nervorum dissectione | 61 | No | No | 0 | 0 |
| tlg0014.tlg009 | Demosthenes | Third Philippic_Philippic 3 | 61 | Yes | Yes | 1 | 1 |
| tlg1220.tlg001 | Batrachomyomachia | Batrachomyomachia | 61 | No | No | 0 | 0 |
| tlg0627.tlg038 | Hippocrates | De superfoetatione | 61 | No | No | 0 | 0 |
| tlg0014.tlg044 | Demosthenes | Against Leochares | 61 | Yes | Yes | 1 | 1 |
| tlg2042.tlg077 | Origen | Scholia in Matthaeum | 61 | No | No | 0 | 0 |
| tlg0014.tlg049 | Demosthenes | Apollodorus Against Timotheus | 61 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00511 | Libanius | Declamatio 11 | 61 | No | No | 0 | 0 |
| pta0001.pta026 | Severian of Gabala | In illud: in principium erat verbum | 61 | No | No | 0 | 0 |
| tlg1801.tlg001 | Parodica Anonyma | Incertorum fragmenta | 61 | No | No | 0 | 0 |
| pta0001.pta053 | Severian of Gabala | In accensionem domini | 61 | No | No | 0 | 0 |
| tlg0030.tlg005 | Hyperides | Against Demosthenes | 61 | Yes | Yes | 1 | 1 |
| tlg0014.tlg008 | Demosthenes | On the Chersonese | 60 | Yes | Yes | 1 | 1 |
| pta0001.pta012 | Severian of Gabala | Oratio in dedicationem pretiosae et uiuificae crucis | 60 | No | No | 0 | 0 |
| tlg0032.tlg011 | Xenophon | Ways and Means | 60 | Yes | Yes | 1 | 1 |
| pta9999.pta035 | Bible | Canticum | 60 | No | No | 0 | 0 |
| pta0001.pta049 | Severian of Gabala | De tribus pueris sermo | 60 | No | No | 0 | 0 |
| tlg0610.tlg001 | Alcidamas | Odysseus | 60 | No | No | 0 | 0 |
| tlg0284.tlg030 | Aristides, Aelius | Orationes 30 | 60 | No | No | 0 | 0 |
| tlg0062.tlg049 | Lucian of Samosata | Pseudologista | 60 | Yes | Yes | 1 | 1 |
| tlg0533.tlg018 | Callimachus | Hymn to Delos | 60 | No | No | 0 | 0 |
| tlg0551.tlg011 | Appianus of Alexandria | Macedonian Affairs | 60 | Yes | Yes | 1 | 1 |
| tlg0565.tlg003 | Soranus | De Fasciis | 60 | No | No | 0 | 0 |
| tlg0533.tlg003 | Callimachus | Epigrams | 60 | No | No | 0 | 0 |
| tlg1750.tlg002 | Vitae Prophetarum | De prophetarum vita et obitu (recensio anonyma) | 59 | No | No | 0 | 0 |
| tlg0609.tlg001 | Tryphon I Grammaticus | De tropis | 59 | No | No | 0 | 0 |
| pta0001.pta022 | Severian of Gabala | De fide | 59 | No | No | 0 | 0 |
| tlg0093.ogl002 | Theophrastus | De signis tempestatum | 59 | No | No | 0 | 0 |
| tlg0007.tlg146 | Plutarch | Παροιμίαι αἷς Ἀλεξανδρεῖς ἐχρῶντο | 59 | No | No | 0 | 0 |
| tlg2200.tlg00463 | Libanius | Oratio 63 | 59 | No | No | 0 | 0 |
| tlg0027.tlg003 | Andocides | On the Peace with Sparta | 59 | Yes | Yes | 1 | 1 |
| pta0001.pta021 | Severian of Gabala | In proditionem servatoris | 59 | No | No | 0 | 0 |
| tlg1484.tlg001 | Martyrium Polycarpi | Martyrium Polycarpi | 59 | Yes | Yes | 1 | 1 |
| tlg0284.tlg044 | Aristides, Aelius | Orationes 44 | 59 | No | No | 0 | 0 |
| tlg2200.tlg00445 | Libanius | Oratio 45 | 59 | No | No | 0 | 0 |
| tlg0627.tlg028 | Hippocrates | De ulceribus | 58 | No | No | 0 | 0 |
| tlg0284.tlg027 | Aristides, Aelius | Orationes 27 | 58 | No | No | 0 | 0 |
| tlg2200.tlg00508 | Libanius | Declamatio 8 | 58 | No | No | 0 | 0 |
| tlg2200.tlg00451 | Libanius | Oratio 51 | 58 | No | No | 0 | 0 |
| tlg0017.tlg008 | Isaeus | On The Estate of Ciron | 58 | Yes | Yes | 1 | 1 |
| tlg0010.tlg005 | Isocrates | Trapeziticus | 58 | Yes | Yes | 1 | 1 |
| tlg0007.tlg072 | Plutarch | De capienda ex inimicis utilitate | 58 | Yes | Yes | 2 | 2 |
| tlg0086.tlg004 | Aristotle | De audibilibus | 58 | No | No | 0 | 0 |
| tlg0062.tlg043 | Lucian of Samosata | Fugitivi | 58 | Yes | Yes | 2 | 2 |
| tlg0062.tlg028 | Lucian of Samosata | Adversus indoctum et libros multos ementem | 57 | Yes | Yes | 2 | 2 |
| tlg0623.tlg001 | Cratetis Epistulae | Epistulae | 57 | No | No | 0 | 0 |
| tlg2016.tlg001 | Martyrium Perpetuae et Felcitatis | Passio Perpetuae et Felicitatis_The Passion of Perpetua and Felicitas | 57 | No | No | 0 | 0 |
| tlg2200.tlg00429 | Libanius | Oratio 29 | 57 | No | No | 0 | 0 |
| tlg0284.tlg047 | Aristides, Aelius | Orationes 47 | 57 | No | No | 0 | 0 |
| pta0001.pta010 | Severian of Gabala | Quomodo animam acceperit Adamus | 57 | No | No | 0 | 0 |
| tlg1799.tlg008 | Euclid | Data (demonstrationes alterae) | 56 | No | No | 0 | 0 |
| tlg0059.tlg017 | Plato | Theages | 56 | Yes | Yes | 1 | 1 |
| tlg0284.tlg039 | Aristides, Aelius | Orationes 39 | 56 | No | No | 0 | 0 |
| tlg0007.tlg130 | Plutarch | Bruta animalia ratione uti | 56 | Yes | Yes | 2 | 2 |
| tlg0014.tlg036 | Demosthenes | For Phormio | 56 | Yes | Yes | 1 | 1 |
| tlg0014.tlg029 | Demosthenes | Against Aphobus III | 56 | Yes | Yes | 1 | 1 |
| tlg4091.tlg001 | Callistratus | Descriptiones | 56 | No | No | 0 | 0 |
| tlg0061.tlg007 | Pseudo-Lucian | Philopatris | 56 | No | No | 0 | 0 |
| tlg0010.tlg012 | Isocrates | Plataicus | 56 | Yes | Yes | 1 | 1 |
| tlg0645.tlg002 | Justin Martyr | Apologia secunda | 56 | No | No | 0 | 0 |
| tlg5022.tlg005 | Scholia in Euclidem | Scholia in Euclidis catoptrica (scholia vetera) | 56 | No | No | 0 | 0 |
| tlg0627.tlg048 | Hippocrates | De natura ossium | 55 | No | No | 0 | 0 |
| tlg0014.tlg040 | Demosthenes | Against Boeotus II | 55 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00453 | Libanius | Oratio 53 | 55 | No | No | 0 | 0 |
| tlg0062.tlg040 | Lucian of Samosata | Pro imaginibus | 55 | Yes | Yes | 2 | 2 |
| tlg0030.tlg006 | Hyperides | Funeral Oration | 55 | Yes | Yes | 1 | 1 |
| tlg2042.tlg057 | Origen | Selecta in Job | 55 | No | No | 0 | 0 |
| tlg2042.tlg050 | Origen | Selecta in Exodum | 55 | No | No | 0 | 0 |
| tlg2200.tlg00449 | Libanius | Oratio 49 | 55 | No | No | 0 | 0 |
| tlg0627.tlg043 | Hippocrates | De carnibus | 55 | No | No | 0 | 0 |
| tlg0093.tlg004 | Theophrastus | De lapidibus | 55 | No | No | 0 | 0 |
| tlg2200.tlg00405 | Libanius | Oratio 5 | 55 | No | No | 0 | 0 |
| tlg0066.tlg001 | Heraclides, Criticus | Descriptio Graeciae | 55 | No | No | 0 | 0 |
| tlg0011.tlg008 | Sophocles | Ichneutae | 55 | Yes | Yes | 1 | 1 |
| tlg0284.tlg050 | Aristides, Aelius | Orationes 50 | 55 | No | No | 0 | 0 |
| tlg0007.tlg098 | Plutarch | De Amore Prolis | 55 | Yes | Yes | 2 | 2 |
| tlg0551.tlg004 | Appianus of Alexandria | Samnite History | 55 | Yes | Yes | 1 | 1 |
| tlg0057.tlg074 | Galen | Pro puero epileptico consilium | 54 | No | No | 0 | 0 |
| tlg0284.tlg038 | Aristides, Aelius | Orationes 38 | 54 | No | No | 0 | 0 |
| tlg2200.tlg00528 | Libanius | Declamatio 28 | 54 | No | No | 0 | 0 |
| tlg0014.tlg037 | Demosthenes | Against Pantaenetus | 54 | Yes | Yes | 1 | 1 |
| tlg2640.tlg001 | Eusebius Myndius | Fragmenta | 54 | No | No | 0 | 0 |
| tlg0014.tlg035 | Demosthenes | Against Lacritus | 54 | Yes | Yes | 1 | 1 |
| tlg0057.tlg055 | Galen | De inaequali intemperie | 54 | No | No | 0 | 0 |
| tlg0061.tlg008 | Pseudo-Lucian | Charidemus | 54 | No | No | 0 | 0 |
| tlg0093.tlg010x03 | Theophrastus | De Signis Tempestatum | 54 | No | No | 0 | 0 |
| tlg0062.tlg071 | Lucian of Samosata | Podagra | 54 | No | No | 0 | 0 |
| pta0022.pta013 | Athanasius of Alexandria | Epistula ad Dracontium | 54 | No | No | 0 | 0 |
| tlg0540.tlg014 | Lysias | Against Alcibiades 1_Against Alcibiades: For Deserting the Ranks | 53 | Yes | Yes | 1 | 1 |
| tlg0005.tlg002 | Theocritus | Ἐπιγράμματα | 53 | No | No | 0 | 0 |
| tlg4003.tlg002 | Marcianus, of Heraclea | Menippi periplus maris interni (epitome Marciani) | 53 | No | No | 0 | 0 |
| tlg2039.tlg005 | Diophantus Alexandrinus | Fragmentum [Sp.] (e cod. Paris. gr. 2448) | 53 | No | No | 0 | 0 |
| pta9999.pta008 | Bible | Ruth | 53 | No | No | 0 | 0 |
| tlg0031.tlg010 | New Testament | Ephesians_Epistle to the Ephesians_Letter to the Ephesians | 53 | Yes | Yes | 1 | 1 |
| tlg1416.tlg007 | Philo of Byblos | De diversis verborum significationibus (= Περὶ διαφόρους σημασίας κατ’ ἀλφάβητον) (epitome operis Herennii Philonis) | 53 | No | No | 0 | 0 |
| tlg0030.tlg004 | Hyperides | In Defence of Euxenippus | 53 | Yes | Yes | 1 | 1 |
| tlg0062.tlg008 | Lucian of Samosata | Demonax | 53 | Yes | Yes | 2 | 2 |
| tlg0062.tlg037 | Lucian of Samosata | Rhetorum praeceptor | 53 | Yes | Yes | 2 | 2 |
| pta0001.pta052 | Severian of Gabala | In postremum iudicium | 53 | No | No | 0 | 0 |
| tlg2655.tlg002 | Damigeron | De lapidibus | 53 | No | No | 0 | 0 |
| tlg2200.tlg00426 | Libanius | Oratio 26 | 53 | No | No | 0 | 0 |
| tlg0020.tlg003 | Hesiod | Shield of Heracles | 53 | Yes | Yes | 1 | 1 |
| tlg0014.tlg061 | Demosthenes | The Erotic Essay | 53 | Yes | Yes | 1 | 1 |
| tlg0017.tlg001 | Isaeus | On The Estate of Cleonymus | 53 | Yes | Yes | 1 | 1 |
| tlg0062.tlg039 | Lucian of Samosata | Imagines | 52 | Yes | Yes | 2 | 2 |
| tlg0057.tlg047 | Galen | De totius morbi temporibus | 52 | No | No | 0 | 0 |
| tlg1271.tlg010 | Clemens Romanus (Clement of Rome) | Epistulae de virginitate [Sp.] | 52 | No | No | 0 | 0 |
| tlg0636.tlg001 | Socrates Epistulae | Epistulae | 52 | No | No | 0 | 0 |
| tlg0062.tlg035 | Lucian of Samosata | Necyomantia | 52 | Yes | Yes | 2 | 2 |
| tlg0284.tlg029 | Aristides, Aelius | Orationes 29 | 52 | No | No | 0 | 0 |
| tlg0527.tlg050 | Septuaginta | Baruch | 52 | No | No | 0 | 0 |
| tlg0059.tlg033 | Plato | Minos | 52 | Yes | Yes | 1 | 1 |
| stoa0146d.stoa001 | Hegemonius | Acta Archelai | 51 | No | No | 0 | 0 |
| tlg0081.tlg008 | Dionysius of Halicarnassus | Ad Ammaeum | 51 | No | No | 0 | 0 |
| tlg0014.tlg048 | Demosthenes | Against Olympiodorus | 51 | Yes | Yes | 1 | 1 |
| tlg0010.tlg013 | Isocrates | To Nicocles | 51 | Yes | Yes | 1 | 1 |
| tlg0017.tlg007 | Isaeus | On The Estate of Apollodorus | 51 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00456 | Libanius | Oratio 56 | 51 | No | No | 0 | 0 |
| tlg2200.tlg00434 | Libanius | Oratio 34 | 51 | No | No | 0 | 0 |
| tlg0057.tlg052 | Galen | De comate secundum Hippocratem | 51 | No | No | 0 | 0 |
| tlg0646.tlg004 | Pseudo-Justinus Martyr | Epistula ad Diognetum | 51 | Yes | Yes | 1 | 1 |
| tlg0527.tlg031 | Septuaginta | Canticum | 51 | Yes | Yes | 1 | 1 |
| pta0013.pta003 | Amphilochius of Iconium | Epistula synodalis | 51 | No | No | 0 | 0 |
| tlg0062.tlg013 | Lucian of Samosata | Calumniae non temere credundum | 51 | Yes | Yes | 2 | 2 |
| tlg0540.tlg006 | Lysias | Against Andocides | 50 | Yes | Yes | 1 | 1 |
| tlg0028.tlg002 | Antiphon | The First Tetralogy | 50 | Yes | Yes | 1 | 1 |
| tlg0533.tlg017 | Callimachus | Hymn to Artemis | 50 | No | No | 0 | 0 |
| tlg4072.tlg002 | Eutocius | Commentarius in dimensionem circuli | 50 | No | No | 0 | 0 |
| tlg0017.tlg002 | Isaeus | On the Estate of Menecles | 50 | Yes | Yes | 1 | 1 |
| tlg0062.tlg046 | Lucian of Samosata | Lexiphanes | 50 | Yes | Yes | 2 | 2 |
| tlg0031.tlg009 | New Testament | Galatians_Epistle to the Galatians_Letter to the Galatians | 50 | Yes | Yes | 1 | 1 |
| tlg0628.tlg002 | Musonius Rufus | Fragmenta minora_Minor Fragments | 50 | No | No | 0 | 0 |
| tlg2200.tlg00527 | Libanius | Declamatio 27 | 50 | No | No | 0 | 0 |
| tlg2200.tlg00450 | Libanius | Oratio 50 | 50 | No | No | 0 | 0 |
| tlg2003.tlg006 | Julian, Emperor of Rome | Letter to Themistius the Philosopher | 50 | No | No | 0 | 0 |
| tlg0010.tlg004 | Isocrates | Concerning the Team of Horses | 50 | Yes | Yes | 1 | 1 |
| tlg0358.tlg004 | Nicomachus of Gerasa | Excerpta | 50 | No | No | 0 | 0 |
| tlg0527.tlg038 | Septuaginta | Michaeas | 49 | Yes | Yes | 1 | 1 |
| tlg0062.tlg009 | Lucian of Samosata | De Domo | 49 | Yes | Yes | 2 | 2 |
| tlg0010.tlg006 | Isocrates | Aegineticus | 49 | Yes | Yes | 1 | 1 |
| tlg0010.tlg007 | Isocrates | To Demonicus | 49 | Yes | Yes | 1 | 1 |
| tlg2042.tlg014 | Origen | Fragmenta in Librum Primum Regnorum (In Catenis de Samuelis et Regnorum) | 49 | No | No | 0 | 0 |
| tlg1799.tlg015 | Euclid | Sectio canonis [Sp.] | 49 | No | No | 0 | 0 |
| tlg2200.tlg00435 | Libanius | Oratio 35 | 49 | No | No | 0 | 0 |
| tlg0537.tlg011 | Epicurus | Epistula ad Pythoclem | 49 | No | No | 0 | 0 |
| tlg0627.tlg021 | Hippocrates | De flatibus | 48 | No | No | 0 | 0 |
| tlg0086.tlg019 | Aristotle | De lineis insecabilibus | 48 | No | No | 0 | 0 |
| tlg0579.tlg010 | Orphica | Fragmenta | 48 | No | No | 0 | 0 |
| tlg1562.tlg002 | Parmenides | Fragmenta | 48 | No | No | 0 | 0 |
| tlg0062.tlg051 | Lucian of Samosata | Tyrannicida | 48 | Yes | Yes | 2 | 2 |
| tlg2200.tlg00507 | Libanius | Declamatio 7 | 48 | No | No | 0 | 0 |
| tlg0014.tlg034 | Demosthenes | Against Phormio | 48 | Yes | Yes | 1 | 1 |
| tlg0014.tlg004 | Demosthenes | First Philippic_Philippic 1 | 48 | Yes | Yes | 1 | 1 |
| tlg0014.tlg056 | Demosthenes | Against Dionysodorus | 48 | Yes | Yes | 1 | 1 |
| tlg0057.tlg016 | Galen | De uteri dissectione | 47 | No | No | 0 | 0 |
| tlg0010.tlg010 | Isocrates | Busiris | 47 | Yes | Yes | 1 | 1 |
| tlg0007.tlg103 | Plutarch | De Cupiditate Divitiarum | 47 | Yes | Yes | 1 | 1 |
| tlg1487.tlg002 | Maximus, Astrologus | Περὶ καταρχῶν (epitome)_Carminum de actionum auspiciis reliquiae (epitome) | 47 | No | No | 0 | 0 |
| tlg0540.tlg001 | Lysias | On the Murder of Eratosthenes | 47 | Yes | Yes | 1 | 1 |
| tlg1252.tlg002 | Certamen Homeri et Hesiodi | Certamen Homeri et Hesiodi | 47 | No | No | 0 | 0 |
| tlg0093.tlg006 | Theophrastus | Metaphysica_Metaphysics | 47 | No | No | 0 | 0 |
| pta9999.pta088 | Bible | Epistula Iuda | 47 | No | No | 0 | 0 |
| tlg1622.tlg001 | Polycarp | Epistula ad Philippenses | 47 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00404 | Libanius | Oratio 4 | 46 | No | No | 0 | 0 |
| tlg2200.tlg00440 | Libanius | Oratio 40 | 46 | No | No | 0 | 0 |
| tlg0007.tlg120 | Plutarch | De vitando aere alieno | 46 | Yes | Yes | 2 | 2 |
| pta9999.pta043 | Bible | Joel | 46 | No | No | 0 | 0 |
| stoa0033a.tlg043 | Pseudo-Aristotle | De spiritu | 46 | No | No | 0 | 0 |
| tlg0062.tlg020 | Lucian of Samosata | Prometheus | 46 | Yes | Yes | 2 | 2 |
| tlg0014.tlg054 | Demosthenes | Against Conon | 46 | Yes | Yes | 1 | 1 |
| tlg0057.tlg072 | Galen | De purgantium medicamentorum facultate | 46 | No | No | 0 | 0 |
| tlg2003.tlg004 | Julian, Emperor of Rome | A Consolation to Himself Upon the Departure of the Excellent Sallust | 46 | No | No | 0 | 0 |
| pta0001.pta043 | Severian of Gabala | Homilia de Noe et de arca | 46 | No | No | 0 | 0 |
| tlg0284.tlg037 | Aristides, Aelius | Orationes 37 | 46 | No | No | 0 | 0 |
| tlg0521.tlg008 | Epicharmus | Fragmenta | 46 | No | No | 0 | 0 |
| tlg0284.tlg025 | Aristides, Aelius | Orationes 25 | 46 | No | No | 0 | 0 |
| tlg0028.tlg003 | Antiphon | The Second Tetralogy | 46 | Yes | Yes | 1 | 1 |
| tlg0284.tlg052 | Aristides, Aelius | Orationes 52 | 45 | No | No | 0 | 0 |
| pta0001.pta046 | Severian of Gabala | In Iob sermo 2 | 45 | No | No | 0 | 0 |
| tlg1311.tlg001 | Anonymous | Didache XII Apostolorum | 45 | Yes | Yes | 1 | 1 |
| pta0001.pta045 | Severian of Gabala | In Iob sermo 1 | 45 | No | No | 0 | 0 |
| tlg0062.tlg001 | Lucian of Samosata | Phalaris | 45 | Yes | Yes | 2 | 2 |
| tlg0081.tlg014 | Dionysius of Halicarnassus | De imitatione (fragmenta) | 45 | No | No | 0 | 0 |
| tlg0030.tlg001 | Hyperides | In Defence of Lycophron | 44 | Yes | Yes | 1 | 1 |
| tlg0017.tlg009 | Isaeus | On the Estate of Astyphilus | 44 | Yes | Yes | 1 | 1 |
| tlg0552.tlg011 | Archimedes | Liber assumptorum | 44 | No | No | 0 | 0 |
| pta0001.pta013 | Severian of Gabala | In Genesim sermo 2 | 44 | No | No | 0 | 0 |
| tlg2200.tlg00432 | Libanius | Oratio 32 | 44 | No | No | 0 | 0 |
| tlg0087.tlg002 | Aelius Herodianus | De enclisi_On Enclitics | 44 | No | No | 0 | 0 |
| pta0001.pta028 | Severian of Gabala | In theophaniam | 44 | Yes | Yes | 1 | 1 |
| tlg0284.tlg016 | Aristides, Aelius | Orationes 16 | 44 | No | No | 0 | 0 |
| tlg2042.tlg053 | Origen | Selecta in Deuteronomium | 43 | No | No | 0 | 0 |
| tlg0284.tlg003 | Aristides, Aelius | Orationes 3 | 43 | No | No | 0 | 0 |
| tlg0031.tlg021 | New Testament | 1 Peter_First Peter_First Epistle of Peter_First Letter of Peter | 43 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00461 | Libanius | Oratio 61 | 43 | No | No | 0 | 0 |
| pta0001.pta056 | Severian of Gabala | In Temptationem Domini Nostri Iesu Christi | 43 | No | No | 0 | 0 |
| tlg0627.tlg052 | Hippocrates | De crisibus | 43 | No | No | 0 | 0 |
| tlg0007.tlg115 | Plutarch | Maxime Cum Principibus Viris Philosopho Esse Disserendum | 43 | Yes | Yes | 2 | 2 |
| tlg0059.tlg015 | Plato | Hipparchus | 43 | Yes | Yes | 1 | 1 |
| tlg0048.tlg001 | Philip II, King of Macedonia | Epistulae | 43 | No | No | 0 | 0 |
| tlg1763.tlg001 | Tryphon II Grammaticus | De tropis (olim sub auctore Gregorio Corintho) | 42 | No | No | 0 | 0 |
| tlg1402.tlg003 | Hephaestion | De poematis_On Poems | 42 | No | No | 0 | 0 |
| tlg0007.tlg111 | Plutarch | Consolatio Ad Uxorem | 42 | Yes | Yes | 1 | 1 |
| tlg0535.tlg001 | Demades | On the Twelve Years | 42 | No | No | 0 | 0 |
| tlg0540.tlg007 | Lysias | On the Olive Stump | 42 | Yes | Yes | 1 | 1 |
| tlg0086.tlg042 | Aristotle | De somno et vigilia | 42 | No | No | 0 | 0 |
| tlg0533.tlg006 | Callimachus | Aetia | 42 | No | No | 0 | 0 |
| pta9999.pta051 | Bible | Malachias | 41 | No | No | 0 | 0 |
| pta0001.pta054 | Severian of Gabala | De cruce et latrone | 41 | No | No | 0 | 0 |
| pta9999.pta080 | Bible | Epistula Pauli ad Philemonem | 41 | No | No | 0 | 0 |
| tlg0031.tlg023 | New Testament | 1 John_First John_First Epistle of John_First Letter of John | 41 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00428 | Libanius | Oratio 28 | 41 | No | No | 0 | 0 |
| tlg0284.tlg009 | Aristides, Aelius | Orationes 9 | 41 | No | No | 0 | 0 |
| tlg0081.tlg011 | Dionysius of Halicarnassus | De Thucydidis idiomatibus | 41 | No | No | 0 | 0 |
| tlg0533.tlg009 | Callimachus | Hecala | 41 | No | No | 0 | 0 |
| tlg0028.tlg004 | Antiphon | The Third Tetralogy | 40 | Yes | Yes | 1 | 1 |
| tlg0061.tlg006 | Pseudo-Lucian | Cynicus | 40 | Yes | Yes | 1 | 1 |
| pta9999.pta056 | Bible | Epistula Jeremiae | 40 | No | No | 0 | 0 |
| tlg0090.tlg001 | Agathemerus | Geographiae informatio | 40 | Yes | Yes | 1 | 1 |
| tlg0363.tlg011 | Claudius Ptolemaeus | Musica | 40 | No | No | 0 | 0 |
| pta0001.pta015 | Severian of Gabala | In meretricem et pharisaeum | 40 | No | No | 0 | 0 |
| tlg2200.tlg00443 | Libanius | Oratio 43 | 40 | No | No | 0 | 0 |
| tlg0007.tlg073 | Plutarch | De amicorum multitudine | 40 | Yes | Yes | 2 | 2 |
| tlg1271.tlg005 | Clemens Romanus (Clement of Rome) | Epistula Clementis ad Jacobum [Sp.] | 40 | No | No | 0 | 0 |
| tlg0031.tlg020 | New Testament | James_Epistle of James_Book of James | 40 | Yes | Yes | 1 | 1 |
| tlg0627.tlg008 | Hippocrates | De officina medici | 40 | No | No | 0 | 0 |
| tlg0527.tlg010 | Septuaginta | Ruth | 40 | Yes | Yes | 1 | 1 |
| pta0029.pta002 | Ps.-Athanasius of Alexandria | De sabbatis et circumcisione | 40 | No | No | 0 | 0 |
| pta0001.pta044 | Severian of Gabala | In Genesim sermo 1 | 40 | No | No | 0 | 0 |
| tlg0551.tlg005 | Appianus of Alexandria | Gallic History | 40 | Yes | Yes | 1 | 1 |
| tlg0031.tlg015 | New Testament | 1 Timothy_First Timothy_First Epistle to Timothy_First Letter to Timothy | 40 | Yes | Yes | 1 | 1 |
| tlg2959.tlg007 | Methodius | Fragmenta In Job (In Catenis) | 40 | No | No | 0 | 0 |
| tlg0059.tlg016 | Plato | Lovers | 39 | Yes | Yes | 1 | 1 |
| tlg0540.tlg025 | Lysias | Defense Against a Charge of Subverting the Democracy | 39 | Yes | Yes | 1 | 1 |
| tlg0062.tlg017 | Lucian of Samosata | Juppiter Confutatus | 39 | Yes | Yes | 2 | 2 |
| tlg2200.tlg00410 | Libanius | Oratio 10 | 39 | No | No | 0 | 0 |
| tlg0057.tlg039 | Galen | De ptisana | 39 | No | No | 0 | 0 |
| tlg0029.tlg005 | Dinarchus | Against Aristogiton | 39 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00460 | Libanius | Oratio 60 | 39 | No | No | 0 | 0 |
| pta0001.pta032 | Severian of Gabala | Homilia de lotione pedum | 39 | No | No | 0 | 0 |
| tlg0540.tlg003 | Lysias | Against Simon | 39 | Yes | Yes | 1 | 1 |
| tlg0086.tlg054 | Aristotle | Physica (textus alter) | 39 | No | No | 0 | 0 |
| tlg0627.tlg018 | Hippocrates | De arte | 39 | No | No | 0 | 0 |
| tlg4075.tlg002 | Marinus, 5th century | Commentarium in Euclidis data | 39 | No | No | 0 | 0 |
| pta0030.pta016 | Eusebius (“Alexandrinus”) | De die dominica | 39 | Yes | Yes | 1 | 1 |
| tlg0557.tlg005 | Epictetus | Gnomologium Epicteteum (e Stobaei libris 3‑4) | 38 | No | No | 0 | 0 |
| tlg0014.tlg014 | Demosthenes | On the Navy-Boards | 38 | Yes | Yes | 1 | 1 |
| tlg0086.tlg052 | Aristotle | De anima (codicis E fragmenta recensionis a vulgata diversae) | 38 | No | No | 0 | 0 |
| tlg0014.tlg039 | Demosthenes | Against Boeotus I | 38 | Yes | Yes | 1 | 1 |
| pta9999.pta048 | Bible | Sophonias | 38 | No | No | 0 | 0 |
| tlg0284.tlg012 | Aristides, Aelius | Orationes 12 | 38 | No | No | 0 | 0 |
| tlg0530.tlg032 | Pseudo-Galen | De theriaca ad Pamphilianum | 38 | No | No | 0 | 0 |
| tlg2200.tlg00438 | Libanius | Oratio 38 | 38 | No | No | 0 | 0 |
| tlg1286.tlg001 | Hermetica | Poimandres | 38 | No | No | 0 | 0 |
| tlg0284.tlg035 | Aristides, Aelius | Orationes 35 | 38 | No | No | 0 | 0 |
| tlg0593.1st1K002 | Gorgias of Leontini | Defense of Palamedes | 38 | No | No | 0 | 0 |
| tlg1799.tlg014 | Euclid | Phaenomena (demonstrationes alterae recensionis b) | 38 | No | No | 0 | 0 |
| tlg0317.tlg002 | Acta Joannis | Acta Joannis (recensio) | 38 | No | No | 0 | 0 |
| tlg2200.tlg00403 | Libanius | Oratio 3 | 38 | No | No | 0 | 0 |
| tlg0014.tlg033 | Demosthenes | Against Apaturius | 38 | Yes | Yes | 1 | 1 |
| pta0100.pta002 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 2: Briefe des Alexander von Alexandrien | 38 | No | No | 0 | 0 |
| tlg1134.tlg001 | Anonymous Iamblichi | Fragmenta | 37 | No | No | 0 | 0 |
| tlg1286.tlg010 | Hermetica | Κλείς | 37 | No | No | 0 | 0 |
| pta9999.pta047 | Bible | Habacuc | 37 | No | No | 0 | 0 |
| tlg2200.tlg00437 | Libanius | Oratio 37 | 37 | No | No | 0 | 0 |
| tlg0014.tlg060 | Demosthenes | The Funeral Speech | 37 | Yes | Yes | 1 | 1 |
| pta9999.pta060 | Bible | Susanna | 37 | No | No | 0 | 0 |
| tlg0014.tlg007 | Demosthenes | On Halonnesus | 37 | Yes | Yes | 1 | 1 |
| tlg0031.tlg011 | New Testament | Philippians_Epistle to the Philippians_Letter to the Philippians | 37 | Yes | Yes | 1 | 1 |
| tlg0027.tlg002 | Andocides | On His Return | 37 | Yes | Yes | 1 | 1 |
| tlg1286.tlg011 | Hermetica | Νοῦ πρὸς Ἑρμῆν | 37 | No | No | 0 | 0 |
| tlg0007.tlg116 | Plutarch | Ad principem ineruditum | 37 | Yes | Yes | 2 | 2 |
| tlg0533.tlg007 | Callimachus | Iambi | 37 | No | No | 0 | 0 |
| tlg0540.tlg030 | Lysias | Against Nicomachus | 37 | Yes | Yes | 1 | 1 |
| tlg0017.tlg010 | Isaeus | On The Estate of Aristarchus | 37 | Yes | Yes | 1 | 1 |
| tlg0013.tlg005 | Homeric Hymns | Hymn 5 to Aphrodite | 37 | Yes | Yes | 1 | 1 |
| tlg0527.tlg039 | Septuaginta | Joel | 36 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00439 | Libanius | Oratio 39 | 36 | No | No | 0 | 0 |
| tlg0062.tlg011 | Lucian of Samosata | Macrobii | 36 | Yes | Yes | 1 | 1 |
| tlg2039.tlg004 | Diophantus Alexandrinus | Fragmentum [Sp.] (e cod. Paris. 453) | 36 | No | No | 0 | 0 |
| tlg0086.tlg016 | Aristotle | De insomniis | 36 | No | No | 0 | 0 |
| tlg0610.perseus002 | Alcidamas | Peri Sophiston | 36 | No | No | 0 | 0 |
| tlg0057.tlg082 | Galen | De sophismatis seu captionibus penes dictionem | 36 | No | No | 0 | 0 |
| tlg0284.tlg008 | Aristides, Aelius | Orationes 8 | 36 | No | No | 0 | 0 |
| tlg5019.tlg002 | Scholia in Dionysium Periegetam | Scholia in Dionysii Periegetae orbis descriptionem (scholia vetera) | 36 | No | No | 0 | 0 |
| tlg0540.tlg020 | Lysias | For Polystratus | 36 | Yes | Yes | 1 | 1 |
| tlg0007.tlg082a | Plutarch | Instituta Laconia | 36 | Yes | Yes | 1 | 1 |
| tlg2632.tlg001 | Comarius | De lapide philosophorum | 36 | No | No | 0 | 0 |
| tlg0014.tlg030 | Demosthenes | Against Onetor I | 36 | Yes | Yes | 1 | 1 |
| tlg0284.tlg036 | Aristides, Aelius | Orationes 36 | 35 | No | No | 0 | 0 |
| tlg0031.tlg012 | New Testament | Colossians_Epistle to the Colossians_Letter to the Colossians | 35 | Yes | Yes | 1 | 1 |
| tlg0028.tlg001 | Antiphon | Against the Stepmother for Poisoning | 35 | Yes | Yes | 1 | 1 |
| tlg0540.tlg031 | Lysias | Against Philon_Against Philon, On his Scrutiny | 35 | Yes | Yes | 1 | 1 |
| tlg0627.tlg015 | Hippocrates | De humoribus | 35 | No | No | 0 | 0 |
| tlg0007.tlg114 | Plutarch | Amatoriae Narrationes | 35 | Yes | Yes | 2 | 2 |
| tlg1596.tlg002 | Philolaus of Croton | Fragmenta | 35 | No | No | 0 | 0 |
| tlg0062.tlg048 | Lucian of Samosata | De astrologia | 35 | Yes | Yes | 1 | 1 |
| pta9999.pta086 | Bible | Epistula Ioannis II | 35 | No | No | 0 | 0 |
| tlg2959.tlg005 | Methodius | De Creatis (Fragmenta Ap. Photium, Bibl. Cod. 235) | 35 | No | No | 0 | 0 |
| tlg0527.tlg047 | Septuaginta | Malachias | 35 | Yes | Yes | 1 | 1 |
| tlg0014.tlg003 | Demosthenes | Third Olynthiac_Olynthiac 3 | 35 | Yes | Yes | 1 | 1 |
| tlg1286.tlg013 | Hermetica | Πρὸς τὸν υἱὸν Τὰτ ἐν ὄρει λόγος ἀπόκρυφος περὶ παλιγγενεσίας καὶ σιγῆς ἐπαγγελίας | 35 | No | No | 0 | 0 |
| tlg0014.tlg013 | Demosthenes | On Organization | 35 | Yes | Yes | 1 | 1 |
| pta9999.pta045 | Bible | Jonas | 34 | No | No | 0 | 0 |
| tlg2178.tlg004 | Cassius Longinus | Fragmenta | 34 | No | No | 0 | 0 |
| tlg1390.tlg004 | Hecataeus of Abderita | Fragmenta | 34 | No | No | 0 | 0 |
| tlg0062.tlg032 | Lucian of Samosata | Dearum judicium | 34 | Yes | Yes | 1 | 1 |
| tlg0017.tlg004 | Isaeus | On the Estate of Nicostratus | 34 | Yes | Yes | 1 | 1 |
| tlg0093.tlg010x06 | Theophrastus | De Sudore | 34 | No | No | 0 | 0 |
| tlg0537.tlg014 | Epicurus | Gnomologium Vaticanum Epicureum | 34 | No | No | 0 | 0 |
| tlg0086.tlg024 | Aristotle | De memoria et reminiscentia | 34 | No | No | 0 | 0 |
| tlg0031.tlg013 | New Testament | 1 Thessalonians_First Thessalonians_First Epistle to the Thessalonians_First Letter to the Thessalonians | 34 | Yes | Yes | 1 | 1 |
| tlg2949.tlg001 | Acta Barnabae | Acta Barnabae | 34 | No | No | 0 | 0 |
| tlg0014.tlg015 | Demosthenes | For the Liberty of the Rhodians | 34 | Yes | Yes | 1 | 1 |
| tlg0751.tlg005 | Pseudo-Hippocrates | Ἑρμηνεία περὶ ἐνεργῶν λίθων | 34 | No | No | 0 | 0 |
| tlg0606.tlg001 | Rufus Soph. | Ars rhetorica | 34 | No | No | 0 | 0 |
| tlg0628.tlg003 | Musonius Rufus | Epistulae spuriae_Spurious Letters | 34 | No | No | 0 | 0 |
| tlg0059.tlg037 | Plato | Definitiones | 34 | No | No | 0 | 0 |
| tlg2027.tlg002 | Valerius Apsines | Περὶ τῶν ἐσχηματισμένων προβλημάτων | 34 | No | No | 0 | 0 |
| tlg0062.tlg070 | Lucian of Samosata | Soleocista | 34 | Yes | Yes | 1 | 1 |
| tlg0284.tlg031 | Aristides, Aelius | Orationes 31 | 34 | No | No | 0 | 0 |
| tlg4102.tlg037 | Catenae (Novum Testamentum) | Catena In Epistulam Ad Philemonem (E Cod. Paris. Coislin. 204) | 34 | No | No | 0 | 0 |
| pta9999.pta046 | Bible | Nahum | 34 | No | No | 0 | 0 |
| pta9999.pta087 | Bible | Epistula Ioannis III | 33 | No | No | 0 | 0 |
| tlg0627.tlg024a | Hippocrates | De genitura | 33 | No | No | 0 | 0 |
| tlg2200.tlg00441 | Libanius | Oratio 41 | 33 | No | No | 0 | 0 |
| tlg0029.tlg006 | Dinarchus | Against Philocles | 33 | Yes | Yes | 1 | 1 |
| tlg4026.tlg002 | Anonymi in Aristotelis Artem Rhetoricam | Fragmentum commentarii in Aristotelis rhetorica | 33 | No | No | 0 | 0 |
| tlg0545.tlg003 | Aelian | Epistulae Rusticae | 33 | No | No | 0 | 0 |
| tlg0014.tlg042 | Demosthenes | Against Phaenippus | 33 | Yes | Yes | 1 | 1 |
| tlg0540.tlg032 | Lysias | Against Diogeiton | 33 | Yes | Yes | 1 | 1 |
| tlg2042.tlg052 | Origen | Selecta in Numeros | 33 | No | No | 0 | 0 |
| tlg0087.tlg027 | Aelius Herodianus | Περὶ ῥηματικῶν ὀνομάτων | 33 | No | No | 0 | 0 |
| tlg0062.tlg050 | Lucian of Samosata | Deorum concilium | 32 | Yes | Yes | 2 | 2 |
| tlg0057.tlg024 | Galen | De optima corporis nostri constitutione | 32 | No | No | 0 | 0 |
| tlg2042.tlg070 | Origen | Adnotationes in Deuteronomium (fragmenta e catenis) | 32 | No | No | 0 | 0 |
| tlg0527.tlg052 | Septuaginta | Epistula Jeremiae | 32 | No | No | 0 | 0 |
| tlg1669.tlg004 | Serapion Astrologus | Fragmenta | 32 | No | No | 0 | 0 |
| tlg0057.tlg034 | Galen | De parvae pilae exercitio | 32 | No | No | 0 | 0 |
| tlg0057.tlg073 | Galen | Quos quibus catharticis medicamentis et quando purgare oporteat | 32 | No | No | 0 | 0 |
| pta0039.pta001 | Anonymus (Pseudo-John Chrysostom) | Homilia de dominica die | 32 | Yes | Yes | 1 | 1 |
| tlg0014.tlg055 | Demosthenes | Against Callicles | 32 | Yes | Yes | 1 | 1 |
| tlg1367.tlg001 | Euripides Epistulae | Epistulae | 32 | No | No | 0 | 0 |
| tlg0032.tlg005 | Xenophon | Apology | 32 | Yes | Yes | 1 | 1 |
| tlg0284.tlg051 | Aristides, Aelius | Orationes 51 | 32 | No | No | 0 | 0 |
| tlg0527.tlg044 | Septuaginta | Sophonias | 31 | Yes | Yes | 1 | 1 |
| pta9999.pta049 | Bible | Aggaeus | 31 | No | No | 0 | 0 |
| tlg1634.tlg002 | Prodicus | Fragmenta | 31 | No | No | 0 | 0 |
| tlg0014.tlg052 | Demosthenes | Apollodorus Against Callippus | 31 | Yes | Yes | 1 | 1 |
| tlg0557.tlg003 | Epictetus | Fragments | 31 | No | No | 0 | 0 |
| tlg0062.tlg059 | Lucian of Samosata | Apologia | 31 | Yes | Yes | 2 | 2 |
| tlg0540.tlg010 | Lysias | Against Theomnestus 1 | 31 | Yes | Yes | 1 | 1 |
| tlg1551.tlg002 | Oracula Sibyllina | Fragmenta | 31 | No | No | 0 | 0 |
| tlg4037.tlg001 | Anonymi Paradoxographi | De Incredibilibus (excerpta Vaticana) | 31 | Yes | Yes | 1 | 1 |
| tlg0284.tlg002 | Aristides, Aelius | Orationes 2 | 31 | No | No | 0 | 0 |
| tlg2034.tlg027 | Porphyrius | Historia philosophiae (fragmenta) | 31 | No | No | 0 | 0 |
| tlg1286.tlg012 | Hermetica | Περὶ νοῦ κοινοῦ πρὸς Τάτ | 31 | No | No | 0 | 0 |
| tlg0751.tlg034 | Pseudo-Hippocrates | De septimestri partu | 31 | No | No | 0 | 0 |
| tlg0014.tlg002 | Demosthenes | Second Olynthiac_Olynthiac 2 | 31 | Yes | Yes | 1 | 1 |
| tlg0062.tlg027 | Lucian of Samosata | De Sacrificiis | 31 | Yes | Yes | 2 | 2 |
| pta0022.pta016 | Athanasius of Alexandria | Epistula ad Jovianum | 31 | No | No | 0 | 0 |
| tlg0031.tlg016 | New Testament | 2 Timothy_Second Timothy_Second Epistle to Timothy_Second Letter to Timothy | 30 | Yes | Yes | 1 | 1 |
| tlg0035.tlg002 | Moschus | Europa | 30 | No | No | 0 | 0 |
| tlg0014.tlg006 | Demosthenes | Second Philippic_Philippic 2 | 30 | Yes | Yes | 1 | 1 |
| tlg2035.tlg003 | Athanasius | De decretis Nicaenae synodi | 30 | No | No | 0 | 0 |
| pta9999.pta062 | Bible | Bel et Draco | 30 | No | No | 0 | 0 |
| tlg1805.tlg010 | Vitae Homeri | Sudae vita | 30 | No | No | 0 | 0 |
| tlg0284.tlg040 | Aristides, Aelius | Orationes 40 | 30 | No | No | 0 | 0 |
| tlg0627.tlg050 | Hippocrates | De habitu decenti | 30 | No | No | 0 | 0 |
| tlg0057.tlg002 | Galen | De optima doctrina | 30 | No | No | 0 | 0 |
| tlg0062.tlg029 | Lucian of Samosata | Somnium sive vita Luciani | 30 | Yes | Yes | 3 | 3 |
| tlg0627.tlg046 | Hippocrates | De alimento | 30 | No | No | 0 | 0 |
| tlg0014.tlg053 | Demosthenes | Apollodorus Against Nicostratus | 30 | Yes | Yes | 1 | 1 |
| pta0022.pta017 | Athanasius of Alexandria | Petitiones Arianorum | 30 | No | No | 0 | 0 |
| tlg1664.tlg001 | Seniores Alexandrini | Fragmenta | 30 | No | No | 0 | 0 |
| tlg0527.tlg043 | Septuaginta | Habacuc | 30 | Yes | Yes | 1 | 1 |
| tlg0014.tlg041 | Demosthenes | Against Spudias | 30 | Yes | Yes | 1 | 1 |
| tlg0533.tlg019 | Callimachus | Hymn to Athena | 30 | No | No | 0 | 0 |
| tlg0014.tlg016 | Demosthenes | For the People of Megalopolis | 30 | Yes | Yes | 1 | 1 |
| tlg0627.tlg030 | Hippocrates | De fistulis | 29 | No | No | 0 | 0 |
| tlg0627.tlg049 | Hippocrates | De medico | 29 | No | No | 0 | 0 |
| tlg2200.tlg00436 | Libanius | Oratio 36 | 29 | No | No | 0 | 0 |
| tlg2029.tlg001 | Anonymi summaria ratio geographiae in sphaera intelligendae | Anonymi summaria ratio geographiae in sphaera intelligendae | 29 | No | No | 0 | 0 |
| tlg0284.tlg032 | Aristides, Aelius | Orationes 32 | 29 | No | No | 0 | 0 |
| tlg0014.tlg017 | Demosthenes | On the Treaty with Alexander | 29 | Yes | Yes | 1 | 1 |
| tlg0062.tlg036 | Lucian of Samosata | De luctu | 29 | Yes | Yes | 2 | 2 |
| tlg0007.tlg006 | Plutarch | Comparison of Lycurgus and Numa | 29 | Yes | Yes | 1 | 1 |
| tlg1347.tlg004 | Epimenides | Fragmenta | 29 | No | No | 0 | 0 |
| tlg0284.tlg010 | Aristides, Aelius | Orationes 10 | 29 | No | No | 0 | 0 |
| tlg0627.tlg051 | Hippocrates | Praeceptiones | 29 | No | No | 0 | 0 |
| tlg0014.tlg046 | Demosthenes | Against Stephanus II | 29 | Yes | Yes | 1 | 1 |
| tlg0627.tlg022 | Hippocrates | De liquidorum usu | 29 | No | No | 0 | 0 |
| tlg0030.tlg002 | Hyperides | Against Philippides | 29 | Yes | Yes | 1 | 1 |
| tlg2042.tlg051 | Origen | Selecta in Leviticum | 28 | No | No | 0 | 0 |
| tlg0540.tlg026 | Lysias | On the Scrutiny of Evandros | 28 | Yes | Yes | 1 | 1 |
| tlg0014.tlg032 | Demosthenes | Against Zenothemis | 28 | Yes | Yes | 1 | 1 |
| tlg0533.tlg020 | Callimachus | Hymn to Demeter | 28 | No | No | 0 | 0 |
| tlg0540.tlg024 | Lysias | On The Refusal Of A Pension_On The Refusal Of A Pension to the Invalid | 28 | Yes | Yes | 1 | 1 |
| tlg0627.tlg020 | Hippocrates | De salubri diaeta | 28 | No | No | 0 | 0 |
| tlg0284.tlg001 | Aristides, Aelius | Orationes 1 | 28 | No | No | 0 | 0 |
| tlg0540.tlg018 | Lysias | On the Confiscation of the Property Of The Brother Of Nicias_On the Confiscation of the Property Of The Brother Of Nicias: Peroration | 28 | Yes | Yes | 1 | 1 |
| tlg0527.tlg055 | Septuaginta | Susanna (Theodotionis versio) | 28 | No | No | 0 | 0 |
| tlg0014.tlg038 | Demosthenes | Against Nausimachus and Xenopeithes | 28 | Yes | Yes | 1 | 1 |
| tlg0014.tlg001 | Demosthenes | First Olynthiac_Olynthiac 1 | 28 | Yes | Yes | 1 | 1 |
| tlg0527.tlg041 | Septuaginta | Jonas | 27 | Yes | Yes | 1 | 1 |
| tlg0007.tlg074 | Plutarch | De fortuna | 27 | Yes | Yes | 2 | 2 |
| tlg2200.tlg00551 | Libanius | Declamatio 51 | 27 | No | No | 0 | 0 |
| tlg0070.tlg001 | Isidore, of Charax | Mansiones Parthicae | 27 | No | No | 0 | 0 |
| tlg0031.tlg022 | New Testament | 2 Peter_Second Peter_Second Epistle of Peter_Second Letter of Peter | 27 | Yes | Yes | 1 | 1 |
| tlg0357.tlg001 | Didymus Alexandrinus | Mensurae marmorum ac lignorum | 27 | No | No | 0 | 0 |
| tlg0087.tlg018 | Aelius Herodianus | Μονόβιβλον περὶ τοῦ μὴ πάντα τὰ ῥήματα κλίνεσθαι εἰς πάντας τοὺς χρόνους | 27 | No | No | 0 | 0 |
| tlg0627.tlg042 | Hippocrates | De glandulis | 27 | No | No | 0 | 0 |
| tlg0069.tlg001 | Dionysius, Calliphontis | Descriptio Graeciae | 27 | No | No | 0 | 0 |
| tlg0007.tlg131 | Plutarch | De esu carnium I | 27 | Yes | Yes | 2 | 2 |
| tlg0057.tlg048 | Galen | De typis | 27 | No | No | 0 | 0 |
| tlg1287.tlg001 | Crantor | Fragmenta | 27 | No | No | 0 | 0 |
| tlg0062.tlg062 | Lucian of Samosata | Scytha | 26 | Yes | Yes | 2 | 2 |
| tlg0007.tlg082b | Plutarch | Lacaenarum Apophthegmata | 26 | Yes | Yes | 1 | 1 |
| tlg0007.tlg026 | Plutarch | Comparison of Aristides and Marcus Cato | 26 | Yes | Yes | 1 | 1 |
| tlg2959.tlg006 | Methodius | Adversus Porphyrium (Fragmenta) | 26 | No | No | 0 | 0 |
| tlg2691.tlg002 | Musaeus, Eleusinius | Fragmenta | 26 | No | No | 0 | 0 |
| tlg0580.tlg001 | Paradoxographus Florentinus | Mirabilia de aquis | 26 | No | No | 0 | 0 |
| tlg0057.tlg003 | Galen | Quod optimus medicus sit quoque philosophus | 26 | No | No | 0 | 0 |
| tlg0007.tlg128 | Plutarch | Aquane an ignis sit utilior | 26 | Yes | Yes | 2 | 2 |
| tlg0086.tlg020 | Aristotle | De longitudine et brevitate vitae | 26 | No | No | 0 | 0 |
| tlg1118.tlg003 | Pseudo-Dioscorides | De lapidibus | 26 | No | No | 0 | 0 |
| tlg0014.tlg026 | Demosthenes | Against Aristogeiton II | 26 | Yes | Yes | 1 | 1 |
| tlg0284.tlg015 | Aristides, Aelius | Orationes 15 | 26 | No | No | 0 | 0 |
| tlg0540.tlg021 | Lysias | Defense Against A Charge Of Taking Bribes_Defense Against A Charge Of Taking Bribes: Undesignated | 26 | Yes | Yes | 1 | 1 |
| tlg0086.tlg018 | Aristotle | De iuventute et senectute, De vita et morte | 26 | No | No | 0 | 0 |
| tlg0062.tlg058 | Lucian of Samosata | Pro lapsu inter salutandum | 26 | Yes | Yes | 2 | 2 |
| tlg0010.tlg008 | Isocrates | Against the Sophists | 26 | Yes | Yes | 1 | 1 |
| tlg0035.tlg004 | Moschus | Megara | 26 | No | No | 0 | 0 |
| tlg0527.tlg042 | Septuaginta | Nahum | 26 | Yes | Yes | 1 | 1 |
| tlg0057.tlg084 | Galen | De substantia facultatum naturalium fragmentum | 26 | No | No | 0 | 0 |
| tlg0036.tlg003 | Bion of Phlossa | Fragmenta | 25 | No | No | 0 | 0 |
| tlg0537.tlg013 | Epicurus | Ratae Sententiae | 25 | No | No | 0 | 0 |
| tlg0540.tlg008 | Lysias | Accusation of Calumny | 25 | Yes | Yes | 1 | 1 |
| tlg1131.tlg001 | Anonymus Ad Avircium Marcellum contra Cataphrygas | Ad Avircium Marcellum contra Cataphrygas | 25 | No | No | 0 | 0 |
| tlg0007.tlg105 | Plutarch | De Invidia et Odio | 25 | Yes | Yes | 1 | 1 |
| tlg0010.tlg027 | Isocrates | To Philip, I | 25 | Yes | Yes | 1 | 1 |
| tlg0037.tlg001 | Anacharsis | Epistulae | 25 | No | No | 0 | 0 |
| tlg0086.tlg045 | Aristotle | On Virtues and Vices | 25 | No | No | 0 | 0 |
| tlg0284.tlg021 | Aristides, Aelius | Orationes 21 | 25 | No | No | 0 | 0 |
| tlg0061.tlg005 | Pseudo-Lucian | Ocypus | 24 | No | No | 0 | 0 |
| tlg0062.tlg057 | Lucian of Samosata | Zeuxis | 24 | Yes | Yes | 2 | 2 |
| tlg0062.tlg047 | Lucian of Samosata | Eunuchus | 24 | Yes | Yes | 1 | 1 |
| tlg0540.tlg016 | Lysias | In Defense of Mantitheus_Before the Council: In Defense of Mantitheus at His Scrutiny | 24 | Yes | Yes | 1 | 1 |
| tlg1129.tlg001 | Anonymi de Barbarismo et Soloecismo | De barbarismo et soloecismo | 24 | No | No | 0 | 0 |
| tlg0014.tlg028 | Demosthenes | Against Aphobus II | 24 | Yes | Yes | 1 | 1 |
| tlg0007.tlg040 | Plutarch | Comparison of Nicias and Crassus | 24 | Yes | Yes | 1 | 1 |
| tlg0007.tlg003 | Plutarch | Comparison of Theseus and Romulus | 24 | Yes | Yes | 1 | 1 |
| tlg0059.tlg029 | Plato | Cleitophon | 24 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00406 | Libanius | Oratio 6 | 24 | No | No | 0 | 0 |
| tlg1286.tlg018 | Hermetica | Περὶ τῆς ὑπὸ τοῦ πάθους τοῦ σώματος ἐμποδιζομένης ψυχῆς | 23 | No | No | 0 | 0 |
| tlg0035.tlg003 | Moschus | Epitaphius Bios | 23 | No | No | 0 | 0 |
| tlg0014.tlg012 | Demosthenes | Philip’s Letter | 23 | Yes | Yes | 1 | 1 |
| tlg0593.1st1K001 | Gorgias of Leontini | Encomium of Helen | 23 | No | No | 0 | 0 |
| tlg4036.tlg023 | Proclus | Chrestomathy | 23 | No | No | 0 | 0 |
| tlg0540.tlg022 | Lysias | Against The Corn-Dealers | 23 | Yes | Yes | 1 | 1 |
| tlg0010.tlg001 | Isocrates | Against Euthynus | 23 | Yes | Yes | 1 | 1 |
| tlg0031.tlg002 | New Testament | Gospel of Mark | 23 | Yes | Yes | 1 | 1 |
| tlg0649.tlg002 | Lesbonax (Rhetorician) | Protrepticus A | 23 | No | No | 0 | 0 |
| tlg0620.tlg002 | Archytas of Tarentum | Fragmenta | 23 | No | No | 0 | 0 |
| pta0001.pta033 | Severian of Gabala | Homilia de quinque aetatibus mundi | 23 | No | No | 0 | 0 |
| tlg0533.tlg016 | Callimachus | Hymn to Apollo | 23 | No | No | 0 | 0 |
| tlg0014.tlg005 | Demosthenes | On the Peace | 23 | Yes | Yes | 1 | 1 |
| tlg1699.tlg002 | Teles Megarenesis | Περὶ αὐταρκείας | 23 | No | No | 0 | 0 |
| tlg0074.tlg006 | Arrian | Acies Contra Alanos | 23 | No | No | 0 | 0 |
| tlg0565.tlg002 | Soranus | De signis Fracturarum | 23 | No | No | 0 | 0 |
| tlg1319.tlg002 | Diogenes of Apollonia | Fragmenta | 23 | No | No | 0 | 0 |
| tlg0693.tlg002 | Albinus | Introductio in Platonem_Introduction to Plato's Dialogues | 23 | No | No | 0 | 0 |
| tlg0007.tlg034 | Plutarch | Comparison of Lysander and Sulla | 22 | Yes | Yes | 1 | 1 |
| tlg0010.tlg003 | Isocrates | Against Lochites | 22 | Yes | Yes | 1 | 1 |
| tlg0284.tlg007 | Aristides, Aelius | Orationes 7 | 22 | No | No | 0 | 0 |
| tlg0537.tlg012 | Epicurus | Epistula ad Menoeceum | 22 | No | No | 0 | 0 |
| tlg2200.tlg00408 | Libanius | Oratio 8 | 22 | No | No | 0 | 0 |
| tlg0527.tlg045 | Septuaginta | Aggaeus | 22 | Yes | Yes | 1 | 1 |
| tlg2050.tlg001 | Eunapius | Vitae Sophistarum | 22 | No | No | 0 | 0 |
| tlg0533.tlg015 | Callimachus | Hymn to Zeus | 22 | No | No | 0 | 0 |
| tlg1802.tlg001 | Versus heroici | Versus heroici | 22 | No | No | 0 | 0 |
| tlg0572.tlg001 | Gaius Romanus | Fragmenta | 22 | No | No | 0 | 0 |
| tlg0062.tlg014 | Lucian of Samosata | Judicium vocalium | 22 | Yes | Yes | 2 | 2 |
| tlg0007.tlg132 | Plutarch | De esu carnium II | 22 | Yes | Yes | 2 | 2 |
| pta9999.pta044 | Bible | Abdias | 22 | No | No | 0 | 0 |
| tlg0007.tlg099 | Plutarch | An vitiositas ad infelicitatem sufficia | 22 | Yes | Yes | 2 | 2 |
| tlg0010.tlg024 | Isocrates | To Archidamus | 22 | Yes | Yes | 1 | 1 |
| tlg0007.tlg141 | Plutarch | An Recte Dictum Sit Latenter Esse Vivendum | 22 | Yes | Yes | 1 | 1 |
| tlg1286.tlg002 | Hermetica | Dialogus (sine titulo) | 22 | No | No | 0 | 0 |
| tlg0014.tlg051 | Demosthenes | On the Trierarchic Crown | 22 | Yes | Yes | 1 | 1 |
| tlg1286.tlg016 | Hermetica | Ὅροι Ἀσκληπιοῦ πρὸς Ἄμμωνα βασιλέα | 22 | No | No | 0 | 0 |
| tlg0007.tlg017 | Plutarch | Comparison of Alcibiades and Coriolanus | 22 | Yes | Yes | 1 | 1 |
| tlg0031.tlg014 | New Testament | 2 Thessalonians_Second Thessalonians_Second Epistle to the Thessalonians_Second Letter to the Thessalonians | 21 | Yes | Yes | 1 | 1 |
| tlg0017.tlg012 | Isaeus | On Behalf of Euphiletus | 21 | Yes | Yes | 1 | 1 |
| tlg0284.tlg005 | Aristides, Aelius | Orationes 5 | 21 | No | No | 0 | 0 |
| tlg0551.tlg003 | Appianus of Alexandria | Italy | 21 | Yes | Yes | 1 | 1 |
| tlg0014.tlg011 | Demosthenes | Answer to Philip’s Letter | 21 | Yes | Yes | 1 | 1 |
| tlg0540.tlg009 | Lysias | For The Soldier | 21 | Yes | Yes | 1 | 1 |
| tlg2233.tlg002 | Pseudo-Polemon | Physiognomonica | 21 | No | No | 0 | 0 |
| tlg0093.tlg010x04 | Theophrastus | De Lassitudine | 21 | No | No | 0 | 0 |
| tlg2042.tlg084 | Origen | Fragmenta In Jeremiam (E Philocalia) | 21 | No | No | 0 | 0 |
| tlg1434.tlg004 | Hippias of Elis | Fragmenta | 21 | No | No | 0 | 0 |
| tlg0062.tlg006 | Lucian of Samosata | Muscae Encomium | 21 | Yes | Yes | 2 | 2 |
| tlg0627.tlg053 | Hippocrates | De diebus criticis | 21 | No | No | 0 | 0 |
| tlg0007.tlg046 | Plutarch | Comparison of Agesilaus and Pompey | 21 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00409 | Libanius | Oratio 9 | 21 | No | No | 0 | 0 |
| tlg0057.tlg107 | Galen | De experientia medica | 20 | No | No | 0 | 0 |
| tlg0565.tlg004 | Soranus | Vita Hippocratis | 20 | No | No | 0 | 0 |
| tlg0540.tlg004 | Lysias | On A Wound By Premeditation | 20 | Yes | Yes | 1 | 1 |
| tlg2972.tlg001 | Anonymi de Terrae Motibus | Anonymi Dissertatio De Terrae Motibus | 20 | No | No | 0 | 0 |
| tlg1750.tlg003 | Vitae Prophetarum | De prophetarum vita et obitu (recensio scholiis Hesychii aliorumque patrum in prophetas adjecta) | 20 | No | No | 0 | 0 |
| tlg0362.tlg001 | Carmina Delphis Inventa | Carmina Delphis Inventa | 20 | No | No | 0 | 0 |
| tlg1699.tlg003 | Teles Megarenesis | Περὶ φυγῆς | 20 | No | No | 0 | 0 |
| tlg1699.tlg004 | Teles Megarenesis | Περὶ συγκρίσεως πενίας καὶ πλούτου | 20 | No | No | 0 | 0 |
| tlg2042.tlg054 | Origen | Selecta in Jesum Nave | 20 | No | No | 0 | 0 |
| tlg4003.tlg003 | Marcianus, of Heraclea | Artemidori Geographia (Epitome Marciani) | 20 | No | No | 0 | 0 |
| tlg0527.tlg054 | Septuaginta | Susanna (translatio Graeca) | 20 | No | No | 0 | 0 |
| tlg0007.tlg135 | Plutarch | Epitome libri de animae procreatione in Timaeo | 20 | No | No | 0 | 0 |
| tlg1441.tlg001 | Iamblichus (Scr. Erot.) | Babyloniaca | 20 | No | No | 0 | 0 |
| tlg0627.tlg029 | Hippocrates | De haemorrhoidibus | 20 | No | No | 0 | 0 |
| tlg0031.tlg017 | New Testament | Titus_Epistle to Titus_Letter to Titus_Epistle of Paul to Titus_Letter of Paul to Titus | 19 | Yes | Yes | 1 | 1 |
| tlg0007.tlg100 | Plutarch | Animine an corporis affectiones sint peiores | 19 | Yes | Yes | 2 | 2 |
| tlg0358.tlg005 | Nicomachus of Gerasa | Problemata arithmetica | 19 | No | No | 0 | 0 |
| tlg1402.tlg002 | Hephaestion | Introductio metrica_Introduction to Meter | 19 | No | No | 0 | 0 |
| tlg0627.tlg045 | Hippocrates | De corde | 19 | No | No | 0 | 0 |
| pta0022.pta012 | Athanasius of Alexandria | Epistula ad Palladium | 19 | No | No | 0 | 0 |
| tlg0284.tlg011 | Aristides, Aelius | Orationes 11 | 19 | No | No | 0 | 0 |
| tlg0036.tlg001 | Bion of Phlossa | Epitaphius Adonis | 19 | No | No | 0 | 0 |
| tlg0527.tlg059 | Septuaginta | Bel et Draco (Theodotionis versio) | 19 | No | No | 0 | 0 |
| tlg3129.ogl001 | Theophylactus | Commentary on St. Cyril In XII Prophetas | 19 | No | No | 0 | 0 |
| tlg0007.tlg037 | Plutarch | Comparison of Lucullus and Cimon | 19 | Yes | Yes | 1 | 1 |
| tlg0086.tlg008 | Aristotle | De divinatione per somnum | 19 | No | No | 0 | 0 |
| tlg1486.tlg002 | Matron of Pitana | Fragmenta | 19 | No | No | 0 | 0 |
| tlg1286.tlg005 | Hermetica | Πρὸς Τὰτ υἱόν ὅτι ἀφανὴς θεὸς φανερώτατός ἐστιν | 19 | No | No | 0 | 0 |
| tlg2140.tlg001 | Iamblichus Alchemista | Fragmentum alchemica | 19 | No | No | 0 | 0 |
| tlg0540.tlg028 | Lysias | Against Ergocles_Against Ergocles: Supplementary | 19 | Yes | Yes | 1 | 1 |
| tlg0551.tlg006 | Appianus of Alexandria | Sicily and the Other Islands | 19 | Yes | Yes | 1 | 1 |
| tlg0284.tlg018 | Aristides, Aelius | Orationes 18 | 19 | No | No | 0 | 0 |
| tlg0552.tlg013 | Archimedes | Fragmenta | 19 | No | No | 0 | 0 |
| tlg1805.tlg002 | Vitae Homeri | Plutarchi vita | 18 | No | No | 0 | 0 |
| tlg0540.tlg023 | Lysias | Against Pancleon_Against Pancleon, Showing that He was not a Plataean | 18 | Yes | Yes | 1 | 1 |
| tlg0551.tlg002 | Appianus of Alexandria | Kings | 18 | Yes | Yes | 1 | 1 |
| tlg0010.tlg023 | Isocrates | To the Children of Jason | 18 | Yes | Yes | 1 | 1 |
| pta0022.pta011 | Athanasius of Alexandria | Epistula ad Ioannem et Antiochum | 18 | No | No | 0 | 0 |
| tlg0007.tlg009 | Plutarch | Comparison of Solon and Publicola | 18 | Yes | Yes | 1 | 1 |
| tlg0007.tlg056 | Plutarch | Comparison of Demosthenes and Cicero | 18 | Yes | Yes | 1 | 1 |
| tlg0007.tlg059 | Plutarch | Comparison of Demetrius and Antony | 18 | Yes | Yes | 1 | 1 |
| tlg0527.tlg058 | Septuaginta | Bel et Draco (translatio Graeca) | 18 | No | No | 0 | 0 |
| tlg0284.tlg041 | Aristides, Aelius | Orationes 41 | 18 | No | No | 0 | 0 |
| tlg0062.tlg003 | Lucian of Samosata | Bacchus | 18 | Yes | Yes | 2 | 2 |
| tlg0284.tlg006 | Aristides, Aelius | Orationes 6 | 18 | No | No | 0 | 0 |
| tlg0007.tlg062 | Plutarch | Comparison of Dion and Brutus | 18 | Yes | Yes | 1 | 1 |
| tlg1286.tlg009 | Hermetica | Περὶ νοήσεως καὶ αἰσθήσεως. [ὅτι ἐν μόνῳ τῷ θεῷ τὸ καλὸν καὶ ἀγαθόν ἐστιν, ἀλλαχόθι δὲ οὐδαμοῦ] | 18 | No | No | 0 | 0 |
| tlg0062.tlg002 | Lucian of Samosata | Hippias | 18 | Yes | Yes | 1 | 1 |
| tlg0627.tlg047 | Hippocrates | De visu | 18 | No | No | 0 | 0 |
| tlg0086.tlg011 | Aristotle | Epistulae | 18 | No | No | 0 | 0 |
| tlg0284.tlg017 | Aristides, Aelius | Orationes 17 | 18 | No | No | 0 | 0 |
| tlg0007.tlg053 | Plutarch | Comparison of Agis and Cleomenes and the Gracchi | 18 | Yes | Yes | 1 | 1 |
| tlg0657.tlg001 | Crateuas | Fragmenta | 18 | No | No | 0 | 0 |
| tlg0010.tlg029 | Isocrates | To Antipater | 17 | Yes | Yes | 1 | 1 |
| tlg4026.tlg003 | Anonymi in Aristotelis Artem Rhetoricam | Fragmentum paraphrasis in Aristotelis rhetorica | 17 | No | No | 0 | 0 |
| tlg1665.tlg001 | Seniores Apud Irenaeum | Reliquiae plurium anonymorum | 17 | No | No | 0 | 0 |
| tlg0638.tlg005 | Philostratus the Athenian | Nero | 17 | No | No | 0 | 0 |
| pta0100.pta004 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 4: Brief des Eusebius von Nikomedien an Paulinus von Tyrus | 17 | No | No | 0 | 0 |
| pta0100.pta001 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 1: Theologische Erklärung alexandrinischer Kleriker an Alexander von Alexandrien | 17 | No | No | 0 | 0 |
| tlg0012.tlg003 | Homer | Epigrams_Homer’s Epigrams | 17 | Yes | Yes | 1 | 1 |
| tlg0061.tlg004 | Pseudo-Lucian | Halcyon | 17 | Yes | Yes | 1 | 1 |
| tlg0010.tlg026 | Isocrates | To Timotheus | 17 | Yes | Yes | 1 | 1 |
| tlg2178.tlg002 | Cassius Longinus | Excerpta | 17 | No | No | 0 | 0 |
| tlg3135.tlg012 | Joannes Zonaras | Chronologia | 17 | No | No | 0 | 0 |
| tlg0062.tlg064 | Lucian of Samosata | Prometheus es in verbis | 17 | Yes | Yes | 2 | 2 |
| tlg0064.tlg001 | Hanno | Periplus Hannonis | 17 | No | No | 0 | 0 |
| tlg0284.tlg022 | Aristides, Aelius | Orationes 22 | 17 | No | No | 0 | 0 |
| tlg0007.tlg023 | Plutarch | Comparison of Pelopidas and Marcellus | 17 | Yes | Yes | 1 | 1 |
| tlg0007.tlg093 | Plutarch | An Virtus Doceri Possit | 17 | Yes | Yes | 2 | 2 |
| tlg1286.tlg004 | Hermetica | Πρὸς Τάτ ὁ κρατήρ ἡ μονάς | 16 | No | No | 0 | 0 |
| tlg0540.tlg027 | Lysias | Against Epicrates and his Fellow-envoys_Against Epicrates and his Fellow-envoys: Supplementary | 16 | Yes | Yes | 1 | 1 |
| tlg1699.tlg008 | Teles Megarenesis | Περὶ ἀπαθείας | 16 | No | No | 0 | 0 |
| tlg4102.tlg045 | Catenae (Novum Testamentum) | Catena in epistulam Joannis iii (catena Andreae) (e cod. Oxon. coll. nov. 58) | 16 | No | No | 0 | 0 |
| tlg0649.tlg003 | Lesbonax (Rhetorician) | Protrepticus B | 16 | No | No | 0 | 0 |
| tlg0062.tlg010 | Lucian of Samosata | Patriae encomium | 16 | Yes | Yes | 2 | 2 |
| tlg0007.tlg119 | Plutarch | De unius in republica dominatione, populari statu, et paucorum imperio | 16 | Yes | Yes | 2 | 2 |
| tlg0057.tlg071 | Galen | De hirudinibus, revulsione, cucurbitula, incisione et scarificatione | 16 | No | No | 0 | 0 |
| tlg0062.tlg061 | Lucian of Samosata | Hesiod | 16 | Yes | Yes | 2 | 2 |
| tlg4086.tlg002 | Agathodaemon | Ἀγαθοδαίμων εἰς τὸν χρησμὸν Ὀρφέως συναγωγὴ καὶ ὑπόμνημα_Explanation and Commentary on the Oracle of Orpheus | 16 | No | No | 0 | 0 |
| tlg0540.tlg015 | Lysias | Against Alcibiades 2_Against Alcibiades: For Refusal of Military Service | 16 | Yes | Yes | 1 | 1 |
| tlg1329.tlg001 | Dionysius Corinthius | Fragmenta | 16 | No | No | 0 | 0 |
| tlg1402.tlg004 | Hephaestion | De Signis | 16 | No | No | 0 | 0 |
| tlg1799.tlg013 | Euclid | Phaenomena (recensio b) | 16 | No | No | 0 | 0 |
| tlg0062.tlg054 | Lucian of Samosata | Dipsades | 16 | Yes | Yes | 2 | 2 |
| tlg0284.tlg019 | Aristides, Aelius | Orationes 19 | 16 | No | No | 0 | 0 |
| tlg0062.tlg056 | Lucian of Samosata | Herodotus | 16 | Yes | Yes | 2 | 2 |
| tlg0010.tlg025 | Isocrates | To the Rulers of the Mytilenaeans | 16 | Yes | Yes | 1 | 1 |
| pta0100.pta010 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 10: Fragmente eines Briefes des Eusebius von Caesarea an Euphration von Balaneae | 15 | No | No | 0 | 0 |
| tlg2200.tlg00407 | Libanius | Oratio 7 | 15 | No | No | 0 | 0 |
| tlg4102.tlgX01 | Catenae (Novum Testamentum) | Prooemium Pseudo-Oecumenii In Apocalypsin Commentarii (E Cod.) | 15 | No | No | 0 | 0 |
| tlg0062.tlg060 | Lucian of Samosata | Harmonides | 15 | Yes | Yes | 2 | 2 |
| tlg0014.tlg031 | Demosthenes | Against Onetor II | 15 | Yes | Yes | 1 | 1 |
| tlg0591.1st1K002 | Antisthenes | Odysseus | 15 | No | No | 0 | 0 |
| tlg0007.tlg014 | Plutarch | Comparison of Pericles and Fabius Maximus | 15 | Yes | Yes | 1 | 1 |
| tlg0046.tlg001 | Niciae Epistula | Epistula | 15 | No | No | 0 | 0 |
| tlg0093.tlg010x05 | Theophrastus | De Vertigine | 15 | No | No | 0 | 0 |
| tlg0081.tlg002 | Dionysius of Halicarnassus | De antiquis oratoribus | 15 | No | No | 0 | 0 |
| tlg0527.tlg040 | Septuaginta | Abdias | 15 | Yes | Yes | 1 | 1 |
| tlg0057.tlg025 | Galen | De bono habitu | 15 | No | No | 0 | 0 |
| tlg0007.tlg075 | Plutarch | De virtute et vitio | 15 | Yes | Yes | 2 | 2 |
| tlg0045.tlg001 | Artaxerxis Epistulae | Epistulae | 15 | No | No | 0 | 0 |
| tlg0540.tlg029 | Lysias | Against Philocrates_Against Philocrates: Supplementary | 15 | Yes | Yes | 1 | 1 |
| tlg0087.tlg030 | Aelius Herodianus | Συμπόσιον | 15 | No | No | 0 | 0 |
| pta0100.pta009 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 9: Fragment eines Briefes des Eusebius von Caesarea an Alexander von Alexandrien | 15 | No | No | 0 | 0 |
| tlg0062.tlg004 | Lucian of Samosata | Hercules | 15 | Yes | Yes | 2 | 2 |
| tlg0031.tlg026 | New Testament | Jude_Letter of Jude_Epistle of Jude | 15 | Yes | Yes | 1 | 1 |
| tlg0087.tlg025 | Aelius Herodianus | De figuris_Περὶ σχημάτων | 15 | No | No | 0 | 0 |
| tlg0552.tlg002 | Archimedes | Dimensio circuli | 14 | No | No | 0 | 0 |
| tlg0627.tlg041 | Hippocrates | De dentitione | 14 | No | No | 0 | 0 |
| tlg0010.tlg022 | Isocrates | To Dionysius | 14 | Yes | Yes | 1 | 1 |
| tlg0627.tlg035 | Hippocrates | De octimestri partu | 14 | No | No | 0 | 0 |
| tlg0633.tlg001 | Lysis | Epistula ad Hipparchum | 14 | No | No | 0 | 0 |
| tlg0555.tlg008 | Clement of Alexandria | Exhortation to Endurance or To the Newly Baptized (Fragment 44) | 14 | No | No | 0 | 0 |
| tlg0007.tlg122 | Plutarch | Comparationis Aristophanis et Menandri compendium | 14 | Yes | Yes | 2 | 2 |
| tlg0540.tlg011 | Lysias | Against Theomnestus 2 | 14 | Yes | Yes | 1 | 1 |
| tlg0086.tlg046 | Aristotle | De ventorum situ et nominibus | 14 | No | No | 0 | 0 |
| tlg1286.tlg014 | Hermetica | Ἀσκληπιῷ εὖ φρονεῖν | 14 | No | No | 0 | 0 |
| tlg1271.tlg004 | Clemens Romanus (Clement of Rome) | Contestatio [Sp.] | 14 | No | No | 0 | 0 |
| tlg1286.tlg006 | Hermetica | Ὅτι ἐν μόνῳ τῷ θεῷ τὸ ἀγαθόν ἐστιν, ἀλλαχόθι δὲ οὐδαμοῦ | 13 | No | No | 0 | 0 |
| tlg0007.tlg147 | Plutarch | Ἐκλογὴ περὶ τῶν ἀδυνάτων | 13 | No | No | 0 | 0 |
| ggm0001.ggm001 | Anonymous | Anametresis Pontou | 13 | No | No | 0 | 0 |
| pta0100.pta005 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 5: Referate eines | 13 | No | No | 0 | 0 |
| tlg1337.tlg003 | Dorotheus of Sidon | Fragmenta alia antiqua | 13 | No | No | 0 | 0 |
| tlg2042.tlg066 | Origen | Adnotationes in Genesim | 13 | No | No | 0 | 0 |
| tlg0540.tlg017 | Lysias | On The Property Of Eraton_On The Property Of Eraton: Against the Treasury | 13 | Yes | Yes | 1 | 1 |
| tlg4102.tlg044 | Catenae (Novum Testamentum) | Catena in epistulam Joannis ii (catena Andreae) (e cod. Oxon. coll. nov. 58). | 13 | No | No | 0 | 0 |
| tlg0057.tlg114 | Galen | De causis respirationis | 13 | No | No | 0 | 0 |
| tlg5022.tlg007 | Scholia in Euclidem | Scholia in Euclidis data et catoptrica | 13 | No | No | 0 | 0 |
| tlg1681.tlg001 | Solonis Epistulae | Epistulae | 13 | No | No | 0 | 0 |
| pta0100.pta008 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 8: Regeste eines Briefes | 13 | No | No | 0 | 0 |
| tlg0540.tlg034 | Lysias | Against The Subversion of the Ancestral Constitution_Against The Subversion of the Ancestral Constitution of Athens | 13 | Yes | Yes | 1 | 1 |
| tlg0044.tlg001 | Antiochus Epistolographus | Epistulae | 12 | No | No | 0 | 0 |
| tlg0284.tlg020 | Aristides, Aelius | Orationes 20 | 12 | No | No | 0 | 0 |
| tlg2042.tlg068 | Origen | Adnotationes in Leviticum (fragmenta e catenis) | 12 | No | No | 0 | 0 |
| tlg0057.tlg040 | Galen | De dignotione ex insomniis | 12 | No | No | 0 | 0 |
| tlg1805.tlg003 | Vitae Homeri | Vita Proculea (e Chrestomathia) | 12 | No | No | 0 | 0 |
| tlg4170.tlg001a | Vitae Pindari et varia de Pindaro | Vita Ambrosiana | 12 | No | No | 0 | 0 |
| tlg4170.tlg001b | Vitae Pindari et varia de Pindaro | Vita Thomana et hypothesis Olympiorum | 12 | No | No | 0 | 0 |
| tlg0627.tlg039 | Hippocrates | De exsectione foetus | 12 | No | No | 0 | 0 |
| tlg0031.tlg018 | New Testament | Philemon_Epistle to Philemon_Letter to Philemon_Epistle of Paul to Philemon_Letter of Paul to Philemon | 12 | Yes | Yes | 1 | 1 |
| tlg0284.tlg004 | Aristides, Aelius | Orationes 4 | 12 | No | No | 0 | 0 |
| tlg0552.tlg012 | Archimedes | Problema bovinum | 12 | No | No | 0 | 0 |
| tlg0540.tlg033 | Lysias | Olympic Oration | 12 | Yes | Yes | 1 | 1 |
| tlg2200.tlg00444 | Libanius | Oratio 44 | 12 | No | No | 0 | 0 |
| tlg0010.tlg030 | Isocrates | To Philip, II | 12 | Yes | Yes | 1 | 1 |
| pta0100.pta006 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 6: Fragment eines Briefes des Presbyters Georgius an Alexander von Alexandrien | 12 | No | No | 0 | 0 |
| tlg0575.tlg001 | Moschion Gnomologus | Sententiae | 12 | No | No | 0 | 0 |
| pta0100.pta007 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 7: Fragment eines Briefes des Presbyters Georgius an die »Arianer« in Alexandrien | 11 | No | No | 0 | 0 |
| tlg0062.tlg005 | Lucian of Samosata | Electrum | 11 | Yes | Yes | 2 | 2 |
| tlg1602.tlg001 | Philoxenus of Alexandria | Fragmenta | 11 | No | No | 0 | 0 |
| tlg0057.tlg035 | Galen | De venereis | 11 | No | No | 0 | 0 |
| tlg1805.tlg006 | Vitae Homeri | Vita quinta | 11 | No | No | 0 | 0 |
| tlg1447.tlg009 | Irenaeus, Saint, Bishop of Lyon | Fragmenta Synodicae Epistulae. | 11 | No | No | 0 | 0 |
| tlg1409.opp003 | Heraclides Ponticus | Epitoma to Res Publica Atheniensium | 11 | No | No | 0 | 0 |
| tlg0575.tlg002 | Moschion Gnomologus | Hypothecae | 11 | No | No | 0 | 0 |
| tlg0007.tlg137 | Plutarch | Compendium argumenti Stoicos absurdiora poetis dicere | 11 | Yes | Yes | 1 | 1 |
| tlg0233.tlg001 | Hipponax | Fragmentum (128) | 11 | No | No | 0 | 0 |
| pta0100.pta003 | Dokumente zur Geschichte des arianischen Streites (Athanasius Werke III) | Dok. 3: Regest eines Rundbriefes einer Synode in Bithynien | 11 | No | No | 0 | 0 |
| tlg1699.tlg005 | Teles Megarenesis | Περὶ συγκρίσεως πενίας καὶ πλούτου | 11 | No | No | 0 | 0 |
| tlg0013.tlg007 | Homeric Hymns | Hymn 7 to Dionysus | 11 | Yes | Yes | 1 | 1 |
| tlg0039.tlg001 | Mithridatis Epistula | Epistula | 11 | No | No | 0 | 0 |
| tlg0007.tlg020 | Plutarch | Comparison of Timoleon and Aemilius | 11 | Yes | Yes | 1 | 1 |
| tlg0007.tlg029 | Plutarch | Comparison of Philopoemen and Titus | 11 | Yes | Yes | 1 | 1 |
| tlg0509.tlg001 | Myia | Epistula ad Phyllidem | 11 | No | No | 0 | 0 |
| tlg1271.tlg003 | Clemens Romanus (Clement of Rome) | Epistula Petri ad Jacobum [Sp.] | 10 | No | No | 0 | 0 |
| tlg0643.opp003 | Anonymus Londinensis | Iatrica Fragmenta Reliqua | 10 | No | No | 0 | 0 |
| tlg1765.tlg004 | Vitae Aesopi | Vita Aesopi (fort. auctore Aphthonio) | 10 | No | No | 0 | 0 |
| tlg0010.tlg028 | Isocrates | To Alexander | 10 | Yes | Yes | 1 | 1 |
| tlg1286.tlg003 | Hermetica | Hieros logos | 10 | No | No | 0 | 0 |
| tlg0559.tlg005 | Hero of Alexandria | Catoptrica | 10 | No | No | 0 | 0 |
| tlg0087.tlg020 | Aelius Herodianus | Μονόβιβλον περὶ τοῦ ἦν | 10 | No | No | 0 | 0 |
| tlg0627.tlg014 | Hippocrates | Lex | 10 | No | No | 0 | 0 |
| tlg1626.tlg001 | Polycrates Ephesius | Fragmentum Synodicae Epistulae | 10 | No | No | 0 | 0 |
| tlg1402.tlg005 | Hephaestion | Fragmenta_Fragments | 10 | No | No | 0 | 0 |
| tlg1749.tlg001 | Vitae Hesiodi Particula | Vitae Hesiodi Particula | 10 | No | No | 0 | 0 |
| tlg0031.tlg025 | New Testament | 3 John_Third John_Third Epistle of John_Third Letter of John | 10 | Yes | Yes | 1 | 1 |
| tlg0591.1st1K001 | Antisthenes | Ajax | 10 | No | No | 0 | 0 |
| tlg2042.tlg069 | Origen | Adnotationes in Numeros | 10 | No | No | 0 | 0 |
| tlg0551.tlg010 | Appianus of Alexandria | Numidian Affairs | 10 | Yes | Yes | 1 | 1 |
| tlg0031.tlg024 | New Testament | 2 John_Second John_Second Epistle of John_Second Letter of John | 10 | Yes | Yes | 1 | 1 |
| tlg0627.tlg037 | Hippocrates | De virginum morbis | 10 | No | No | 0 | 0 |
| tlg1805.tlg005 | Vitae Homeri | Vita quinta | 10 | No | No | 0 | 0 |
| tlg1286.tlg008 | Hermetica | Ὅτι οὐδὲν τῶν ὄντων ἀπόλλυται, ἀλλὰ τὰς μεταβολὰς ἀπωλείας καὶ θανάτους πλανώμενοι λέγουσιν | 10 | No | No | 0 | 0 |
| tlg0035.tlg005 | Moschus | Fragmenta | 9 | No | No | 0 | 0 |
| tlg1264.tlg003 | Chrysippus | Fragmenta quae ad explicationem carminum Homericorum pertinent | 9 | No | No | 0 | 0 |
| tlg2042.tlg055 | Origen | Selecta in Judices | 9 | No | No | 0 | 0 |
| tlg0632.tlg002 | Pythagoras | Epistulae | 9 | No | No | 0 | 0 |
| tlg0552.tlg009 | Archimedes | Stomachion | 9 | No | No | 0 | 0 |
| tlg0087.tlg023 | Aelius Herodianus | Περὶ ἀντωνυμιῶν | 9 | No | No | 0 | 0 |
| tlg1705.tlg001 | Thales | Epistulae | 9 | No | No | 0 | 0 |
| tlg0013.tlg019 | Homeric Hymns | Hymn 19 to Pan | 9 | Yes | Yes | 1 | 1 |
| tlg0007.tlg043 | Plutarch | Comparison of Sertorius and Eumenes | 9 | Yes | Yes | 1 | 1 |
| tlg0035.tlg001 | Moschus | Eros Drapeta | 9 | No | No | 0 | 0 |
| tlg0540.tlg005 | Lysias | For Callias | 8 | Yes | Yes | 1 | 1 |
| tlg0627.tlg040 | Hippocrates | De anatomia | 8 | No | No | 0 | 0 |
| tlg0083.tlg003 | Dionysius of Byzantium | De Bospori Navigatione | 8 | No | No | 0 | 0 |
| tlg0036.tlg002 | Bion of Phlossa | Epithalamium Achillis et Deidameiae | 8 | No | No | 0 | 0 |
| tlg0087.tlg009a | Aelius Herodianus | Ἐκ τῶν Ἡρωδιανοῦ ὑπομνημάτων τῶν περὶ παθῶν Διδύμου | 8 | No | No | 0 | 0 |
| tlg1805.tlg008 | Vitae Homeri | Tzetzae vita | 8 | No | No | 0 | 0 |
| tlg2970.tlg001 | Severus Philosophus | Περὶ ψυχῆς (fragmentum) | 8 | No | No | 0 | 0 |
| tlg1286.tlg007 | Hermetica | Ὅτι μέγιστον κακὸν ἐν ἀνθρώποις ἡ περὶ τοῦ θεοῦ ἀγνωσία | 8 | No | No | 0 | 0 |
| tlg0087.tlg019 | Aelius Herodianus | Περὶ μετοχῶν | 8 | No | No | 0 | 0 |
| tlg0557.tlg004 | Epictetus | Gnomologium Epicteteum (e Stobaei libris 1-2) | 8 | No | No | 0 | 0 |
| tlg1699.tlg001 | Teles Megarenesis | Περὶ τοῦ δοκεῖν καὶ τοῦ εἶναι | 8 | No | No | 0 | 0 |
| tlg2042.tlg061 | Origen | Fragmenta ex commentariis in Ezechielem | 8 | No | No | 0 | 0 |
| tlg0629.tlg001 | Periander | Epistulae | 8 | No | No | 0 | 0 |
| tlg2959.tlg010 | Methodius | Fragmenta Incerta [Sp.] | 8 | No | No | 0 | 0 |
| tlg0643.tlg002 | Anonymus Londinensis | Anonymus Londinensis Fragmenta | 8 | No | No | 0 | 0 |
| tlg2018.tlg008 | Eusebius of Caesarea | Epistula ad Flacillum | 8 | No | No | 0 | 0 |
| tlg4170.tlg001c | Vitae Pindari et varia de Pindaro | Vita metrica | 8 | No | No | 0 | 0 |
| tlg0618.tlg001 | Antigoni Epistula | Epistula | 8 | No | No | 0 | 0 |
| tlg4170.tlg001d | Vitae Pindari et varia de Pindaro | Pentathlon et de novem lyricis | 8 | No | No | 0 | 0 |
| tlg0284.tlg055 | Aristides, Aelius | Orationes 55 | 7 | No | No | 0 | 0 |
| tlg0074.tlg008 | Arrian | Epistula ad Lucium Gellium | 7 | No | No | 0 | 0 |
| tlg2042.tlg067 | Origen | Adnotationes in Exodum | 7 | No | No | 0 | 0 |
| tlg1699.tlg006 | Teles Megarenesis | Περὶ τοῦ μὴ εἶναι τέλος ἡδονήν | 7 | No | No | 0 | 0 |
| tlg0627.tlg013 | Hippocrates | Iusiurandum | 7 | No | No | 0 | 0 |
| tlg0093.tlg010x07 | Theophrastus | De Animi Defectione | 7 | No | No | 0 | 0 |
| tlg2042.tlg015 | Origen | Fragmentum In Librum Primum Regnorum (In Catenis de Cantico Canticorum) | 7 | No | No | 0 | 0 |
| tlg0639.tlg001 | Menecrates Medicus | Epistula | 7 | No | No | 0 | 0 |
| tlg0666.tlg001 | Adrianus of Tyre | Declamatio | 7 | No | No | 0 | 0 |
| tlg1699.tlg007 | Teles Megarenesis | Περὶ περιστάσεων | 7 | No | No | 0 | 0 |
| tlg1799.tlg017 | Euclid | Epigramma | 7 | No | No | 0 | 0 |
| tlg1765.tlg005 | Vitae Aesopi | Βιβλίον μυθικὸν τοῦ Αἰσώπου | 7 | No | No | 0 | 0 |
| tlg2022.tlg060 | Gregory of Nazianzus | Carmina moralia | 7 | No | No | 0 | 0 |
| tlg2042.tlg012 | Origen | Fragmentum In Lamentationes (In Catenis de Octateucho) | 7 | No | No | 0 | 0 |
| tlg2042.tlg071 | Origen | Adnotationes in Jesu filium Nave (fragmenta e catenis) | 7 | No | No | 0 | 0 |
| tlg0005.tlg003 | Theocritus | Syrinx | 7 | No | No | 0 | 0 |
| tlg1805.tlg004 | Vitae Homeri | Vita quarta | 7 | No | No | 0 | 0 |
| tlg0013.tlg001 | Homeric Hymns | Hymn 1 to Dionysus | 6 | Yes | Yes | 1 | 1 |
| tlg0081.tlg007 | Dionysius of Halicarnassus | Libri secundi de antiquis oratoribus reliquiae | 6 | No | No | 0 | 0 |
| tlg0087.tlg028 | Aelius Herodianus | Περὶ μονοσυλλάβων | 6 | No | No | 0 | 0 |
| tlg0676.tlg001 | Aglaias, Byzantius | Adversus suffusiones incipientes_Remedy against Incipient Cataracts | 6 | No | No | 0 | 0 |
| tlg2042.tlg072 | Origen | Adnotationes in Judices | 6 | No | No | 0 | 0 |
| tlg0013.tlg006 | Homeric Hymns | Hymn 6 to Aphrodite | 6 | Yes | Yes | 1 | 1 |
| tlg1286.tlg017 | Hermetica | Dialogus (sine titulo) | 6 | No | No | 0 | 0 |
| tlg1805.tlg007 | Vitae Homeri | Vita septima | 6 | No | No | 0 | 0 |
| tlg2189.tlg003 | Callinicus | Fragmenta | 6 | No | No | 0 | 0 |
| tlg0013.tlg027 | Homeric Hymns | Hymn 27 to Artemis | 6 | Yes | Yes | 1 | 1 |
| tlg1805.tlg009 | Vitae Homeri | Eustathii vita | 6 | No | No | 0 | 0 |
| tlg0013.tlg032 | Homeric Hymns | Hymn 32 To Selene | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg031 | Homeric Hymns | Hymn 31 to Helios | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg033 | Homeric Hymns | Hymn 33 To the Dioscuri | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg030 | Homeric Hymns | Hymn 30 to Earth | 6 | Yes | Yes | 1 | 1 |
| tlg0087.tlg006 | Aelius Herodianus | Περὶ Ἀττικῆς προσῳδίας | 6 | No | No | 0 | 0 |
| tlg0013.tlg028 | Homeric Hymns | Hymn 28 to Athena | 6 | Yes | Yes | 1 | 1 |
| tlg0013.tlg008 | Homeric Hymns | Hymn 8 to Ares | 5 | Yes | Yes | 1 | 1 |
| tlg0087.tlg024 | Aelius Herodianus | Περὶ ἐπιρρημάτων | 5 | No | No | 0 | 0 |
| tlg0013.tlg029 | Homeric Hymns | Hymn 29 to Hestia | 5 | Yes | Yes | 1 | 1 |
| tlg0013.tlg018 | Homeric Hymns | Hymn 18 to Hermes | 5 | Yes | Yes | 1 | 1 |
| tlg0013.tlg026 | Homeric Hymns | Hymn 26 To Dionysus | 5 | Yes | Yes | 1 | 1 |
| tlg2138.tlg001 | Canticum Euripidis | Ex Orestis Stasimo I | 5 | No | No | 0 | 0 |
| ogl0001.ogl001 | Pinytus, Saint, Bishop of Knossos | De Epistola Pinyti ad Dionysium | 5 | No | No | 0 | 0 |
| tlg0542.tlg001 | Julius Pollux | Onomasticon | 5 | No | No | 0 | 0 |
| tlg2959.tlg008 | Methodius | De Martyribus (Fragmenta) | 5 | No | No | 0 | 0 |
| tlg0093.tlg010x08 | Theophrastus | De Nervorum Resolutione | 5 | No | No | 0 | 0 |
| tlg0013.tlg015 | Homeric Hymns | Hymn 15 To Heracles | 5 | Yes | Yes | 1 | 1 |
| tlg2139.tlg001 | Epitaphium Sicili | Sicili Epitaphium | 4 | No | No | 0 | 0 |
| tlg0013.tlg009 | Homeric Hymns | Hymn 9 to Artemis | 4 | Yes | Yes | 1 | 1 |
| tlg0087.tlg015 | Aelius Herodianus | Μονόβιβλον περὶ τοῦ ὕδωρ | 4 | No | No | 0 | 0 |
| tlg0284.tlg028 | Aristides, Aelius | Orationes 28 | 4 | No | No | 0 | 0 |
| tlg0013.tlg020 | Homeric Hymns | Hymn 20 To Hephaestus | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg025 | Homeric Hymns | Hymn 25 To the Muses and Apollo | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg022 | Homeric Hymns | Hymn 22 To Poseidon | 4 | Yes | Yes | 1 | 1 |
| tlg2039.tlg003 | Diophantus Alexandrinus | Fragmentum [Sp.] (e cod. Paris. suppl. gr. 387, fol. 181r) | 4 | No | No | 0 | 0 |
| tlg0087.tlg016 | Aelius Herodianus | Περὶ τοῦ ζώς | 4 | No | No | 0 | 0 |
| tlg0013.tlg010 | Homeric Hymns | Hymn 10 to Aphrodite | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg014 | Homeric Hymns | Hymn 14 to the Mother of the Gods | 4 | Yes | Yes | 1 | 1 |
| tlg0087.tlg032 | Aelius Herodianus | Εἰς τὴν Ἀπολλωνίου εἰσαγωγήν | 4 | No | No | 0 | 0 |
| tlg0013.tlg016 | Homeric Hymns | Hymn 16 To Asclepius | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg021 | Homeric Hymns | Hymn 21 To Apollo | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg017 | Homeric Hymns | Hymn 17 To the Dioscuri | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg011 | Homeric Hymns | Hymn 11 To Athena | 4 | Yes | Yes | 1 | 1 |
| tlg0013.tlg024 | Homeric Hymns | Hymn 24 To Hestia | 4 | Yes | Yes | 1 | 1 |
| tlg0087.tlg031 | Aelius Herodianus | Προτάσεις | 4 | No | No | 0 | 0 |
| tlg0013.tlg012 | Homeric Hymns | Hymn 12 to Hera | 4 | Yes | Yes | 1 | 1 |
| tlg1126.tlg003 | Anubion, Poeta Astrologus | Fragmenta | 4 | No | No | 0 | 0 |
| tlg0013.tlg023 | Homeric Hymns | Hymn 23 to Zeus | 4 | Yes | Yes | 1 | 1 |
| tlg0087.tlg005 | Aelius Herodianus | Περὶ πνευμάτων | 4 | No | No | 0 | 0 |
| tlg4086.tlg001 | Agathodaemon | Fragmentum alchemicum_Alchemical Fragment | 4 | No | No | 0 | 0 |
| tlg0087.tlg017 | Aelius Herodianus | Περὶ συζυγιῶν | 4 | No | No | 0 | 0 |
| tlg0013.tlg013 | Homeric Hymns | Hymn 13 to Demeter | 4 | Yes | Yes | 1 | 1 |
| tlg0087.tlg029 | Aelius Herodianus | Περὶ γάμου καὶ συμβιώσεως | 4 | No | No | 0 | 0 |
| tlg0087.tlg014 | Aelius Herodianus | Εἰς τὸ περὶ γενῶν Ἀπολλωνίου ὑπόμνημα | 4 | No | No | 0 | 0 |
