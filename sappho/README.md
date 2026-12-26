# Sappho for ClassicsViewer

Neither Perseus nor First1KGreek has a text of Sappho. This module adds her fragments to the full and extended databases as a Greek work (`tlg0009.tlg001`).

- 232 sections, 1,301 lines, in the usual modern numbering
- English by E. M. Cox (1924) for 112 sections, and by Claude Opus 5.6 (AI) for 119

## Build

```bash
cd sappho && python3 create_sappho_database.py && cd ..
```

This needs no downloads and takes about a second. It writes `sappho_texts.db`, which `data-prep/assemble_database.py` merges, and `sappho_texts.db.zip`.

## Sources and licences

| File in `data/` | Source | Licence |
|---|---|---|
| `greek_text.json` | [The Digital Sappho: Text and Commentary](https://digitalsappho.org/), ed. Heather Waddell (2018) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `translation_cox_1924.json` | Edwin Marion Cox, *The Poems of Sappho* (1924), via [Wikisource](https://en.wikisource.org/wiki/The_Poems_of_Sappho) | Public domain in the United States |
| `translation_claude_opus_5_6.json` | Written by the AI model Claude Opus 5.6 from `greek_text.json`, December 2026 | CC BY-SA 4.0, as an adaptation of that text |

Two groups of sections in `greek_text.json` are not from The Digital Sappho: the eight labelled "Cox …" are from Cox's book, and the three epigrams are from Greek Wikisource. Some of these may not be by Sappho.

The Digital Sappho pages were reformatted into numbered lines, and their notes and commentary were left out.

## Known limits

- **The AI translations have not been reviewed by a specialist.** They cover sections that Cox does not translate, or translates only in part. The scraps and one-word fragments are the least certain. They have their own translator label and file: to leave them out, remove the file from `TRANSLATION_FILES` in the build script.
- The Digital Sappho has no fragments 10, 11, 13, 14 and 89.
- 13 papyrus scraps have no English, because they have almost no readable words.
- Square brackets mark letters restored by editors, and dots below mark doubtful ones. The text shows them. The word index behind the occurrence search leaves them out, so restored words are found like any other.
- Tapping a word that contains a bracket looks up only the part before or after the bracket.
- There is no interlinear translation yet.
