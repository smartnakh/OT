# Prompt for GitHub Copilot (agent mode): high-quality Core SDP screenshots

> Copy everything below the line into GitHub Copilot Chat in **Agent mode**, with this repository (`smartnakh/OT`) open.
> Before you start, set these environment variables in your terminal: `CSDP_URL` (sandbox URL, including the shared space and workspace IDs), `CSDP_USER` and `CSDP_PASSWORD` (a **demo** user, not `sa@nga`).

---

You are helping me re-shoot screenshots for the Core SDP extensibility videos in this repo. Read `feedback/README.md`, `feedback/feedback.json` (column `triage`) and `feedback/screenshots-a-refaire.md` first: they explain why each shot is needed.

## Goal

Produce **polished, presentation-quality screenshots** of Core SDP (OpenText Core Software Delivery Platform) that:
1. replace every faulty capture listed in `feedback/screenshots-a-refaire.md` (section "Shot list A–F" below), and
2. show each of our extensions at its best (section "Extension gallery" below).

The result must look like a real, well-kept product demo: realistic data, nothing internal, nothing broken.

## Tooling

- Write a Playwright script in TypeScript (or Python) under `tools/screenshots/`. Do not hard-code credentials: read `CSDP_URL`, `CSDP_USER` and `CSDP_PASSWORD` from the environment, and never commit them, `storageState` files or `.env` files (add them to `.gitignore`).
- Log in once through the normal Core SDP login page, exactly as a user would, then save the session with `storageState` and reuse it for every shot.
- Viewport **1920×1080**, `deviceScaleFactor: 2` (so the PNGs are 3840×2160), browser zoom 100%, light theme, English UI.
- Save PNGs to `screenshots/<section>/<id>-<short-name>.png`, e.g. `screenshots/A/A1-hub-zip-selected.png`.
- Wait for the network to be idle and for every spinner or skeleton to disappear before each shot. Hide toasts, cookie banners and "what's new" popups unless they are the subject.
- Where a shot needs a highlighted element, also save a second version with a soft, rounded highlight (2 px OpenText blue `#1A73E8`-ish outline with a light glow). Never cover buttons with callouts.
- Capture the page only (not the OS or browser chrome), so no `localhost` URL, bookmarks or tabs appear.

## Data and safety rules

- Work **only in the sandbox space/workspace given by `CSDP_URL`**. Never touch another space.
- Use one Core SDP version for everything (27.1). If the tenant shows another version, stop and tell me.
- Use a clean demo user. No `sa@nga`, no developer names, no test strings like "asdf", "test123" or "TODO" anywhere on screen.
- Seed realistic demo data through the REST API if needed (a fictional banking/e-commerce product, e.g. "Payments 4.2"): features with 3–6 child stories each, story points, phases (New, In Progress, In Testing, Done), owners with plausible names, 2–3 releases with milestones, defects of mixed severity and age, manual tests with runs. Tag everything you create with a `demo-shots` tag so I can clean up later.
- Before any destructive step (Delete, Replace, Upload over an existing action), **stop and ask me**. For the "Replace" shot, capture the moment the Replace dialog opens on the right row, then Cancel.
- Do not change global space settings beyond what a shot needs; list any change you made at the end.

## Shot list A–F (re-captures for the videos)

For each shot, the video timecodes it replaces are given in brackets.

**A. Installation (Ep2 + tutorial)**
- **A1** [Ep2 2:29, tutorial 15:31] Settings (gear) › Management › External action editor › *Upload Bundle*, purpose *Upload New Action*, file picker showing the **Extensibility Hub ZIP selected** (file name readable). OK and Cancel visible. Because the native file picker can't be screenshotted, show Core SDP's own upload dialog with the chosen file name filled in.
- **A2** [Ep2 3:30–3:38, tutorial 16:08–16:19] Extensibility Hub, *Public* tab, right after installing **Work Items**: its row shows the **installed** status. Plus **A2b**: *Actions Manager* tab with the new Work Items row. (Before this, uninstall Work Items, but ask me first.)
- **A3** [Ep2 1:59, Ep4 2:30, tutorial 11:40 and 12:54] The **Settings gear menu (top right) open**, with **Management › External action editor** visible and hovered. Not the left-hand ☰ menu.

**B. Ep4**
- **B1** [Ep4 4:08–4:10] Hub › Actions Manager with the **Replace** action on the **Work Items** row (the row the example changes), Replace dialog open. Cancel afterwards.
- **B2** [Ep4 4:10–4:16] The Work Items side panel on a feature, **showing the release of each item** (updated version of the panel).
- **B3** [Ep4 1:33] (Only if Claude is reachable in the browser; otherwise skip and tell me.) The Claude chat with the sent message: *"For our product owners, a sidebar on features that lists their child stories, with their phase and story points. Read only."*

