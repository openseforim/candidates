# Open Seforim: candidate works

Works that could become new [Open Seforim](https://openseforim.org/) readers: source text from page scans,
checked against the scans, with an English translation.

The list is shown on the site at **[openseforim.org/next/](https://openseforim.org/next/)**, which is built
from the files in [`candidates/`](candidates/).

**Suggest a work:** [open a suggestion](https://github.com/openseforim/candidates/issues/new?template=suggest-a-work.yml).
Corrections and information about a listed work (a better scan, an existing translation, a copyright question)
are welcome as an issue too.

## One file per work

Each file in `candidates/` starts with a header of `key: value` lines between `---` marks, then free notes.

| Key | Meaning |
|---|---|
| `title` | Author, *Title* (book titles between asterisks, shown in italics) |
| `title_he` | Hebrew title, if any |
| `author`, `published`, `language` | Author with dates; editions and places; languages and scripts in the text |
| `status` | `proposed` (not checked yet), `researched` (scans and existing work checked), `started` (now a reader, in progress), `done` (a reader, complete in its planned extent; the status line of the reader gives the extent), `set-aside` (with a `reason`) |
| `queue` | A number: the place of the work in the queue of what comes next (1 = first, no gap). The page shows these works in their own section, in this order. Delete the line when the work is `started` |
| `stage` | One short line on where the work stands (scan on disk, OCR done, paused). For a reader, leave it out: the page then shows the extent from the reader's own status line, which cannot go out of date. Give a reader a `stage` only to say something that the status line does not (paused; a part of the work that is not started) |
| `reader` | The reader's URL, when `status: started` or `done` |
| `added`, `checked` | Dates as DD-Mon-YYYY; `checked` says what was checked |
| `why` | Why the work is useful, in one or two sentences |
| `scans` | Where the page scans are (links) |
| `existing` | Existing transcriptions and translations (links) |
| `reason` | Why a work is set aside |

Text in the header and notes can use `*italics*`, `**bold**` and `[links](https://...)`. Each header value is one
line. In the notes, a block of lines that each start with `|` is shown as a table (the first line has the heads).

## Check and publish

- **Check:** `py -3.13 tools/check.py` (add `--roadmap` to compare with the roadmap, issue 1). It reports a file that
  the page cannot show correctly (a missing key, an unknown status, a date not as DD-Mon-YYYY, a queue number used
  twice) as an error, and a status that differs from the reader's status line on the site (`works.json`) or from the
  roadmap as a warning. GitHub runs the same check on each push and pull request (workflow `check`).
- **Publish:** the page is rebuilt from these files each day by the workflow
  [`next`](https://github.com/openseforim/openseforim.github.io/actions/workflows/next.yml) of the site repository;
  start that workflow by hand to publish at once. A local build of the site (`py -3.13 build.py --next` in the site
  clone) does the same.
- **The list as data:** [openseforim.org/next/candidates.json](https://openseforim.org/next/candidates.json) has the
  header keys and notes of every file.
- **When a reader changes state** (started, a new part, complete): change `status` here, and the row of the
  [roadmap](https://github.com/openseforim/candidates/issues/1). The extent comes from the reader's `work.json`.

## Before work starts on any of these

The full checklist from a candidate to a live reader is in
[NEW_READER.md](https://github.com/openseforim/openseforim.github.io/blob/main/NEW_READER.md).

- **Public domain (rough rule):** EU = the author died 70 or more years ago; US = published before 1931.
  A modern edition of an old text can still be in copyright.
- **Check existing projects first:** Sefaria (texts and dictionaries), Ben-Yehuda, Wikisource (he, de), the
  Frankfurt and Halle digital collections (scans only, no usable OCR so far), HathiTrust full text, and the
  Dicta and Bar-Ilan corpora.
- Frankfurt's scans of Löw's Flora have no OCR text layer (checked 31-Oct-2026). Check other scans the same way.
  Igor Mendel Itkin has since transcribed all four volumes of the Flora from those scans:
  [mitkin89/loew-flora-der-juden](https://github.com/mitkin89/loew-flora-der-juden) (CC BY 4.0, 1-Dec-2026),
  27,179 paragraphs with the printed page numbers, plus the plant-name index and 399 plant profiles. It is a working
  transcription made with Claude, not proofread against the print (7,013 readings marked `[?]`, the Syriac unchecked),
  so check pages against the scans before using it in the Flora reader.
- **Cost of one full work** (Nov-2026 prices): about 500 pages per volume × about $0.10 per page for OCR and
  about $0.08 per page for translation with Claude Opus 5.5 through OpenRouter.
- **OCR at no cost per page:** for works mostly in one script (Hebrew, Syriac, Latin and the like), the
  open-source [Kraken](https://kraken.re/) OCR engine with a ready model can do the OCR locally, at no cost per page.
  On a rented GPU it is much faster (best for a long work or for fine-tuning a model). It worked on the Emden
  (Hebrew) and Barhebraeus (Syriac, about 95% of words matched) readers. Works that mix scripts on one line
  (German or Latin with Hebrew, Greek and Arabic, as in Löw or Bochart) still need a vision model, or Kraken
  with a second pass. Check a few pages by hand either way.

The list started in the Löw reader's repository (`TARGETS.md`, 31-Oct-2026) and moved here on 23-Nov-2026.

## Licence

The text of this repository: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
