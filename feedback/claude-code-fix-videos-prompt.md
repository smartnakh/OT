# Prompt for Claude Code (on Gil's machine): apply the feedback to the videos

> Paste everything below the line into Claude Code, started in your local clone of `smartnakh/OT` (the folder that holds `1-series/`, `2-tutorial/`, `screenshots/`…). Claude Code will first look around and ask you its questions; it won't change anything before you answer.

---

You are going to apply reviewer feedback to the Core SDP extensibility videos in this repository. **Phase 1 is read-only: investigate, then ask me your questions and wait for my answers. Do not edit, render, delete or commit anything before I answer.**

## 0. Get the feedback files

The feedback database is on the branch `claude/project-thread-5fq33p`, not on `main`. Run `git fetch origin claude/project-thread-5fq33p` and read these files from it (e.g. `git show FETCH_HEAD:feedback/feedback.json`), or check out that branch if my working tree is clean (ask me first if it isn't):

- `feedback/feedback.json`: source of truth, one row per remark. Key fields: `id`, `film`, `timecode`, `severity`, **`triage`** (`breaker` / `relevant` / `not_relevant`), `triage_reason`, `said`, `problem`, `fix`, `status`.
- `feedback/README.md`: field definitions. `feedback/build.py` regenerates the CSV and summary after you edit the JSON.
- `feedback/screenshots-a-refaire.md`: the re-capture list (ids A1…F3), with the video and timecode each shot replaces.

**Scope:** every row with `triage` = `breaker` or `relevant`. Skip `not_relevant` rows. Do the breakers first.

## 1. The new screenshots

They are in `screenshots/` (also zipped as `screenshots-and-images.zip` in the repo root). Read **`screenshots/SCREENSHOTS.md`**: it lists what's actually there. Ignore `screenshots/MANIFEST.md` except for the demo-data cleanup list; it describes files that were removed.

- All PNGs are 3840×2160, English UI, tenant **Core SDP 26.4**. Each `-highlight` file is the same shot with a 2 px blue outline.
- The `D/` folder was removed on purpose; `C/` is now the **Release Overview** panel (the new hero shot for Ep1), not Child Stories.
- Existing example images can also be used, but **only** from these folders: `external_action_widget/images/` and `external_panel_template/images/`.

**Quality check and re-shoots.** I provide these screenshots, and you use them by default. Before using each one, open it and check its quality: sharp, nothing cut off or overlapping, no personal or internal data, realistic data, nothing broken on screen, and it matches the narration it goes with. **If a screenshot isn't good enough, you may retake it yourself with the Claude browser extension (Claude in Chrome)**, in my Chrome, where I'm already signed in to Core SDP. Rules for re-shoots:
- First list the shots you want to retake and why, and tell me before you start.
- Work only in the sandbox space and workspace the existing screenshots use. Don't touch any other space.
- Use the demo data tagged `demo-shots`. No `sa@nga`, no developer names, no `localhost` URL, no test strings.
- Same framing as the set: 1920×1080 window at 100% zoom, English UI, light theme, the page only (no browser chrome). Same file name as the shot you replace, plus `-v2` (keep the original).
- Never click Delete, Replace, Save or Install on a real object to stage a shot. Open the dialog, capture it, then Cancel. Ask me before anything that changes data or settings.
- Never re-shoot from or reproduce the forbidden examples below.
- Add each new file to `screenshots/SCREENSHOTS.md` with what it shows and why it was retaken.

**Hard rule. NEVER use any image from `feature_work_items`, `external_panel_wsjf` or `external-details` (including `external-details/images/`), anywhere, for any purpose.** They don't look good. In the zip, the `images\` files lost their example folder names, so never take an example image from the zip: take it from its folder on disk, so you know where it comes from.

## 2. The four work packages

Map every in-scope row of `feedback.json` to one of these, and use the screenshot ids from `screenshots-a-refaire.md`:

1. **Re-captures.** Replace the faulty screens with the new PNGs: A1 (Ep2 2:29, tutorial 15:31), A2/A2b (Ep2 3:30, tutorial 16:08), A3 (Ep2 1:59, Ep4 2:30, tutorial 11:40 and 12:54), B1 (Ep4 4:08), B2 (Ep4 4:10–4:16), B3 (Ep4 1:33), C1 (Ep1 0:00 and 3:33), E1/E2 (Ep3 2:47–3:01, tutorial 20:54), F1/F1b (Ep2 3:40), F2 (Ep2 4:01), F3 (Ep2 4:52). Match the length of each shot to its narration.
2. **Voice lines.** Rewrite and regenerate the lines named in the rows' `fix` field, for example: the rights sentence (Ep1 1:20, FB-015/FB-094), the Claude plan requirement (Ep3 1:49, tutorial 1:03), the new Claude menus with both layouts (Ep3 2:47, tutorial 20:54), "F12, or Option+Command+J on a Mac", "Upload the ZIP as it is; unzip a copy to get the scripts", "test it with a few user scenarios", the Ep4 closing call to action, a more neutral "without waiting for a release" message (FB-089), "live" and "once" pronunciation. Use the **same voice** as the existing narration. Update `voiceover-script.md` and `captions.vtt` for every changed line.
3. **Edit-only fixes.** Swap the validation-report shots (Ep4 2:12, tutorial 25:54), re-sync bullets and tiles to the voice (Ep1 0:43, 3:56, 4:19; Ep4 1:49), trim the silent end cards, shorten Ep3's intro so step one starts around 1:00, slow down the shots listed as too fast.
4. **Visual quick wins.** Alignments, centered icons, overlaps, the "take affect" typo, the orphan "Platform." caption, the "your need?" roadmap label, Oren's end-slide icons, and so on.

## 3. Phase 1: investigate, then ask

Before asking, find out by yourself:
- **How the films were produced**: look for the slide/scene sources, the TTS tool and voice settings, the render or montage pipeline (scripts, project files, ffmpeg commands), in this repo and next to it. If they aren't here, ask me where they are. Don't try to rebuild a pipeline from the MP4s without asking.
- Which tools are installed (ffmpeg, a TTS CLI or API key name — never print the key's value — node, python, etc.).
- For each in-scope row: which work package it belongs to, and whether a screenshot or source file is available for it.
- Which screenshots fail the quality check and should be retaken with Claude in Chrome, and whether the extension is available.

Then ask me **all** your questions in one message, including at least these open points:
1. **Version**: the new screenshots are from Core SDP **26.4**, while some existing captures are 27.1. Do we keep 26.4 everywhere (and re-shoot the 27.1 captures that remain), or leave the mix?
2. **Missing shots**: there is no new capture for Ep1 3:52 (Custom Preview with the dev login: blur `sa@nga` and the localhost URL instead?), tutorial 17:09 (entry removal), 24:47–25:11 (plan of record), 28:54–29:09 (severity widget), 11:52 and 14:11. For each: blur/crop/edit the existing footage, change the narration, or leave it?
3. **Highlight or plain**: use the `-highlight` versions by default, or the plain ones?
4. **Deliverables**: overwrite the MP4s in place (with git history as the backup), or write new versions to a separate folder (e.g. `v2/`)? On a new branch?
5. Anything else that blocks you, with your recommended answer for each question.

Wait for my answers.

## 4. Phase 2: execute (only after my answers)

- Work on a new branch, e.g. `feedback-fixes`. Never push to `main`.
- Order: breakers first, then the rest, film by film (Ep1, Ep2, Ep3, Ep4, tutorial). The webinar and learning film share some lines (see `also_applies_to`): ask before touching them.
- After each film: render it, check every changed timecode (extract a frame with ffmpeg at each one and look at it), check that the audio and captions are in sync, and give me a short report with the new timecodes.
- In `feedback/feedback.json`, set `status` to `done` for each row you fixed (or `wont_fix`, with a `notes` explanation), then run `python3 feedback/build.py`.
- Update the YouTube kits if a chapter timecode or a length changes (`youtube-description.txt`, `README.md`).
- Commit per film with clear messages. Keep MP4s under GitHub's 100 MB limit.
- Ask me before anything destructive or irreversible (deleting files, force-push, uploading anything outside the repo).

At the end, give me a table: feedback id → what you did → film and new timecode, plus everything you skipped and why.
