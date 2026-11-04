# Local git HEAD commits in data-sources

Recorded 2026-11-04 from the local clones, using read-only git commands. Nothing was fetched, so these are the local commits, not the latest upstream commits.

| Repo | HEAD commit | Branch | Commit date | Origin |
|------|-------------|--------|-------------|--------|
| canonical-farsiLit | `1ce632ece8a2af0646195a0531f5e8f39b161f72` | master | 2017-10-20T12:45:59+02:00 | https://github.com/PerseusDL/canonical-farsiLit.git |
| canonical-greekLit | `c40e7a033ff419f84f48717ee71391dda734dbff` | master | 2026-04-14T14:58:01-04:00 | https://github.com/PerseusDL/canonical-greekLit.git |
| canonical-latinLit | `81cbbe22b100a58efdefffee787265075876fc3c` | master | 2026-03-25T14:06:23-04:00 | https://github.com/PerseusDL/canonical-latinLit.git |
| canonical-pdlrefwk | `02768b0c37d6102be4899fc0eb57f9d348195243` | master | 2025-01-22T13:14:36-05:00 | https://github.com/PerseusDL/canonical-pdlrefwk.git |
| corpora | `6c2acf0ebebf62f40c3834259cf6fd734238e371` | master | 2025-12-05T10:09:35-05:00 | https://github.com/CopticScriptorium/corpora.git |
| First1KGreek | `20aa7c8df3b6dc94607864a631e4aa2b8240323c` | master | 2026-03-25T15:30:37-04:00 | https://github.com/OpenGreekAndLatin/First1KGreek.git |
| glaux | `b077d8f6ff429a5c7245954bc16bb7d1d7948823` | main | 2026-02-19T17:15:08+01:00 | https://github.com/alekkeersmaekers/glaux |
| HebrewLexicon | `21c9add13bc727d3a951361778e97e3ff7afd1ce` | master | 2019-09-02T18:24:11-04:00 | https://github.com/openscriptures/HebrewLexicon.git |
| morphhb | `3d15126fb1ef74867fc1434be1942e837932691f` | master | 2024-08-27T15:19:54+02:00 | https://github.com/openscriptures/morphhb.git |
| perseus_catalog | `e15bfb428e8da5b25f6aaaa11c755dbaba569d42` | master | 2016-08-04T19:58:28-04:00 | https://github.com/PerseusDL/perseus_catalog.git |
| pta_data | `fc6cee8ad9839e3073df88b1abe57ee2bd59c039` | public | 2026-01-04T23:09:27+01:00 | https://github.com/PatristicTextArchive/pta_data.git |
| sanskrit | `04e0778d3dc971030229179e25eea043d06ff397` | master | 2026-03-05T19:20:09+01:00 | https://github.com/OliverHellwig/sanskrit.git |
| treebank_data | `bf4334f0af5e13d16b04c1cccd6237e683ac6f5f` | master | 2024-06-20T01:01:47+02:00 | https://github.com/PerseusDL/treebank_data.git |
| whitakers-words | `9b11477e53f4adfb17d6f6aa563669dc71e0a680` | master | 2023-02-23T16:43:15Z | https://github.com/mk270/whitakers-words.git |

## Repo with no HEAD commit

`1/` has a `.git` directory but no commit. Its HEAD is `ref: refs/heads/.invalid`, it has no refs, its only object file is an empty `tmp_pack`, and it has no working files. Its origin is https://github.com/alekkeersmaekers/glaux.git. These files are dated May 16, and `glaux/` was created minutes later.

## Directories that are not git repos

- `opera_graeca_adnotata_v0.2.0/`
- `sefaria/`
