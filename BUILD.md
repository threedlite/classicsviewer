# Build Guide for Classics Viewer

Step-by-step instructions to build and run Classics Viewer from a fresh clone.

## Prerequisites

Before starting, ensure you have:

- **Git** - for cloning repositories
- **Python 3.13+** - for database creation (cltk 2.x requires 3.13+)
- **Java 17+** - required for Gradle/Android builds (JDK, not just JRE)
  - macOS: `brew install openjdk@17` or install from [Adoptium](https://adoptium.net/)
  - Verify with: `java -version`
- **Android SDK** - Install via one of these methods:
  - **Android Studio** (recommended): Download from [developer.android.com](https://developer.android.com/studio)
  - **Command-line tools only**: Download from [Android SDK](https://developer.android.com/studio#command-tools)
  - After installation, set `ANDROID_HOME` environment variable or create `local.properties`:
    ```bash
    # Option 1: Set environment variable (add to ~/.zshrc or ~/.bashrc)
    export ANDROID_HOME=$HOME/Library/Android/sdk  # macOS default
    export PATH=$PATH:$ANDROID_HOME/platform-tools

    # Option 2: Create local.properties in project root
    echo "sdk.dir=$HOME/Library/Android/sdk" > local.properties
    ```
- **Android device or emulator** - Android 7.0+ (API 24+; minSdk was raised from 21 to 23 for the Play Age Signals API, then to 24 because Play automatic protection requires it)
- **~15GB free disk space** - for data sources, build artifacts, and optional OGA corpus

## Step 1: Clone the Repository

```bash
git clone https://github.com/threedlite/classicsviewer.git
cd classicsviewer
```

## Step 2: Clone Data Sources

⚠ **IMPORTANT: ALL data sources in this step must be cloned, downloaded, and extracted BEFORE starting any builds in Steps 5-7.** Module builds will fail or produce incomplete/empty databases if their required data sources are missing. Complete this entire step first.

The app requires several upstream repositories containing classical texts and dictionaries.

```bash
cd data-sources

# Required for sample/full database (Greek and Latin texts)
git clone https://github.com/PerseusDL/canonical-greekLit.git
git clone https://github.com/PerseusDL/canonical-latinLit.git
git clone https://github.com/PerseusDL/canonical-pdlrefwk.git
git clone https://github.com/PerseusDL/perseus_catalog.git

# Required for Latin dictionary
git clone https://github.com/mk270/whitakers-words.git

# Required for lemma mappings
git clone https://github.com/PerseusDL/treebank_data.git

cd ..
```

**Required: Latin gloss package (`lsgloss/lewis-short-glosses.zip`)**

⚠ **The Latin module build FAILS without this file.**
`latin/build_modules/load_gloss_package.py` reads it and exits with
`ERROR: dictionary package not found` if it is absent.

It is a curated Lewis & Short gloss set in the app's own importable format
(`DICTIONARY_IMPORT_FORMAT.md`) — three CSVs at the archive root:
`dictionary.csv`, `morphology.csv`, `normalization_rules.csv`. It is consumed
**unmodified**; nothing in this repo writes to it.

It exists because Whitaker's data files contain no `sum` at all — the Ada
program handles irregular verbs in code — so without the package `est` glosses
as "eject/emit" (*edo*) for 55,286 tokens. See
`latin/LATIN_GLOSS_PIPELINE.md` §5.

The zip is a build artifact of a separate `lsgloss` repository and is **not yet
wired into this setup step**. Obtain it and place it at
`lsgloss/lewis-short-glosses.zip` before building Latin. Once the source repo is
published, add its clone + build here alongside the sources above.

Verify with:
```bash
unzip -l lsgloss/lewis-short-glosses.zip   # expect the three CSVs at the root
```

**Extract included dictionaries:**
```bash
cd data-sources

# Extract Cunliffe Homeric dictionary (included as reference file)
unzip -o cunliffe.zip.reference

cd ..
```

**Required for extended database** (791 authors, 15 languages):

```bash
cd data-sources

# First1KGreek corpus (300+ additional Greek authors, ~1.7GB) - REQUIRED for extended
git clone https://github.com/OpenGreekAndLatin/First1KGreek.git

# Patristic Text Archive (Greek church fathers, ~170MB) - REQUIRED for extended
git clone https://github.com/PatristicTextArchive/pta_data.git

cd ..
```

**Required for language module builds** (extended mode):
```bash
cd data-sources
# Hebrew Bible and lexicon - REQUIRED for Hebrew module
git clone https://github.com/openscriptures/morphhb.git
git clone https://github.com/openscriptures/HebrewLexicon.git
# Coptic texts (~1.2GB) - REQUIRED for Coptic module
git clone https://github.com/CopticScriptorium/corpora.git
# Sanskrit DCS corpus (~3GB) - REQUIRED for Sanskrit module (treebank + dictionary + CoNLL-U)
git clone https://github.com/OliverHellwig/sanskrit.git
# Persian texts - REQUIRED for Persian module (Hafez Divan)
git clone https://github.com/PerseusDL/canonical-farsiLit.git
cd ..
```

The following repo is cloned but not currently processed by the database build (future support):
```bash
cd data-sources
# Arabic texts (Arabic module uses bundled data in arabic/data-sources/ instead)
git clone https://github.com/cltk/arabic_text_perseus.git
cd ..
```

**Required** - OGA corpus for Greek lemma coverage (8.6GB download):

⚠ **The OGA corpus must be downloaded and extracted before building the Greek module (Step 6).** The Greek module build depends on OGA lemma data; it cannot start without it.

```bash
cd data-sources

# Opera Graeca Adnotata corpus - provides 268K Greek lemma mappings
curl -L -O https://zenodo.org/records/14206061/files/opera_graeca_adnotata_v0.2.0.zip

# ⚠ ZIP64 format (7.8 GB) — standard `unzip` WILL FAIL. Use ditto (macOS) or 7z (Linux):
ditto -x -k opera_graeca_adnotata_v0.2.0.zip .
# Verify: ls opera_graeca_adnotata_v0.2.0/workspace/oga.zip

cd ..
```
If you skip this download, add `--skip-oga` to the database assembly command in Step 7 — but the resulting DB will be missing essential Greek dictionary data and must not be shipped.

**Required** - GLAUx corpus for high-accuracy Greek morphology/lemma annotation:

⚠ **GLAUx must be cloned before interlinear generation (Step 5).** Without it, the interlinear generator falls back to lower-accuracy heuristics for compound participles and other homograph-prone forms — Homer, Plato, Plutarch etc. get noticeably worse glosses (e.g. ἐξιόντος defaulting to εἰμί "be" instead of εἶμι "go"). With GLAUx present, the generator gets 97.2% morph and 98.8% lemma accuracy direct from the treebank for 20M tokens covering the same Perseus/First1KGreek corpora we use.

```bash
cd data-sources

# GLAUx Ancient Greek treebank — 20M tokens, ~250 MB
git clone --depth=1 https://github.com/alekkeersmaekers/glaux.git

# Verify: data-sources/glaux/metadata.txt and data-sources/glaux/xml/ must exist
ls glaux/metadata.txt glaux/xml/ | head -5

cd ..
```
If absent, `generate_interlinear.py` prints `GLAUx directory not found` and falls back to heuristics; the build still completes, but gloss quality is degraded for compound forms.

**GLAUx licence filter.** GLAUx records, per text, the licence of the source
text it annotated (`metadata.txt`, column `SOURCE_LICENSE`; the column
`TREEBANK_ANNOTATIONS` names the treebank the annotations came from).
`glaux_loader.py` uses a GLAUx text only when its source licence is CC BY,
CC BY-SA, CC BY-NC or CC BY-NC-SA (any version), or when the `SOURCE` column
states the source edition is public domain (the `Loeb (public domain)` rows,
which carry no licence). Other texts with no licence recorded (`NA`), the GPL
and OpenEdition texts and every ND licence are
excluded, and an excluded work is not used for gap-filling beside the Perseus
treebank either; CLTK annotates those works. NonCommercial material is kept
on purpose: this project is not commercial. A downstream commercial use would
have to drop the NC source texts and the PROIEL / Gorman annotations
(CC BY-NC-SA) itself; the annotation source is not a filter criterion here,
and the licence screen names both treebanks and their licences. The loader
prints an exclusion report at start-up (172 of 1,408 works with
the 2026 clone: 166 `NA`, 6 other) and raises if the metadata
lacks the three columns. The rule lives in the loader, not in a per-work list.

**Required for Coptic dictionary** (11,284 entries — build succeeds without it but produces 0 dictionary entries):
```bash
mkdir -p coptic/data-sources
curl -L -o coptic/data-sources/Comprehensive_Coptic_Lexicon-v1.2-2020.xml \
  "https://raw.githubusercontent.com/KELLIA/dictionary/master/xml/Comprehensive_Coptic_Lexicon-v1.2-2020.xml"
```

**Sanskrit Bhagavad Gita** (download + parse, needed before Sanskrit build):
```bash
cd sanskrit/data-sources
bash download_bhagavad_gita_sanskrit.sh   # 18 chapters from Sanskrit Wikisource
bash download_bhagavad_gita_english.sh    # Arnold translation
bash download_bhagavad_gita_besant.sh     # Besant translation
python3 parse_bhagavad_gita_sanskrit.py
python3 parse_bhagavad_gita_english.py
python3 parse_bhagavad_gita_besant.py
cd ../..
```
⚠ Without this, the Sanskrit build silently skips Bhagavad Gita (700 verses, 2 translations).

## Step 3: Download Wiktionary Dumps

The morphological analysis uses a cached extraction from Wiktionary. Use the bundled script to download the dump and rebuild the cache:

```bash
cd greek/wiktionary-processing
./build_greek_pages_cache.sh --el    # Downloads en+el dumps (~1.8 GB total), extracts Greek pages cache (~5 min)
cd ../..
```

The script is idempotent — if the dump is already downloaded, it skips to extraction. If the cache already exists, it regenerates it from the dump (useful after a Wiktionary update).

**Note**: The repository may include a pre-existing `all_greek_wiktionary_pages.json` cache, but it can be stale. Re-running the script ensures you get the latest Wiktionary data (~137k Greek pages as of Apr 2026).

## Step 4: Set Up Python Environment

```bash
# Create virtual environment (Python 3.13+ required)
python3 -m venv venv

# Install dependencies
venv/bin/pip install -r data-prep/requirements.txt
```

⚠ **One venv for the whole project.** Scripts in `sanskrit/run_build.sh` and `greek/build_modules/generate_interlinear/run_interlinear_no_sleep.sh` reference `<project-root>/venv`. Do NOT use `source venv/bin/activate` for multiprocessing scripts — worker processes inherit the system Python, not the activated venv. Use `./venv/bin/python3` or the wrapper scripts instead.

## CRITICAL: Build Order — Do Not Skip Ahead

⚠ **Steps 2, 3, and 4 are prerequisites. ALL of them must be fully complete before starting ANY build in Steps 5, 6, or 7.**

Specifically:
- **Every** repo in Step 2 must be cloned (not just started — finished)
- **Every** download in Step 2 must be downloaded AND extracted (OGA, GLAUx, Coptic lexicon, Sanskrit BG)
- **All** Wiktionary dumps in Step 3 must be downloaded, verified, and cached
- The Python venv in Step 4 must be set up with all dependencies installed

**Why this matters**: Module builds that run without their data sources will silently produce empty or incomplete databases. These bad databases then propagate downstream — interlinear generation reads dictionary data from them and produces bad glosses, assembly merges them into the final DB, and the shipped app has missing content. There is no shortcut. If a prerequisite is still downloading, wait for it.

### Extended mode end-to-end build sequence

The extended build has a strict four-phase pipeline. Each phase depends on the previous one being fully complete:

1. **Prerequisites** (Steps 2-4) — clone all repos, download and extract OGA, download Wiktionary dumps, set up venv
2. **Module builds** (Step 6) — build all language module DBs (Greek, Latin, Sanskrit, etc.). OGA must be installed first.
3. **First assembly** (Step 7) — `assemble_database.py extended` merges all module DBs, inserts OGA lemmas, builds the base extended DB (~500K translations)
4. **Interlinear generation** (Step 5) — generates interlinear XMLs for both Greek (~7 hours, 2,048 works) and Latin (**~51 min**, 230 works). Both read dictionary and OGA lemma data from the assembled DB to produce glosses. Without OGA in the DB, glosses will be incomplete.
5. **Greek and Latin rebuild** (Step 6 again) — rebuild Greek and Latin module DBs importing their new interlinear XMLs
6. **Second assembly** (Step 7 again) — re-assembles with interlinear, bringing translations to ~3.3M
7. **Topical packs** (Step 7, "Topical packs") — `topical/build_topical_pack.py greek` then `latin` (~12 min + ~1.5 min). Reads passages and interlinear bags from the assembled extended DB, selecting interlinear rows by the exact translator name, so it must be rebuilt after every second assembly. This is part of the sequence, not a follow-up.

**Do NOT start a later phase before the previous one is fully complete.**

## Why four interlinear files are committed

Four generated interlinear files are tracked in git, out of ~4,400 that are not:

```
greek/interlinear_output/tlg0012.tlg001.perseus-eng99.xml   Homer, Iliad
greek/interlinear_output/tlg0012.tlg002.perseus-eng99.xml   Homer, Odyssey
latin/interlinear_output/phi0690.phi003.perseus-eng99.xml   Vergil, Aeneid
latin/interlinear_output/phi0690.phi003.interlinear.txt
```

**This is deliberate.** They are exactly the works the *sample* builds import:

```python
# latin/create_latin_database.py
if mode == "sample":
    sample_interlinear_allowlist = {"phi0690.phi003"}   # Aeneid

# greek/create_greek_database.py:15
#   sample — SAMPLE_AUTHORS.csv curated authors, Homer interlinear only
```

Committing them lets the **sample build reproduce from a clean clone without
running interlinear generation first** — which otherwise costs ~47 min for Latin
and ~6 h for Greek. Since the sample database is what ships inside the APK, that
matters.

Do not delete or gitignore them.

**Consequence to be aware of for `full` / `extended`:** both module builds abort
when the interlinear directory holds *more than zero but implausibly few* files,
which is the signature of a partial generation:

```
latin/create_latin_database.py:342   aborts if 0 < available < 50
greek/create_greek_database.py:192   aborts if 0 < work_ids < 100
```

On a clean clone those directories hold the four sample files, so a first
`full`/`extended` module build will hit that guard until interlinear generation
has been run. That is the documented three-pass order (Step 5 before the pass-2
module builds); the guard is doing its job, not misfiring.

---

## Step 5: Generate Interlinear Translations (Extended Mode Only)

⚠ **This is the most time-consuming step and the most commonly skipped — but without it, ~80% of translation data is missing.** The interlinear XMLs are NOT committed to git (too large). They must be regenerated on every fresh clone.

⚠ **Strict ordering — chicken and egg.** The interlinear generator reads OGA lemmas from the *assembled* extended DB (it aborts if it sees 0 OGA entries). The first extended assembly in turn reads `greek/greek_texts_extended.db`. So the from-scratch order is:
1. Greek extended **pass 1** (bootstrap, empty `interlinear_output/`) → writes `greek/greek_texts_extended.db`.
2. First extended assembly → writes `data-prep/perseus_texts_extended.db` with OGA lemmas.
3. Interlinear generation reads the *assembled* DB and writes XMLs into `greek/interlinear_output/`.
4. Greek extended **pass 2** rebuilds `greek/greek_texts_extended.db` importing the fresh XMLs.
5. Second extended assembly produces the shippable DB.

If OGA was not installed before the assembly, **interlinear generation will hard-abort** on startup with `Database has 0 OGA lemma entries` — the build breaks, it does not silently degrade. Install OGA (Step 2) and re-run the assembly before retrying interlinear.

```bash
cd greek/build_modules/generate_interlinear

# Greek interlinear (~7 hours, 8 workers, ~2,048 works).
# DB MUST be the assembled extended DB (not the Greek-only module DB) — the
# generator checks for OGA lemma entries on startup and aborts if absent.
# OGA lemmas are inserted by assemble_database.py, not by greek/run_build.sh.
./run_interlinear_no_sleep.sh INTERLINEAR_ALL_GREEK_WITH_IDS.csv ../../../data-prep/perseus_texts_extended.db 8
# Monitor: tail -f generation.log
# Check:   ls ../../interlinear_output/*.perseus-eng99.xml | wc -l    (target ~2,048)

cd ../../..
```

Output: ~2,000 XML files in `greek/interlinear_output/` (mirroring `latin/interlinear_output/` — Greek is self-contained). These are imported by the extended database build in Step 7.

### Latin interlinear — a separate generator, in the Latin module

**The Latin module has its own interlinear generator, entirely separate from Greek's.** It is not the Greek tooling above pointed at Latin data — different directory, different code, different driver:

| | Greek | Latin |
|---|---|---|
| Generator | `greek/build_modules/generate_interlinear/generate_interlinear.py` (2,079 lines) | `latin/build_modules/interlinear/generate_latin_interlinear.py` (725 lines) |
| Driver | `run_interlinear_no_sleep.sh` | `run_latin_interlinear_no_sleep.sh` |
| Own modules | GLAUx / OGA readers | `latin_dictionary_lookup.py`, `latin_treebank_loader.py` (Perseus LDT), `latin_stanza_nlp.py` |
| Runtime | ~7 h, ~2,048 works | **~51 min**, ~230 works |
| Output | `greek/interlinear_output/` | `latin/interlinear_output/` |

> **Latin runtime — corrected 2026-08-19.** This step was documented as
> "~17 seconds". That figure was measured while
> `run_latin_interlinear_no_sleep.sh` invoked bare `python3` instead of the
> project venv, so `import stanza` failed, the POS/lemma layer silently
> contributed nothing, and the run "succeeded" in seconds. With Stanza
> actually loading the `la`/`proiel` model, the measured time is **~51 min**
> for 230 works on 8 workers. A sub-minute Latin interlinear run is a
> symptom, not a success — check that Stanza loaded.

They share no code. Latin's POS/lemma layer comes from Perseus LDT + Stanza (see `latin/LATIN_POS_PLAN.md`), not from OGA or GLAUx.

**But it is still not run automatically.** `create_latin_database.py` only **imports** pre-existing XML from `latin/interlinear_output/`, and hard-exits in full/extended if that directory exists with fewer than 50 files. Run the generator explicitly:

```bash
cd latin/build_modules/interlinear
# MUST be the ASSEMBLED DB. The script hard-exits on a raw module DB — it checks
# lemma_map for source='oga' rows, which only assemble_database.py inserts, and
# prints "Do NOT use a raw module DB" (latin_interlinear_list.py:489-503).
# Use the assembled DB matching the mode you are building (…_full.db for full).
./run_latin_interlinear_no_sleep.sh INTERLINEAR_ALL_LATIN_WITH_IDS.csv \
    ../../../data-prep/perseus_texts_extended.db 8
# Check: ls ../../interlinear_output/*.perseus-eng99.xml | wc -l   (target ~228)
cd ../../..
```

The OGA row count is used purely as a marker that the DB has been through assembly; Latin glossing does not otherwise consult OGA.

Note the path depth: this script used to live under `data-prep/build_modules/generate_interlinear/`, where the same DB was reached as `../../perseus_texts_*.db`. That older two-level form is still quoted in the script's own usage line and, from the current location, resolves to a nonexistent `latin/perseus_texts_full.db` — the generator exits with "Database not found" rather than doing anything silently wrong.

Output lives under `latin/interlinear_output/` and is imported by the Latin module build in Step 6.

⚠ **Latin has the same chicken-and-egg as Greek, but a stricter bootstrap guard.** `create_latin_database.py:273` hard-exits in `full`/`extended` whenever `latin/interlinear_output/` **exists** and holds **fewer than 50** XMLs — *including zero*. Only an **absent** directory bootstraps (it prints a warning and continues). Greek is more forgiving: `create_greek_database.py:192` accepts **0 XMLs** whether or not the directory exists, and aborts only on a partial 1–99.

So on a from-scratch extended build, leave `latin/interlinear_output/` uncreated for pass 1; after an interrupted generation, clear it rather than leaving it partial. An empty-but-existing directory aborts the Latin module build before assembly can produce the DB the generator needs.

### Rebuilding after a Perseus / First1K / PTA update or on a from-scratch clone

Run the 3-pass rhythm explicitly. (An older `rebuild_after_update.sh` wrapper has been removed; the underlying commands are simple enough to run directly.)

```bash
# Pass 1 — Greek extended bootstrap. With an empty interlinear_output/ this
# writes greek_texts_extended.db without importing any interlinear XMLs
# (allowed by the 0-XML bootstrap branch in create_greek_database.py; 1..99
# XMLs still aborts to catch interrupted generation).
cd greek && ./run_build.sh extended && cd ..

# First assembly — produces data-prep/perseus_texts_extended.db with OGA
# lemmas, which the interlinear generator requires.
cd data-prep && python3 assemble_database.py extended && cd ..

# Pass 2 — Greek interlinear XMLs (~5-7 hours, atomic writes, kill-safe).
# Reads OGA lemmas from the assembled DB, NOT from greek_texts_extended.db.
cd greek/build_modules/generate_interlinear
./run_interlinear_no_sleep.sh INTERLINEAR_ALL_GREEK_WITH_IDS.csv ../../../data-prep/perseus_texts_extended.db 8
cd ../../..

# Pass 3 — Greek extended rebuild importing the fresh XMLs.
cd greek && ./run_build.sh extended && cd ..

# Latin extended (~2 min). Imports the XMLs already in latin/interlinear_output/;
# it does not generate them — see Step 5.
cd latin && ./run_build.sh extended && cd ..

# Second assembly — full extended DB with all interlinear translations.
cd data-prep && python3 assemble_database.py extended && cd ..

# Topical packs (~12 min Greek, ~1.5 min Latin). Read the assembled extended
# DB; run after every second assembly. See Step 7, "Topical packs".
./venv/bin/python3 topical/build_topical_pack.py greek
./venv/bin/python3 topical/build_topical_pack.py latin
```

⚠ **Gloss quality depends on dictionary quality.** The interlinear generator uses the Wiktionary definitions from `wiktionary_definitions_complete.json`, which is regenerated during each database build. If you update the Wiktionary extraction code, rebuild the databases first, then regenerate interlinear to pick up the improved definitions.

## Step 6: Build Language Databases

## Release targets

There are **three distinct release builds** — each with its own assembly mode, compression output, and target deployment directory. They differ in corpus breadth and which platform receives the shipped ZIP:

| Mode | Corpus | Destination(s) | Purpose |
|---|---|---|---|
| **sample** | 12 authors (Greek + Latin curated) | `app/src/{debug,main}/assets/perseus_texts.db.zip` + `perseus_database/src/main/assets/perseus_texts.db.zip` | Small-footprint Android APK (install-time) |
| **full** | 138 authors (all Perseus Greek + Latin, plus Italian, Old English, Sumerian, Akkadian) | `full_database_pack/src/main/assets/perseus_texts_full.db.zip` + `ios/ClassicsViewer/Resources/OnDemand/perseus_texts_full.db.zip` | Android Play Asset Delivery "full" pack + iOS on-demand |
| **extended** | 791 authors (Perseus + First1K + PTA + Sanskrit + Pali + Hebrew + Arabic + ...) | `ios/ClassicsViewer/Resources/OnDemand/perseus_texts_extended.db.zip` | iOS on-demand only (too large for Android) |

An additional `ios` variant builds the curated iOS base-app DB (`ios/ClassicsViewer/Resources/perseus_texts.db.zip`) — see the iOS section below. It is a sample-size DB driven by `IOS_SAMPLE_AUTHORS.csv`, not a separate corpus scale.

### Per-module prerequisites by release target

**Latin** is required for every release. **Other language modules** (Sanskrit, Chinese, Hebrew, Persian, Pali, Norse, Coptic, Syriac, Dante/Italian, Old English, Cuneiform) are required only for `full` and `extended`. Each module produces a standalone `.db` that is merged into the Perseus database in Step 7. Module builds are independent and can run in parallel.

```bash
# Latin — MODE MUST MATCH your release target:
cd latin && ./run_build.sh sample   && cd ..   # for sample release
cd latin && ./run_build.sh extended && cd ..   # for extended AND full release (full is filtered from extended, see Step 7)
# For iOS curated, see the "iOS curated-sample build" section below — uses a custom CSV.

# Sanskrit (~3 h 45 min full mode, 272 works, uses Stanza NLP)
# ⚠ Ensure BG data exists first (see Step 2 — "Sanskrit Bhagavad Gita")
cd sanskrit && ./run_build.sh full && cd ..

# Chinese (~75 seconds, downloads from Wikisource)
cd chinese && python3 create_chinese_database.py && cd ..

# Hebrew — ⚠ TWO scripts needed:
cd hebrewOT
python3 process_hebrew_complete.py     # builds hebrew_texts.db (text + Strong's)
python3 create_hebrew_lexicon.py       # builds hebrew_lexicon.zip (Strong's + BDB)
cd ..
# ⚠ MUST run BOTH scripts. process_hebrew_complete.py alone produces a lexicon
#    with only Strong's entries (8,674). create_hebrew_lexicon.py adds Brown-Driver-
#    Briggs (11,845 entries). The extended merge imports hebrew_lexicon.zip.

# Coptic (~30 seconds, requires data-sources/corpora + Coptic lexicon XML)
# ⚠ Without the lexicon XML, build succeeds but produces 0 dictionary entries.
cd coptic && python3 create_coptic_database.py && cd ..

# Syriac (~10 seconds plus a one-time ~5 minute scan of the English Wiktionary
# dump for the Classical Syriac lexicon; requires data-sources/pta_data and
# data-sources/enwiktionary-latest-pages-articles.xml.bz2. The scan is cached in
# syriac/all_syriac_enwiktionary_pages.json; the build fails without dump or cache.
# Also imports the PTA English translations that each work's __cts__.xml relates
# to the Syriac editions: John of Ephesus and Michael the Syrian.)
cd syriac && python3 create_syriac_database.py && cd ..

# Pali (~2 minutes, auto-clones bilara-data from SuttaCentral)
cd pali && python3 create_pali_database.py && cd ..

# These are all fast (stdlib only, seconds each):
cd norse       && python3 create_norse_database.py && cd ..
cd old_english && python3 create_old_english_database.py && cd ..
cd dante       && python3 create_dante_database.py && cd ..
cd sappho      && python3 create_sappho_database.py && cd ..   # Greek text that Perseus and First1K lack
cd arabic      && python3 create_arabic_texts.py && cd ..
cd persian     && python3 create_persian_database.py && cd ..
cd cuneiform   && python3 process_sumerian_complete.py && python3 process_akkadian_complete.py && cd ..
```

Each script creates a `*_texts.db` file that is merged into the Perseus database by `assemble_database.py`. Every module listed in the mode's merge rules is **required** — assembly hard-fails if any expected module DB is missing (no silent skips, no partial ships).

### References pack (optional, all releases)

The References asset pack (`references_pack`) ships the two reference grammars
in `references/` as an on-demand Play Asset Delivery pack (~75 MB compressed).
It is iOS-mirrored as the `references` ODR tag.

The pack's `src/main/assets/` directory is **build output** — the PDFs and
generated manifest live there only after the `copyReferencesToAssets` Gradle
task runs (it fires automatically as part of `preBuild`). The same task also
copies the PDFs + manifest into `app/src/debug/assets/references/` so debug
APK builds, which cannot read asset packs, can still exercise the UI.

To regenerate the manifest manually (e.g., after adding a new PDF):

```bash
./venv/bin/python3 references_pack/build_manifest.py
```

When adding a new PDF to `references/`, also add a `REGISTRY` entry in
`references_pack/build_manifest.py` with the canonical id/title/author/language.
The build fails loudly if any PDF is missing a REGISTRY entry — no placeholder
titles can ship.

For the iOS app, the same files must be present under
`ios/ClassicsViewer/Resources/OnDemand/References/` and tagged `references` in
the Xcode project's ODR configuration (see `project_ios_odr_asset_tags` —
tags drop from `project.pbxproj` on regeneration and bloat the bundle to ~5 GB
+ trigger ITMS-90558 if missed):

```bash
mkdir -p ios/ClassicsViewer/Resources/OnDemand/References
cp references/*.pdf ios/ClassicsViewer/Resources/OnDemand/References/
cp references_pack/src/main/assets/references_manifest.json \
   ios/ClassicsViewer/Resources/OnDemand/References/
```

### Greek module (required for every release)

Greek has its own module (`greek/run_build.sh`, mirroring `latin/run_build.sh`). It produces a per-mode DB `greek/greek_texts_<mode>.db` (e.g. `greek_texts_sample.db`, `greek_texts_full.db`, `greek_texts_extended.db`, `greek_texts_ios.db`) with canonical schema. **Mode must match your release target.**

```bash
cd greek && ./run_build.sh sample   && cd ..   # for sample release (~5 min)
cd greek && ./run_build.sh extended && cd ..   # for extended AND full release (~30-40 min: Wiktionary + First1K + PTA + Greek interlinear import)
cd greek && ./run_build.sh ios      && cd ..   # for iOS curated build (uses IOS_SAMPLE_AUTHORS.csv)
```

**Extended-mode interlinear bootstrap.** `create_greek_database.py` permits `greek/interlinear_output/` to be empty for the bootstrap pass that runs *before* interlinear generation (Step 5). The 0-XML case is treated as deliberate bootstrap; 1..99 XMLs aborts (catches an interrupted interlinear run); 100+ XMLs proceeds normally. Sample and full modes still hardcode a small set of Homer interlinear XMLs and will fail if those specific files are absent — run extended pass 1 + interlinear generation first, then sample/full can build.

Greek is fully self-contained under `greek/`: processing code lives at `greek/build_modules/monolith_fn.py`, dictionary/lemma pipeline at `greek/build_modules/*.py`, Wiktionary extraction at `greek/wiktionary-processing/`, author CSVs at `greek/data/`. No dependency on `data-prep/` apart from the shared canonical schema (`shared/database_schema.py`) and the top-level `merge_database.py` tool.

## Step 7: Assemble the Perseus Database

`data-prep/assemble_database.py` is the single build entry point. For `sample`, `ios` and `extended` it merges the per-language module DBs from Step 6, runs the OGA lemma pass, lexicon imports, translation_lookup rebuild, a schema-drift check, `VACUUM` (packs the pages; the zips are about 10 percent smaller for it), quality report, compression, and deployment copy to platform-specific destinations. The mode you pass here **must** match the mode you used for each module's build.

**`full` is different since 2026-09-27: it is not assembled from module DBs at all.** `assemble_database.py full` opens the extended DB of the same release and copies the full set of works and lexicon languages into a new file with the extended DB's ids preserved, then verifies the result is exactly the extended DB restricted to that scope (all twelve tables, ids included). This is what lets the Android extended delta be merged onto the full pack without id collisions (`ANDROID_EXTENDED_LANGUAGE_PACKS_PROPOSAL.md`, sections 6 and 9; the rule for what is "full" lives in `shared/pack_layout.py`). The extended run also writes `data-prep/perseus_texts_extended.lexicon_ranges.json`, which the full run needs, and fails if any lexicon row cannot be attributed to a language or any id reaches 2^31.

**NEVER run builds in parallel** — they share intermediate files and will corrupt each other. The build lock enforces this; attempting a second build while one is running aborts immediately.

### Sample release (small APK)

```bash
cd latin && ./run_build.sh sample && cd ..
cd greek && ./run_build.sh sample && cd ..
cd data-prep && python3 assemble_database.py sample && cd ..
```
Deploys `perseus_texts_sample.db.zip` to:
- `app/src/debug/assets/perseus_texts.db.zip`
- `app/src/main/assets/perseus_texts.db.zip`
- `perseus_database/src/main/assets/perseus_texts.db.zip`

Expected: 12 authors, 265 works, 667 books, ~154 MB zip, ~8 min total (including OGA).

### Full release (Android Play Asset Delivery full pack + iOS on-demand)

**Requires the extended assembly of the same release to have completed first** (below). The full DB is filtered out of `data-prep/perseus_texts_extended.db`; no module is built in `full` mode any more, and the Greek and Latin `full` module modes are unused.

```bash
cd data-prep && python3 assemble_database.py full && cd ..   # after assemble_database.py extended
```
Deploys:
- `full_database_pack/src/main/assets/perseus_texts_full.db.zip` (Android Play Asset Delivery) plus `full.manifest.json` beside it (release identity and row counts, read by the app without extracting the zip)
- `ios/ClassicsViewer/Resources/OnDemand/perseus_texts_full.db.zip` (iOS on-demand)

Expected: 138 authors (Greek + Latin, Italian, Old English, Sumerian, Akkadian), 1,021 works, 1,010,513 text_lines, ~0.97 GB zip, ~25 min including the two Android delta parts (2026-10-10). The run aborts if the extended DB or its `lexicon_ranges.json` is missing or older than any extended module DB, and if the filtered result differs from the extended DB in any table.

### Extended release (iOS on-demand only — too large for Android)

Requires all of Step 6 — every non-Greek/Latin language module must be pre-built (Sanskrit, Chinese, Hebrew, Persian, Arabic, Pali, Norse, Coptic, Syriac, Dante/Italian, Old English, Cuneiform Sumerian+Akkadian, Sappho).

```bash
cd latin && ./run_build.sh extended && cd ..
cd greek && ./run_build.sh extended && cd ..
cd data-prep && python3 assemble_database.py extended && cd ..
```
Deploys:
- `ios/ClassicsViewer/Resources/OnDemand/perseus_texts_extended.db.zip` (iOS only)

Expected: 791 authors, 2,743 works, 3,453,964 text_lines, ~2.74 GB zip, ~35 min for the assembly alone (2026-10-10), plus the Greek extended build.

### iOS curated base app (separate from extended)

Builds the curated base-app DB (`IOS_SAMPLE_AUTHORS.csv`) that ships with the iOS App Store binary. Does NOT affect the Android APK or the iOS on-demand full/extended packs.

```bash
cd greek && ./run_build.sh ios && cd ..
cd latin && ../venv/bin/python3 create_latin_database.py sample \
    --csv ../greek/data/IOS_SAMPLE_AUTHORS.csv \
    --output latin_texts_ios.db && cd ..
cd data-prep && python3 assemble_database.py ios && cd ..
```
Deploys:
- `ios/ClassicsViewer/Resources/perseus_texts.db.zip`

Expected: 11 authors, 41 works, 358 books, ~84 MB zip, ~8 min total.

### Build all four releases (driver)

Run this when you need to produce all release artifacts at once. Assembly
exceeds the 2-minute foreground timeout many agents impose, so each stage
runs via `nohup`. The readers-writers build lock (see "Concurrent-build
mutex" below) lets independent module builds run in parallel but keeps
assembly from starting until they all finish. Within a single module,
different modes (sample/full/extended/ios) must still run sequentially
because they share intermediate state inside that module's directory.

```bash
# Assumes Step 2-6 prerequisites are met (module DBs for sample/full/extended
# already exist, OGA extracted, venv set up, Greek interlinear XMLs present).

# --- extended (~30 min) — FIRST, because full is cut from it ---
cd data-prep && nohup ../venv/bin/python3 assemble_database.py extended > /tmp/build_extended.log 2>&1 &
wait; grep -E "ASSEMBLY COMPLETE|❌|Traceback|CRITICAL" /tmp/build_extended.log; cd ..

# --- topical packs (~14 min; read the extended DB just built) — see "Topical packs" below ---
nohup ./venv/bin/python3 topical/build_topical_pack.py greek > /tmp/build_topical_greek.log 2>&1 & wait
nohup ./venv/bin/python3 topical/build_topical_pack.py latin > /tmp/build_topical_latin.log 2>&1 & wait
grep -E "DONE in|Traceback|Error" /tmp/build_topical_greek.log /tmp/build_topical_latin.log

# --- full (~5 min; filtered from the extended DB just built) ---
cd data-prep && nohup ../venv/bin/python3 assemble_database.py full > /tmp/build_full.log 2>&1 &
wait; grep -E "ASSEMBLY COMPLETE|❌|Traceback|CRITICAL" /tmp/build_full.log; cd ..

# --- sample (~5 min) ---
cd data-prep && nohup ../venv/bin/python3 assemble_database.py sample > /tmp/build_sample.log 2>&1 &
wait; grep -E "ASSEMBLY COMPLETE|❌|Traceback|CRITICAL" /tmp/build_sample.log; cd ..

# --- ios curated (~10-15 min; needs greek+latin ios module DBs first) ---
cd greek && nohup ./run_build.sh ios > /tmp/build_greek_ios.log 2>&1 & wait; cd ..
cd latin && nohup ../venv/bin/python3 create_latin_database.py sample \
    --csv ../greek/data/IOS_SAMPLE_AUTHORS.csv \
    --output latin_texts_ios.db > /tmp/build_latin_ios.log 2>&1 & wait; cd ..
cd data-prep && nohup ../venv/bin/python3 assemble_database.py ios > /tmp/build_ios.log 2>&1 &
wait; grep -E "ASSEMBLY COMPLETE|❌|Traceback|CRITICAL" /tmp/build_ios.log; cd ..
```

Each log ends with `ASSEMBLY COMPLETE (<mode> mode, X.X min)` on success
or one of the `❌` / `Traceback` / `CRITICAL` markers on failure. If a
build fails, do **not** continue to the next mode — fix the root cause
per `BUILD.md` Step 6 troubleshooting and re-run just that stage.

### Topical packs (required after every extended assembly)

The Topical Links feature ships two packs built from the **assembled extended
DB** (`data-prep/perseus_texts_extended.db`): `topical_greek.db.zip` and
`topical_latin.db.zip`. They are the `topical_pack` Play Asset Delivery pack
on Android and On-Demand Resources on iOS. Design and file formats:
`topical/TOPICAL.md`.

The build enumerates text positions and reads the interlinear
`translation_segments` rows for each book by **exact translator name**
(`LANGUAGE_REGISTRY` in `topical/build_topical_pack.py`, currently
`Interlinear (AI-generated from app dictionary and treebank)`). Any extended
rebuild that changes text positions, interlinear content, or that translator
name therefore requires rebuilding both packs. Do not defer this step: a pack
built against a previous extended DB is stale, and a translator-name mismatch
produces empty bags (`non-empty bags=0` in the log).

Run only after the second extended assembly has printed `ASSEMBLY COMPLETE`,
and never in parallel with another build. Defaults match the shipped packs
(LDA K=1000, 200 iterations, window N=10, `exclude_scope=work`).

```bash
# Greek (~12 min: 331,767 passages; measured 2026-10-17 11.5 min)
./venv/bin/python3 topical/build_topical_pack.py greek
# Latin (~1.5 min: 36,639 passages)
./venv/bin/python3 topical/build_topical_pack.py latin
```

Each run ends with `DONE in X min` and places byte-identical copies of the
zip in three destinations (the script does this itself — never copy by hand):

- `topical_pack/src/main/assets/topical_<lang>.db.zip` (release AAB)
- `app/src/debug/assets/topical/topical_<lang>.db.zip` (debug APK; rebuild
  and redeploy the debug APK afterwards so the device has the new pack)
- `ios/ClassicsViewer/Resources/OnDemand/topical_<lang>.db.zip` (iOS ODR;
  tag must survive project regeneration — see `project_ios_odr_asset_tags`)

Check: `topical/dist/<lang>/manifest.json` shows the new `topical_build_time`
and a `passage_count` close to the values above; verification item 4 below
tests the zips.

### `--skip-oga` (dev only)

Add `--skip-oga` to `assemble_database.py` to skip the 5-min OGA lemma pass (~268K Greek lemmas). **Do not ship a DB built with `--skip-oga`** — it is missing essential Greek dictionary data. The flag exists only so devs without the 8.6 GB OGA corpus can still get a usable test DB.

### Schema drift check

The assembly script refuses to compress a DB that drifts from `shared/database_schema.py` (canonical DDL extracted from the shipped `perseus_texts-2.db`). Any drift = immediate abort before deployment copies are touched.

### Concurrent-build mutex

The build mutex is a readers-writers scheme implemented in `shared/build_lock.py` (owned by neither the Greek nor the Latin module, so both stay self-contained). The lock files themselves are runtime state and live in the system temp directory, keyed on the absolute repo root so different clones on the same machine have independent locks.

- **Per-module exclusive lock** (`classicsviewer_<repo>_module_<name>.lock`). Each module build (Greek, Latin, and any other language module) takes an exclusive lock on its own file. A second build of the same module in a different mode aborts with the holding PID printed — sample, full, extended, and ios Greek builds all contend on the same `module_greek.lock` file because they share intermediate state inside `greek/`.
- **Assembly readers-writers lock** (`classicsviewer_<repo>_assembly.lock`). Module builds take a shared reader lock on this file (any number of modules can hold it in parallel — Greek + Latin + Sanskrit can all run simultaneously). `data-prep/assemble_database.py` takes an exclusive writer lock on the same file, which blocks until every module releases its reader lock, and blocks any new module from starting while assembly runs.

Call sites: `greek/create_greek_database.py` and `latin/create_latin_database.py` call `acquire_module_lock("<name>")`; `data-prep/assemble_database.py` calls `acquire_assembly_lock()`. All three release via `release_locks()` which is also wired to `atexit`, so the lock is freed even on uncaught exceptions.

### Legacy: `create_perseus_database.py` is retired

The monolithic `create_perseus_database.py` has been fully retired. Its code now lives at `greek/build_modules/monolith_fn.py` — it is the Greek module's build engine, imported by both `greek/create_greek_database.py` and `data-prep/assemble_database.py` (for the post-merge helpers: OGA lemma insertion, lexicon imports, translation_lookup rebuild, quality report, compression, APK copy).

Other Greek-owned state moved alongside:
- `data-prep/build_modules/` → `greek/build_modules/`
- `data-prep/wiktionary-processing/` → `greek/wiktionary-processing/`
- `data-prep/SAMPLE_AUTHORS.csv`, `EXTENDED_AUTHORS.csv`, `IOS_SAMPLE_AUTHORS.csv` → `greek/data/`

`data-prep/` now holds only cross-language assets: `assemble_database.py`, `verify_module_output.py`, and per-mode quality reports.

### Verification (all modes)

Run after each assembly (or after the "Build all four releases" driver).
Mismatches mean the build is bad — do not ship.

```bash
# 1. ZIP integrity — must print "No errors detected"
for m in sample full extended ios; do
  echo "=== $m ==="
  unzip -t "data-prep/perseus_texts_${m}.db.zip" | tail -1
done

# 2. Row counts
for m in sample full extended ios; do
  db="data-prep/perseus_texts_${m}.db"
  [ -f "$db" ] || { echo "SKIP $m (no db)"; continue; }
  echo "=== $m ==="
  sqlite3 "$db" "
    SELECT 'authors',              COUNT(*) FROM authors
    UNION ALL SELECT 'works',              COUNT(*) FROM works
    UNION ALL SELECT 'books',              COUNT(*) FROM books
    UNION ALL SELECT 'text_lines',         COUNT(*) FROM text_lines
    UNION ALL SELECT 'translation_segments', COUNT(*) FROM translation_segments
    UNION ALL SELECT 'dictionary_entries', COUNT(*) FROM dictionary_entries
    UNION ALL SELECT 'lemma_map',          COUNT(*) FROM lemma_map;"
done

# 3. Deployment destinations — sizes must match the source zip
ls -la app/src/debug/assets/perseus_texts.db.zip \
       app/src/main/assets/perseus_texts.db.zip \
       perseus_database/src/main/assets/perseus_texts.db.zip \
       full_database_pack/src/main/assets/perseus_texts_full.db.zip \
       ios/ClassicsViewer/Resources/OnDemand/perseus_texts_full.db.zip \
       ios/ClassicsViewer/Resources/OnDemand/perseus_texts_extended.db.zip \
       ios/ClassicsViewer/Resources/perseus_texts.db.zip

# 4. Topical packs (after an extended assembly) — must print "No errors
#    detected", and all three copies must match topical/dist/ byte for byte
for l in greek latin; do
  unzip -t "topical/dist/topical_${l}.db.zip" | tail -1
  shasum -a 256 topical/dist/topical_${l}.db.zip \
         topical_pack/src/main/assets/topical_${l}.db.zip \
         app/src/debug/assets/topical/topical_${l}.db.zip \
         ios/ClassicsViewer/Resources/OnDemand/topical_${l}.db.zip
done
```

Expected values (measured Apr 2026). If a row is off by more than ~5%,
something is wrong — most often an unbuilt module, missing interlinear
XMLs, or a stale module DB from a different mode. Note that
`dictionary_entries` and `lemma_map` are driven by the merged dictionary
corpora (not filtered by author CSV), so `sample` and `ios` land on the
same base Greek+Latin totals; `full` adds Latin-full + a few other
modules; `extended` adds all language lexicons.

| Mode     | authors | works | books  | text_lines | translation_segments | translation_lookup | dict_entries | lemma_map | DB size  | ZIP size |
|----------|---------|-------|--------|------------|----------------------|--------------------|--------------|-----------|----------|----------|
| sample   | 12      | 265   | 667    | ~223K      | ~126K                | ~377K              | ~96K         | ~853K     | ~641 MB  | ~158 MB  |
| full     | 138     | 1,021 | 3,407  | ~1.01M     | ~1.25M               | ~1.73M             | ~342K        | ~5.52M    | ~4.81 GB | ~968 MB  |
| extended | 791     | 2,743 | 178,361| ~3.45M     | ~3.61M               | ~4.31M             | ~769K        | ~15.19M   | ~14.4 GB | ~2.74 GB |
| ios      | 11      | 41    | 358    | ~60K       | ~89K                 | ~113K              | ~96K         | ~853K     | ~371 MB  | ~87 MB   |

Red flags:
- `translation_segments < 500K` on extended — Greek interlinear XMLs missing (see Step 5)
- `dictionary_entries < 500K` on extended — Coptic lexicon or Hebrew BDB missing (Step 2 + Step 6)
- `lemma_map < 10M` on extended — OGA lemma pass skipped or OGA corpus missing (do NOT ship)
- `dictionary_entries` differs between sample and ios — one used a stale Greek/Latin module DB from a different mode
- Deployed ZIP size/mtime doesn't match `data-prep/perseus_texts_*.db.zip` — the copy step was skipped or the destination is stale

## Step 8: Build the APK

### Option A: Command Line

```bash
# Make gradlew executable (first time only)
chmod +x gradlew

# Build debug APK (~2-3 minutes)
./gradlew clean assembleDebug

# Verify APK was created
ls -lh app/build/outputs/apk/debug/app-debug.apk
# Should show ~155MB (with --skip-oga) or ~165MB (with OGA)
```

### Option B: Android Studio

1. Open the project in Android Studio
2. Wait for Gradle sync to complete
3. Select **Build > Build Bundle(s) / APK(s) > Build APK(s)**
4. APK will be at `app/build/outputs/apk/debug/app-debug.apk`

### Audio packaging (APK vs AAB)

Two Chamberlain-Iliad audio zips live in `audio/` and are delivered through two different channels. **They are not interchangeable — shipping the wrong one in the wrong slot breaks the build or bloats the base APK.**

| File | Size | Channel | When it ships | Contents |
|---|---|---|---|---|
| `audio/homer_iliad_chamberlain_audio_7.zip` | ~497 KB | Bundled in the base module (debug APK + release AAB `base/`) | Install-time, with the sample DB | Book 7 only — enough to demo the audio feature without bloating the install |
| `audio/homer_iliad_chamberlain_audio.zip` | ~1 GB | `audio_pack/` asset pack (Play Asset Delivery, on-demand) | Only downloaded when the user opts in via in-app Audio Download | Full Iliad recitation |

**Base-app audio (`_7`) — automatic.** The `copyAudioToAssets` Gradle task in `app/build.gradle` copies `audio/homer_iliad_chamberlain_audio_7.zip` into both `app/src/debug/assets/` and `app/src/main/assets/` on every build. No manual step is required; `assembleDebug` and `bundleRelease` both pick it up.

**Asset-pack audio (full) — manual before `bundleRelease`.** The `audio_pack` module (on-demand delivery) expects `audio_pack/src/main/assets/homer_iliad_chamberlain_audio.zip` to exist *before* you invoke `./gradlew bundleRelease`. Copy it once per release:

```bash
cp audio/homer_iliad_chamberlain_audio.zip audio_pack/src/main/assets/
```

`bundleRelease` fails with `':app:assetPackReleasePreBundleTask'` if the pack's `src/main/assets/` is empty, and fails with `Both modules 'base' and 'audio_pack' contain asset entry ...` if the `_7` file is (wrongly) copied into the pack. Keep the two files in their own lanes: `_7` is strictly a base-module asset, the non-`_7` file is strictly an asset-pack asset.

**Debug APK builds do not use asset packs** (Android asset packs are an AAB-only feature). That's why debug builds only need `_7` and never read from `audio_pack/`.

### References packaging (APK vs AAB)

The References pack follows the same install-time-vs-on-demand split:

| File / path | Channel | When it ships |
|---|---|---|
| `app/src/debug/assets/references/*.pdf` + manifest | Bundled in debug APK | `assembleDebug` only (~75 MB) |
| `references_pack/src/main/assets/*.pdf` + manifest | `references_pack` asset pack (Play on-demand) | `bundleRelease`, downloaded when the user opts in |

Both directories are populated by the `copyReferencesToAssets` Gradle task that
runs automatically as part of `preBuild`. The task fails if `references/` is
empty or `build_manifest.py` errors out. On-demand asset packs do not count
against the 200 MB base-AAB size limit, so adding the References pack does not
push the base size over.

### Build the release AAB

```bash
# Ensure the full audio is in the asset pack first (see above)
cp audio/homer_iliad_chamberlain_audio.zip audio_pack/src/main/assets/

# Build (~1 minute on warm daemon, ~3-4 min cold)
./gradlew clean bundleRelease

# AAB lands here:
ls -lh app/build/outputs/bundle/release/app-release.aab
# Expected: ~4.41 GB with all six packs (2026-10-11: base module + 968 MB full_database_pack + 1.02 GB audio_pack
#           + 102 MB references_pack + 523 MB topical_pack + 1.14 GB db_extended_part1_pack + 634 MB db_extended_part2_pack)
```

Verify the version bundled into the AAB matches what you expect before uploading to Play Console:

```bash
unzip -p app/build/outputs/bundle/release/app-release.aab base/manifest/AndroidManifest.xml | strings | grep -E '^[0-9]+\.[0-9]+\.[0-9]+'
# Should echo the versionName from app/build.gradle
```

## Step 9: Deploy to Device

Connect your Android device via USB with USB debugging enabled.

```bash
# Uninstall any existing version (important for clean install)
adb uninstall com.classicsviewer.app.debug

# Install the new APK
adb install app/build/outputs/apk/debug/app-debug.apk
```

Or use the convenience script:
```bash
./deploy_simple.sh
```

## Step 10: Verify Installation

1. Launch the app on your device
2. Wait for database extraction (~6-7 seconds on first launch)
3. Select Greek or Latin
4. You should see a list of authors (10 Greek + 2 Latin for sample database)
5. Tap an author and work to view text

## Build Modes Reference

| Mode | Release? | Corpus scale | DB Size | ZIP Size | Build Time (incl. OGA) | Deploys to |
|------|----------|--------------|---------|----------|------------------------|------------|
| **sample** | ✅ | 12 authors | ~630 MB | ~143 MB | ~5 min | `app/src/{debug,main}/assets/`, `perseus_database/src/main/assets/` |
| **full** | ✅ | 138 authors (Greek+Latin, plus Italian, Old English, Sumerian, Akkadian); filtered from extended | ~4.8 GB | ~0.97 GB | ~25 min after extended (cuts the two Android delta parts) | `full_database_pack/src/main/assets/` (+ `full.manifest.json`), `ios/ClassicsViewer/Resources/OnDemand/` |
| **extended** | ✅ | 791 authors (all langs) | ~14.4 GB | ~2.74 GB | ~35 min | `ios/ClassicsViewer/Resources/OnDemand/`, the external download; on Android as the two delta parts `db_extended_part1_pack` + `db_extended_part2_pack` cut by the full assembly (`ANDROID_EXTENDED_LANGUAGE_PACKS_PROPOSAL.md`) |
| ios (curated) | ✅ | 11 authors (IOS_SAMPLE_AUTHORS.csv) | ~360 MB | ~79 MB | ~3 min | `ios/ClassicsViewer/Resources/` (iOS base app) |

All four are real release builds with distinct deployment destinations. `full` ships as Android's Play Asset Delivery "full pack" + iOS on-demand pack; `extended` ships to iOS on-demand and the external download, and its difference from full is planned to ship to Android as on-demand delta parts.

**`--skip-oga` is dev-only.** All release builds MUST include OGA (268,065 Greek lemma mappings). The flag exists so developers without the 8.6 GB OGA corpus can still get a usable test DB; it must not be passed for release builds.

**Build prerequisites by release target**:
- **sample**: OGA corpus (Step 2) + `latin/run_build.sh sample` + `greek/run_build.sh sample`
- **full**: a completed `assemble_database.py extended` of the same release (everything the extended target needs); no module builds of its own
- **extended**: OGA corpus (Step 2) + every Step 6 language module built in its extended/full mode, plus `latin/run_build.sh extended` + `greek/run_build.sh extended`, plus Greek interlinear XMLs from Step 5
- **ios (curated)**: OGA corpus (Step 2) + `greek/run_build.sh ios` + latin with iOS CSV (see Step 7 iOS section)

## Troubleshooting

### "Database not found" error on app launch
- Verify ZIP exists: `ls -la app/src/debug/assets/perseus_texts.db.zip`
- Verify ZIP integrity: `unzip -t app/src/debug/assets/perseus_texts.db.zip`
- If corrupted, rebuild the database

### App crashes on startup
```bash
# Clear app data and reinstall
adb shell pm clear com.classicsviewer.app.debug
adb uninstall com.classicsviewer.app.debug
adb install app/build/outputs/apk/debug/app-debug.apk
```

### Build fails with "./gradlew: Permission denied"
```bash
chmod +x gradlew
```

### Build fails with "SDK location not found"
Create `local.properties` in project root:
```bash
echo "sdk.dir=$HOME/Library/Android/sdk" > local.properties  # macOS
# Or on Linux: echo "sdk.dir=$HOME/Android/Sdk" > local.properties
```
Or set the `ANDROID_HOME` environment variable.

### Python errors during database build
- Ensure virtual environment is activated: `source venv/bin/activate`
- Ensure all data sources are cloned (Step 2)
- Ensure Wiktionary dumps are downloaded (Step 3)

### "Pre-packaged database has an invalid schema"
This means the database schema doesn't match the app's expectations.
```bash
# Always uninstall before reinstalling after database changes
adb uninstall com.classicsviewer.app.debug
adb install app/build/outputs/apk/debug/app-debug.apk
```

## Quick Reference Commands

```bash
# Activate Python environment
source venv/bin/activate

# Build sample database (module builds, then assembly — see Step 7)
cd latin && ./run_build.sh sample && cd ..
cd greek && ./run_build.sh sample && cd ..
cd data-prep && python3 assemble_database.py sample && cd ..

# Build APK
./gradlew clean assembleDebug

# Deploy to device
adb uninstall com.classicsviewer.app.debug && adb install app/build/outputs/apk/debug/app-debug.apk

# View app logs
adb logcat | grep -E "classicsviewer|Perseus"
```

## Build Times (Apple Silicon, Apr 2026)

| Step | Time |
|------|------|
| Wiktionary cache (download + extract) | ~12 min |
| Greek interlinear (2,049 works, 8 workers) | ~7 hours |
| Latin module full (`latin/run_build.sh full`, 230 works, includes interlinear) | ~2 min |
| Sanskrit full (272 works, 8 workers) | ~3 h 45 min |
| Chinese (downloads from Wikisource) | ~75 seconds |
| All other language modules combined | ~2 minutes |
| Sample DB | ~8 min |
| Full DB | ~12 min |
| Extended DB | ~70 min |
| Topical pack Greek (331,767 passages, LDA K=1000) | ~12 min |
| Topical pack Latin (36,639 passages) | ~1.5 min |
| **Total (worst case, sequential)** | **~19 hours** |

Greek interlinear and Sanskrit can run in parallel if you have CPU/RAM headroom (each uses 8 workers). All other language modules can run in parallel with everything.

## Common Pitfalls

| Symptom | Cause | Fix |
|---------|-------|-----|
| `assemble_database.py` fails with `CRITICAL: required module database missing: <name>_texts.db` | The listed module wasn't built (Step 6) for the mode you're assembling | Build the named module in the matching mode, then re-run assembly |
| `import_interlinear_translations` aborts with `CRITICAL: interlinear XML import failed` | One or more XMLs in `greek/interlinear_output/` are truncated/corrupt (usually from an interrupted generation) | Re-run the **full** Greek interlinear generation (Step 5); no targeted fixes allowed |
| Coptic has 0 dictionary_entries | `Comprehensive_Coptic_Lexicon-v1.2-2020.xml` missing | Download from KELLIA repo (see Step 2) |
| Hebrew lexicon missing BDB entries (only ~8,674 instead of ~20,500) | Only ran `process_hebrew_complete.py` | Also run `create_hebrew_lexicon.py` (see Step 6) |
| Sanskrit missing Bhagavad Gita (700 verses) | `bhagavad_gita_sanskrit.json` not generated | Run download + parse scripts (see Step 2) |
| OGA extraction fails with "End-of-central-directory signature not found" | ZIP64 file, standard `unzip` can't handle it | Use `ditto -x -k` (macOS) or `7z x` (Linux) |
| Syriac Philippians has 10 chapters of 1 line each | PTA work code collision (pta0001/pta073 vs pta9999/pta073) | Verify syriac build checks author-level code is pta9999 for NT books |
| Interlinear glosses show "epi ...", leading commas, or "adjective" | Stale `wiktionary_definitions_complete.json` | Rebuild databases (Step 7) to regenerate the definitions file, then regenerate interlinear (Step 5) |
| Topical build logs `non-empty bags=0`, or Topical Links return nothing / point at wrong passages | Pack built against a different extended DB, or the translator name in `LANGUAGE_REGISTRY` does not match `translation_segments.translator` in the extended DB | Rebuild both topical packs from the current extended DB (Step 7, "Topical packs"); fix the registry name if the generators changed it |

## Next Steps

- See `CLAUDE.md` for detailed development guidelines
- See `data-prep/README.md` for database creation details
- See `greek/wiktionary-processing/WIKTIONARY_EXTRACTION_GUIDE.md` for morphology pipeline details
- See `BUILD_ISSUES.md` for historical build issue log from Apr 2026
