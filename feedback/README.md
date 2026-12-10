# Feedback database

All the feedback received on the films, one row per remark.

| File | What it is |
|------|------------|
| `feedback.json` | **Source of truth.** Edit this file. |
| `feedback.csv` | Same data for Excel / Google Sheets. Generated. |
| `summary.md` | Counts per batch, film and severity. Generated. |
| `build.py` | Checks `feedback.json` and regenerates the CSV and summary: `python3 feedback/build.py` |

## Fields

| Field | Meaning |
|-------|---------|
| `id` | `FB-001`, `FB-002`… never reused |
| `batch` | Order in which the feedback arrived (1 = Tal, 2 = Andre, 3 = Oren…) |
| `reviewer`, `date`, `source` | Who, when (blank if unknown), and in what form |
| `film` | `ep1`–`ep4`, `series`, `tutorial`, `webinar`, `learning-film`, `skill-film`, or `all` |
| `also_applies_to` | Other films with the same issue, separated by `; ` |
| `timecode` | Time in the published MP4, if any |
| `severity` | `must_fix`, `should_fix`, `polish`, `praise`, `general` |
| `triage` | `breaker` (fix before publishing: wrong, misleading or leaks data), `relevant` (worth fixing), `not_relevant` (skip); blank for praise and summaries |
| `triage_reason` | Why, for breakers and not-relevant items |
| `kind` | `problem`, `suggestion`, `positive`, `opinion`, `summary` |
| `aspect` | Topic, e.g. `screen_vs_voice`, `visual`, `narration`, `accuracy`, `pacing`, `format`, `message` |
| `title` | One-line summary |
| `said` | What the voice says at that moment (when quoted) |
| `problem`, `fix` | The issue and the suggested fix |
| `raw_quote` | The reviewer's own words, when available |
| `rating` | Score, if the reviewer gave one |
| `status` | `open`, `planned`, `done`, `wont_fix` |
| `notes` | Our own notes |
