# Prompt for Claude Code (on Gil's machine): implement all the feedback

> Start Claude Code in your local clone of `smartnakh/OT` (the folder with `1-series/`, `2-tutorial/`, `screenshots/`…), with the Claude in Chrome extension connected, then paste everything below the line.

---

Your job: **implement every feedback row in `feedback/feedback.csv` whose `triage` is `breaker` or `relevant`** (74 rows) in the Core SDP extensibility videos of this repository, end to end, one row at a time, and mark each row done. Skip `not_relevant` rows and rows with an empty `triage` (praise, summaries).

## 1. Setup

1. The feedback files are on branch `claude/project-thread-5fq33p`. Run `git fetch origin claude/project-thread-5fq33p`. If my working tree is clean, create a work branch from it: `git checkout -b feedback-fixes FETCH_HEAD`. If it isn't, stop and ask me. Never push to `main`.
2. Read `feedback/README.md` (field definitions), `feedback/feedback.json` (source of truth: `id`, `film`, `timecode`, `triage`, `said`, `problem`, `fix`, `also_applies_to`), and `feedback/screenshots-a-refaire.md` (shot ids A1…F3, with the video and timecode each shot replaces).
3. Find how the films were produced: slide or scene sources, the TTS tool and voice used for the narration, the render/montage scripts or project. Look in this repo, its parent folder and my usual project folders. Find which tools are installed (ffmpeg, node, python, a TTS CLI; check API key **names** only, never print a value).
   - If you find the sources: fix things **at the source** and re-render. This is the preferred path.
   - If you don't: tell me in one short message what you looked for, then continue with the fallback in section 4 while you wait for my answer. Don't stop the whole job for it.

## 2. Screenshots: use mine when they're good, retake them when they're not

My screenshots are in `screenshots/` (3840×2160, English UI, Core SDP 26.4). `screenshots/SCREENSHOTS.md` lists what's there now; ignore `MANIFEST.md` except for its demo-data cleanup list. Each `-highlight` file is the same shot with a blue outline: use the **plain** versions by default.

Check every screenshot before using it: sharp, nothing cut off or overlapping, no personal or internal data, realistic data, and it matches the narration it goes with. Already checked:

| Shot | Verdict | Use for |
|---|---|---|
| A1 `hub-zip-selected` | Good. Crop on the Upload Bundle dialog. | Ep2 2:29, tutorial 15:31 (FB-026, FB-070) |
| A2 `public-work-items-installed` | Good. Crop on the table so "Work Items · Installed" is readable. | Ep2 3:30–3:38, tutorial 16:08 (FB-027, FB-071) |
| A2b `actions-manager-work-items` | Good | Optional follow-up shot for FB-027/071 |
| A3 `settings-gear-external-action-editor` | Good. Crop on the gear menu. | Ep2 1:59, Ep4 2:30, tutorial 11:40 and 12:54 (FB-028, FB-057, FB-075) |
| B1 `replace-bundle-dialog` | Good | Ep4 4:08–4:10 (FB-055) |
| B2 `work-items-panel` | **Retake.** The panel doesn't show the release of each item, which FB-058 is about. | Ep4 4:10–4:16 (FB-058) |
| B3 `claude-chat-sent-message` | Good. Crop the top; the rest is empty. | Ep4 1:33 (FB-056) |
| C1 `release-overview-*` | Good. This is the new hero shot. | Ep1 0:00 and 3:33 (FB-013, FB-088) |
| E1 `create-and-edit-files` | Usable **only cropped**: remove the Voice section (spoken language, style). | Ep3 2:47–3:01, tutorial 20:54 (FB-043, FB-078) |
| E2 `plugins-add-upload` | Good | Same rows as E1 |
| F1 `sidebar-closed` | **Retake.** The View type menu is open. Need the detail page with the sidebar closed and no menu open. | Ep2 3:40 (FB-029) |
| F1b `manage-sidebar-tabs` | Good | Ep2 3:40 (FB-029) |
| F2 `external-action-button` | Good | Ep2 4:01 (FB-032) |
| F3 `install-dialog` | **Retake.** It shows the WSJF install. Need the Work Items install dialog with the workspaces field left empty. | Ep2 4:52 (FB-107) |

No screenshot exists yet for: Ep1 3:52 Custom Preview (FB-016: blur `sa@nga` and the localhost URL in the existing footage; retake only if a blur looks bad), tutorial 17:09 (FB-077), 24:47–25:11 (FB-079), 28:54–29:09 (FB-080), 11:52 (FB-081), 14:11 (FB-082). Take these with Claude in Chrome.

