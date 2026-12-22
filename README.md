# Psyverse Continuity

**Psyverse Continuity is an offline toolkit for preserving creative workflows when you change AI tools, accounts or devices.** Its 30 English and Chinese task cards describe what to do, which inputs to gather and how to check the result. A filmmaker, librarian or small team can hand off the instructions on a USB drive.

[中文指南](README.zh-CN.md) · [Architecture and roadmap](ARCHITECTURE.md) · [Community governance](GOVERNANCE.md) · [MIT](LICENSE)

[Download the v0.2.1 offline ZIP](https://github.com/gewenbo888/psyverse-continuity/releases/download/v0.2.1/psyverse-continuity-v0.2.1-offline.zip) · [SHA-256 checksum](https://github.com/gewenbo888/psyverse-continuity/releases/download/v0.2.1/SHA256SUMS.txt) · [Latest release](https://github.com/gewenbo888/psyverse-continuity/releases/latest)

## What can I recover?

The kit restores the public task instructions and a paused plan. Keep separate backups of your drafts, chat history and media. All tasks stay paused and nothing is published.

**Try one card in a browser.** Unpack the release, open `index.html` locally and search for “continuity review”. [Card 23](https://github.com/gewenbo888/psyverse-continuity/blob/04b2787efde8e696d8f62c21908bf12f062a234d/tasks.json#L275-L290) asks an editor to check shot timing, captions and audio cues. Switch languages and save a Markdown brief. The page runs offline without a server, account or AI model.

## Try the recovery drill

Python 3.10+ with its standard library is enough. Run from a clean, trusted copy.

```sh
python3 -B studio.py check
python3 -B studio.py card 23
python3 -B studio.py due 2030-01-01T09:20
python3 -B studio.py demo
python3 -B studio.py export ../studio-drill
python3 -B studio.py verify ../studio-drill
python3 -B -m unittest -v
```

The v0.2.1 drill produces 35 files. A successful verification prints `OK | verify | 30 paused cards and supporting files`.

- **check** validates IDs, references, isolation boundaries, language fields, schedule syntax and the generated page. **due** only previews matching IDs at UTC+08:00. No timers are installed.
- **demo** groups a renamed copy with its original and keeps an edited version separate. Missing evidence yields JSON `null`, a measured zero stays zero. Everything is fictional.
- **export** requires a new directory. It writes 30 Markdown briefs, an inactive JSON plan, an offline page, sample results, a license and a file manifest. **verify** compares every file to a trusted reference, rejecting missing, extra, changed or linked entries. Keep personal work outside this exact-match directory.
- **Tests** simulate mistakes such as a reference cycle, an out-of-range time and a changed card. They do not test any real account, rights or distribution service.

**Saving several cards offline** — Use **Save shown** to download all matching cards in the current language as one ZIP. Each Markdown file keeps its number and language. For rapid individual saves, the first four requests in a second start normally. Further requests enter a visible queue. Choose **Save queued ZIP** before closing or reloading. The queue keeps different languages and merges repeated filenames. A ZIP of briefs is a reading aid. Use the Python export for a complete recovery kit.

## Changing devices, accounts or models

The v0.2.1 verifier accepts complete v0.1.0 and v0.2.0 exports as well as current kits. Use the matching or newer verifier. The v0.2.0 verifier will reject a new kit because the offline page has changed. Keep the old folder and export to a new directory for 30 cards. Importers should check the schema version and keep tasks with a null `cron` manual.

1. Keep trusted source separate from the exported folder. On the new machine run the above `check` and `verify` from that source before opening the exported page. Expect 30 cards or 26 for an original v0.1.0 kit, checked against the bundled `legacy-26.json`. Export to a new folder for the extra cards.
2. Use 27 System audit to identify gaps and 28 Authorized feedback to exclude unapproved notes. In 29 Recovery drill, ask the recipient to restate inputs, checks and next step. Try 30 Customer acquisition review with mock data. Expect 5% for A and unknown for B.
3. Plan format `psyverse-continuity/2` uses `cron: null` for manual cards 27–30. They never appear in time previews. Save notes separately. On failure stop and copy again from a trusted source. Leave the manifest intact.

## A first project in one afternoon

| Stage | Cards | What you can hand to someone else |
|---|---|---|
| Pick one problem | 02, 20, 22 | One claim, its source and a reason it could be wrong |
| Make something useful | 01, 03, 08, 19 | A small working sample and a failed case |
| Tell a story | 05, 06, 09, 16, 18, 23 | A timed storyboard with sound cues and rights questions |
| Check the work | 21, 24 | A versioned inventory and draft channel choices |
| Learn from evidence | 25, 26 | A review separating test results from observed outcomes |

Start with one card. Give a person or a local model only that brief and the approved inputs. Keep outputs in a separate private directory. Record the version, evidence and unresolved questions. Review before reuse. A card is a specification. It does not generate the work, restore a proprietary conversation or grant permission to post.

## If the host disappears

From an inspected **public-only** clone with a local main branch, create a portable Git bundle. Keep it on an independent offline medium. Keep the trusted commit identifier separately.

```sh
git rev-parse HEAD
git bundle create ../continuity.bundle main
git bundle verify ../continuity.bundle
git clone -b main ../continuity.bundle ../restored-kit
cd ../restored-kit
git rev-parse HEAD
```

Compare the two commit IDs **before** executing code, then repeat the drill in a fresh directory. Bundles preserve reachable committed objects for the selected branch. Uncommitted work, separate media, hosted issues, private history and account access need their own recovery plans. A digest checks for change against a trusted reference. A digest from the same untrusted source does not establish authorship.

## How to cite version 0.2.1

Psyverse Continuity contributors. (2026, December 19). *Psyverse Continuity* ([v0.2.1](https://github.com/gewenbo888/psyverse-continuity/releases/tag/v0.2.1)). MIT. See [CITATION.cff](CITATION.cff) for the release commit and machine-readable metadata.

## Adapt and contribute

Compatibility checks pin the text and schedules of cards 01–26. Customize a separate working copy and keep the trusted `legacy-26.json` reference intact.

The source of the cards is [tasks.json](tasks.json). References point to earlier examples and describe useful inputs. The five fields of the optional schedule cover minutes, hours, day, month and weekday. Use numeric lists or a wildcard for minutes, hours and weekdays, with Sunday 0. Minutes also accept `*/30`. Day and month must be wildcards. IDs 04 and 14 use synthetic inputs only and stay outside every other task. Treat all schedules as examples and leave all output channels off.

After editing the public task list or renderer, rebuild the page, run the tests and review the public diff.

```sh
python3 -B -c 'import catalog, studio; studio.ROOT.joinpath("index.html").write_bytes(catalog.render(studio.validate(studio.read_json("tasks.json"))).encode())'
python3 -B -m unittest -v
```

Contribute one reproducible improvement at a time, using fictional test cases. Never include private drafts, customer records, login data or production logs. The MIT grant covers this repository's original kit. Third-party content and your own studio's works retain their respective rights. See [governance](GOVERNANCE.md) for proposals and independent forks.
