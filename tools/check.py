"""Check the candidate files, and compare their status with the readers' status lines and the roadmap.

py -3.13 tools/check.py                      (the files only, and works.json when the site clone is beside this one)
py -3.13 tools/check.py --works <file|URL>   (works.json of the site: a path, or https://openseforim.org/works.json)
py -3.13 tools/check.py --roadmap            (also the roadmap, issue 1 of this repository; needs the gh CLI)
py -3.13 tools/check.py --summary <file>     (also write the result as Markdown, for a GitHub job summary)

ERROR: a file that the page builder (build.py of the site, next_page) cannot show correctly. Exit code 1.
WARN:  a status that differs between the three places that are updated by hand: the candidate file (it makes
       openseforim.org/next/), the reader's status line (works.json), and the roadmap. Exit code 0; --strict makes it 1.
Only the standard library, so it runs in GitHub Actions with no install.
"""
import json, re, subprocess, sys, urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent.parent
REQUIRED = ("title", "author", "published", "language", "status", "added", "checked", "why")
OPTIONAL = ("title_he", "queue", "stage", "reader", "scans", "existing", "reason")
STATUSES = ("proposed", "researched", "started", "done", "set-aside")
DATE = r"\d{2}-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)-\d{4}"
READER = r"https://openseforim\.org/[a-z0-9-]+/"


def load(folder):
    """[(slug, header dict or None, notes)] with the same reading rules as the site's build.py."""
    out = []
    for p in sorted(folder.glob("*.md")):
        m = re.match(r"---\n(.*?)\n---\n?(.*)", p.read_text(encoding="utf-8"), re.S)
        if not m:
            out.append((p.stem, None, ""))
            continue
        lines = m.group(1).splitlines()
        head = dict(line.split(": ", 1) for line in lines if ": " in line)
        head["_bad"] = [line for line in lines if line.strip() and ": " not in line]
        head["_dup"] = sorted({k for k in head if sum(1 for line in lines if line.startswith(k + ": ")) > 1})
        out.append((p.stem, head, m.group(2).strip()))
    return out


def check_files(cands):
    err, warn = [], []
    queue = {}
    for slug, c, _ in cands:
        if c is None:
            err.append(f"{slug}: no header between two --- lines (the page leaves the file out)")
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            err.append(f"{slug}: the file name must be lower-case words with hyphens (it is the address /next/#{slug})")
        for line in c["_bad"]:
            err.append(f"{slug}: header line with no 'key: value': {line[:60]!r}")
        for k in c["_dup"]:
            err.append(f"{slug}: the key '{k}' is there twice")
        for k in REQUIRED:
            if not c.get(k, "").strip():
                err.append(f"{slug}: no '{k}'")
        for k in c:
            if not k.startswith("_") and k not in REQUIRED + OPTIONAL:
                err.append(f"{slug}: unknown key '{k}' (the page does not show it; see the README table)")
        st = c.get("status", "")
        if st and st not in STATUSES:
            err.append(f"{slug}: status '{st}' is not one of {', '.join(STATUSES)}")
        if c.get("added") and not re.fullmatch(DATE, c["added"]):
            err.append(f"{slug}: 'added' must be a date as DD-Mon-YYYY, not {c['added']!r}")
        if c.get("checked") and not re.match(DATE, c["checked"]) and not c["checked"].startswith("not checked"):
            warn.append(f"{slug}: 'checked' does not start with a date as DD-Mon-YYYY")
        if st in ("started", "done") and not c.get("reader"):
            err.append(f"{slug}: status '{st}' needs a 'reader' address")
        if c.get("reader") and not re.fullmatch(READER, c["reader"]):
            err.append(f"{slug}: 'reader' must be https://openseforim.org/<slug>/ with the last slash, not {c['reader']!r}")
        if c.get("reader") and st in ("proposed", "researched", "set-aside"):
            warn.append(f"{slug}: has a reader but the status is '{st}'")
        if st == "set-aside" and not c.get("reason"):
            err.append(f"{slug}: status 'set-aside' needs a 'reason'")
        if c.get("queue"):
            if not re.fullmatch(r"[1-9]\d*", c["queue"]):
                err.append(f"{slug}: 'queue' must be a whole number, not {c['queue']!r}")
            elif st in ("started", "done", "set-aside"):
                warn.append(f"{slug}: has 'queue: {c['queue']}' but the status is '{st}'; delete the queue line")
            else:
                queue.setdefault(int(c["queue"]), []).append(slug)
    for n, slugs in sorted(queue.items()):
        if len(slugs) > 1:
            err.append(f"queue number {n} is on more than one work: {', '.join(slugs)}")
    if queue and sorted(queue) != list(range(1, len(queue) + 1)):
        warn.append(f"the queue numbers are {sorted(queue)}: number them 1 to {len(queue)} with no gap")
    return err, warn