**C. Ep1**
- **C1** [Ep1 0:00 and 3:33] A **beautiful sidebar** on a feature, e.g. Child Stories (phase badges, story points, owners) or Workflow (entity-phase-inspector), with rich demo data. This is the first image viewers see: make it the best shot of the set.
- **C2** [Ep1 3:52] The **Custom Preview** example panel on a clean item, with no dev login and no localhost URL visible.

**D. Tutorial**
- **D1** [24:47–25:11] Only if available: a plan of record generated from the **live** workspace schema (not "SAMPLE TEMPLATE – DEMO MODE"), with fields name, phase, story points. Otherwise skip and tell me.
- **D2** [28:54–29:09] A **defect severity widget** on a dashboard **next to** the defects list filtered the same way (no deferred defects), both showing **the same total**.
- **D3** [17:09] External action editor with an entry **deleted**, just before Save. (Ask me before saving.)
- **D4** [11:52] External action editor **without** the widget entry (before upload).
- **D5** [14:11] The dialog where the user must *not* click the close button, with that close button fully visible.

**E. Claude (new layout)** [Ep3 2:47–3:01, tutorial 20:54]: only if I'm signed in to claude.ai in this browser, otherwise skip.
- **E1** The Claude setting **"Create and edit files"** switched on (find it in Claude's settings).
- **E2** The upload path **Plugins › Add › Upload plugin**, with the menu open.

**F. Ep2 extras**
- **F1** [3:40] A detail page with the sidebar **closed**, then **F1b** *Manage sidebar tabs* with the extension switch on and *Apply* visible.
- **F2** [4:01] A list toolbar showing an **External Action button**.
- **F3** [4:52] The Hub install dialog with the **workspaces field left empty** ("all workspaces").

## Extension gallery

For each installed extension below, take **3 shots**: (1) where users find it (toolbar button, sidebar tab or dashboard tile), (2) the extension **open with rich, realistic data**, in the view(s) listed, and (3) one detail or interaction state that shows its value (a filter, a drill-down, a hover, a result). Use the views in the "Views" column; if the extension supports both list and details, shoot both.

| Title | Name | Type | Entity types | Views |
|---|---|---|---|---|
| Defect SLA & Age Tracker | `defect_age_panel` | Side Panel | defect | list, details |
| Epic → Run Traceability | `epic-trace-dashboard-widget` | Widget | work_item | list |
| Extensibility Hub | `extensibility-hub` | Action (large) | api_access | list |
| Instantiate as Requirement Template | `instantiate_requirement_template` | Action (large) | requirement_document | list, details |
| Manual Test Coverage & Execution | `manual-test-coverage-widget` | Widget | work_item | list |
| Planning Poker (Live) | `planning_poker_live` | Action (large) | story, quality_story | list |
| Release & Milestone Gantt | `release_milestone_gantt` | Action (large) | release | list |
| Scope Timeline | `release-scope-timeline` | Action (large) | release | list, details |
| Test Execution Backlog Planning | `test_execution_backlog_planning` | Action (large) | work_item, run_manual, run_suite | list |
| Workflow | `entity-phase-inspector` | Side Panel | work_item, test, requirement_document, task, bdd_spec, model_unit | list, details |

Staging tips:
- **Side panels**: pick an item with lots of data (several linked items, a long phase history), and open the panel on the details view.
- **Widgets**: add them to a clean dashboard with 2–3 native tiles around them, so they look integrated. Make sure the numbers are non-zero and varied.
- **Large actions** (dialogs): select 3–5 meaningful items first, so the dialog has content. For Planning Poker, show a round with several votes revealed. For the Gantt and Scope Timeline, use a release with 3+ milestones spread over several months.
- Also take **one clean shot of the login page** (empty fields, nothing typed), and one of the landing page right after login.

File names: `screenshots/gallery/<name>/<1-entry|2-open|3-detail>[-list|-details].png`.

## Deliverables

1. The script in `tools/screenshots/`, with a README on how to re-run it.
2. All PNGs under `screenshots/`.
3. `screenshots/MANIFEST.md`: one table row per PNG with the id, file, what it shows, the video and timecode it replaces (or "gallery"), and anything you could not do and why.
4. A list of the demo data you created (tag `demo-shots`) and any setting you changed.

Work section by section, and show me A1–A3 first so I can validate the style before you do the rest.