**Retakes with Claude in Chrome** (in my Chrome, where I'm signed in to Core SDP):
- Before you start, list the shots you'll retake and why, in one message. Then go ahead.
- Work only in the sandbox space and workspace the existing screenshots use (`DEMO AI`, release AOS1/AOS2, feature 87005 *Advantage Online Store*). Don't touch any other space.
- Use demo data only (tag `demo-shots`). No `sa@nga`, no developer names, no `localhost` URL, no test strings, no personal settings.
- Same framing as my set: 1920×1080 window, 100% zoom, English UI, light theme, page only (no browser chrome). Save as the original name plus `-v2`, keep the original, and add the file to `SCREENSHOTS.md`.
- Never click Delete, Replace, Save, Install or Apply on a real object just to stage a shot: open the dialog, capture it, then Cancel. Ask me before anything that changes data or settings.

**Hard rule. NEVER use any image from `feature_work_items`, `external_panel_wsjf` or `external-details` (including `external-details/images/`), anywhere, for any purpose. They don't look good.** Never re-shoot or imitate them either. In `screenshots-and-images.zip`, the `images\` files lost their example folder names, so never take an image from the zip. Example images may come only from `external_action_widget/images/` and `external_panel_template/images/` on disk.

## 3. The loop: one row at a time

Process rows in this order: all `breaker` rows first, then `relevant`, film by film (ep1, ep2, ep3, ep4, tutorial). Rows that share a fix (see `also_applies_to`, e.g. the same capture in Ep2 and the tutorial) are done together.

For each row:
1. Read `said`, `problem` and `fix`. Find the exact moment in the film: use `captions.vtt` cue times (they match the MP4 to within a second; the `timecode` field and `voiceover-script.md` can be off by 1–3 s).
2. Apply the fix:
   - **Screen fixes**: put the right screenshot in place for the whole span of the matching narration.
   - **Voice fixes**: rewrite the line as the `fix` says. Regenerate it with the **same TTS voice and settings** as the rest of the film, and fit it into the timeline (adjust the following shots, don't speed the voice up). Update `voiceover-script.md` and `captions.vtt` (cue times included).
   - **Edit-only fixes**: swap shots, re-time bullets and tiles to the voice, trim silent end cards, hold fast shots longer.
   - **Visual fixes on slides**: fix them in the slide source (alignment, centered icons, overlaps, typos, the "your need?" label…).
3. Check it: extract frames with ffmpeg at the start, middle and end of the changed span and **look at them**. Check that audio and captions are in sync.
4. In `feedback/feedback.json`, set `status` to `done`, and put in `notes` what you did and the new timecode. If you can't do it, set `wont_fix` (or leave `open`) and say why in `notes`. Run `python3 feedback/build.py`.
5. Move to the next row. Don't stop to ask me unless you're blocked; collect the questions and ask them together.

After each film: render it, check its length, update `youtube-description.txt` chapters and the length in `README.md` if they changed, and commit (`Ep2: apply feedback FB-026…`). Keep each MP4 under 100 MB (the tutorial is 720p for that reason). The webinar and the learning film share some lines (see `also_applies_to`): ask me before you change them.

## 4. Fallback if the production sources can't be found

Work directly on the MP4s with ffmpeg, and keep the original audio:
- **Screens**: the series uses a layout with the step list on the left and a mock browser on the right. In the 1080p episodes, the browser content area is about **x 716–1846, y 232–992** (1130×760), under the URL bar. Crop each screenshot around its subject to that aspect ratio (1.487) and overlay it there, between the cue times of the matching narration. In the 720p tutorial, scale those numbers by 2/3, and check them on a frame first.
- **Blur** (FB-016): blur only the login and URL lines.
- **Swap shots** (FB-054, FB-072): swap the video of the failed-build shot and the clean-report shot, keeping the audio.
- **Trim end cards**: cut the silent tail, keep a short fade.
- **Voice lines and slide text**: these can't be done properly without the sources and the TTS voice. Leave those rows `open`, with a note, and list them for me.

## 5. Safety

- Never push to `main`, never force-push, never delete anyone's files. Keep the original MP4s in git history (overwrite them in place on the work branch).
- Ask me before anything irreversible, or anything outside this repo and the sandbox.

## 6. When you're done

Push the branch `feedback-fixes`, and give me:
- a table **feedback id → what you did → film and new timecode**, and
- the rows left `open` or `wont_fix`, with the reason, and the screenshots you retook.