def read_works(src):
    if re.match(r"https?://", src):
        req = urllib.request.Request(src, headers={"User-Agent": "openseforim-candidates-check"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    return json.loads(Path(src).read_text(encoding="utf-8"))


def is_complete(label):
    """'Complete · 13 parts' and 'Complete' are complete; 'Imrei Binah complete' is complete only in part."""
    return label.partition(" · ")[0].strip().lower() == "complete"


def check_works(cands, works):
    warn, note = [], []
    labels = {w["url"]: w.get("status_label", "") for w in works if w.get("url")}
    used = set()
    for slug, c, _ in cands:
        if not c or not c.get("reader"):
            continue
        used.add(c["reader"])
        if c["reader"] not in labels:
            warn.append(f"{slug}: the reader {c['reader']} is not in works.json")
            continue
        label, st, stage = labels[c["reader"]], c.get("status"), c.get("stage", "")
        if st == "done" and not is_complete(label):
            warn.append(f"{slug}: status 'done', but the reader's status line is {label!r}")
        if st == "started" and is_complete(label) and not stage:
            warn.append(f"{slug}: status 'started', but the reader's status line is {label!r}. Set 'done', or add a "
                        "'stage' line that says what part of the work is not started")
        if st == "started" and stage and not is_complete(label):
            note.append(f"{slug}: the 'stage' line is shown in place of the reader's status line ({label!r}). "
                        "Delete it when it only repeats the extent, so that the page cannot go out of date")
        if st == "done" and stage:
            note.append(f"{slug}: a complete reader needs no 'stage' line; the page shows the reader's status line")
    rest = sorted(u.rstrip("/").rsplit("/", 1)[1] for u in labels if u not in used and u.startswith("https://openseforim.org/"))
    if rest:
        note.append("readers with no candidate file (not on /next/): " + ", ".join(rest))
    return warn, note


def check_roadmap(cands, body):
    """Issue 1: a table of the works in progress, then '## Done'. A reader is found by its address or its title."""
    warn = []
    todo, _, done = body.partition("\n## Done")
    for slug, c, _ in cands:
        if not c or c.get("status") not in ("started", "done"):
            continue
        t = re.search(r"\*([^*]+)\*", c.get("title", ""))
        keys = [k for k in (c.get("reader", "").rstrip("/"), f"*{t.group(1)}*" if t else "") if k]
        here = "progress table" if any(k in todo for k in keys) else ""
        there = "Done table" if any(k in done for k in keys) else ""
        if not here and not there:
            warn.append(f"{slug}: not found in the roadmap (by {' or '.join(keys)})")
        elif c["status"] == "done" and not there:
            warn.append(f"{slug}: status 'done', but the roadmap has it only in the progress table")
        elif c["status"] == "started" and not here:
            warn.append(f"{slug}: status 'started', but the roadmap has it only in the Done table")
    return warn


def main(argv):
    arg = lambda name: argv[argv.index(name) + 1] if name in argv else None  # noqa: E731
    cands = load(HERE / "candidates")
    err, warn = check_files(cands)
    note = []
    works = arg("--works")
    if not works and (HERE.parent / "openseforim-site" / "works.json").exists():
        works = str(HERE.parent / "openseforim-site" / "works.json")
    if works:
        try:
            w, n = check_works(cands, read_works(works))
            warn += w
            note += n
        except (OSError, ValueError) as ex:
            warn.append(f"works.json not read from {works}: {ex}")
    if "--roadmap" in argv:
        r = subprocess.run(["gh", "issue", "view", "1", "-R", "openseforim/candidates", "--json", "body"],
                           capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            warn.append(f"the roadmap was not read: {r.stderr.strip()[:200]}")
        else:
            warn += check_roadmap(cands, json.loads(r.stdout)["body"].replace("\r\n", "\n"))
    n_st = {}
    for _, c, _ in cands:
        if c:
            n_st[c.get("status", "?")] = n_st.get(c.get("status", "?"), 0) + 1
    head = (f"{len(cands)} candidate files (" + ", ".join(f"{n} {k}" for k, n in sorted(n_st.items())) + "); "
            f"works.json: {works or 'not compared'}")
    print(head)
    for kind, items in (("ERROR", err), ("WARN", warn), ("note", note)):
        for x in items:
            print(f"{kind}: {x}")
    print(f"{len(err)} errors, {len(warn)} warnings, {len(note)} notes")
    if arg("--summary"):
        md = ["### Candidate files", "", head, ""]
        for kind, items in (("Errors", err), ("Warnings", warn), ("Notes", note)):
            if items:
                md += [f"**{kind}**", ""] + [f"- {x}" for x in items] + [""]
        if not (err or warn or note):
            md.append("No fault found.")
        with open(arg("--summary"), "a", encoding="utf-8") as f:
            f.write("\n".join(md) + "\n")
    return 1 if err or (warn and "--strict" in argv) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
