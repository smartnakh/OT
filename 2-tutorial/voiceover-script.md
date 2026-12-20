# Core SDP Extensibility, step by step: voice-over script

Single narrator (synthetic voice). Timestamps match the final video (33:51).

## [0:01] Introduction

**0:01**  Welcome. In this tutorial, you'll learn how to extend OpenText Core Software Delivery Platform with features of your own: in the sidebar, in the toolbar, on the dashboard, and in a full browser tab.

**0:15**  We'll start with how extensions work. Then, step by step, you'll download ready-made examples, upload them, turn them on, and manage them with the Extensibility Hub.

**0:26**  In the second half, you'll build your own extension with the SDP Plugin Generator, a Claude Skill, just by describing what you need in plain English.

**0:36**  Every procedure in this video is shown click by click, and you'll find all the steps and links in the video description. Use the chapters to jump to the part you need.

**0:47**  Here's what you need. Core SDP 26.1 or later. Access to Settings, Management, to upload extensions; that's usually a space administrator. A sandbox workspace for your first tests. And, for the second half, a Claude environment with Skills: any Claude plan with code execution turned on, Claude Code, or the Claude API.

## [1:10] Why extend Core SDP

**1:10**  Chapter one: why extend Core SDP.

**1:14**  Every team has its own process, and its own wish list. A readiness check that follows your definition of done. A panel that shows exactly the fields your auditors look at. An export in the format your finance team expects.

**1:30**  Core SDP's roadmap serves thousands of customers, so needs this specific may never reach the top of the list. Extensions close that gap. You add your own features on top of Core SDP, without changing the product, and without waiting for a release.

**1:48**  Three principles keep this safe. Extensions live in context, right where people work. They run with each user's own session and permissions, so they can't show or change anything that user couldn't already see or change. And they're yours: you decide what they do, who reviews them, and where they're installed.

## [2:08] How extensions work

**2:08**  Chapter two: how extensions work.

**2:11**  All extensions use one framework, called External Actions. When a user opens a sidebar or clicks a button, Core SDP loads your web page from the bundle you uploaded.

**2:23**  It passes the context in the page address: the shared space, the workspace, the item type, and the ids of the selected items. Your page then calls the Core SDP REST API, with the user's own session, to read or update data. And it can ask Core SDP to refresh the item, or the list.

**2:45**  Where an extension appears is described in one small file, the manifest. Here's a real one. Name and title identify the extension. The icon comes from the Core SDP icon set. Entity type and views say which items it applies to: here, features, in the list and details views.

**3:05**  Single entity means one item at a time. The mode block makes it a side panel, in the backlog modules. And the URL tells Core SDP which page to open, and which context to pass.

**3:19**  Change the mode to widget, and it becomes a dashboard tile. Remove the mode and set a dialog size, small, medium or large, and it becomes a toolbar button that opens a dialog. Remove the dialog too, and it opens in a new tab.

**3:36**  Here are the three variants side by side. For a widget, the mode name is widget. For a toolbar button, there's no mode, and the dialog is small, medium or large. For a new-tab tool, there's no mode and no dialog. Everything else stays the same: name, title, icon, entity types, views and URL.

**3:58**  The page and its manifest travel together in a zip file, called a bundle. Core SDP hosts it for you, so there's no server to deploy. One bundle can even hold several actions that share the same files.

**4:12**  Inside the bundle, you'll usually find an index.html page, its scripts and styles, and the manifest file, called action-configuration.json. Generated bundles also carry a small version file, with the build number.

**4:30**  One important point: extensions are imported once, for the whole shared space, and the space administrator activates each one for all workspaces, or only for the ones they choose. That's why we'll always start in a sandbox, and keep the list tidy.

**4:47**  Let's look at the URL more closely, because it's how your page gets its context. The bundle URL token points to the root of your uploaded bundle. Shared space and workspace say where the user is. Entity type and entity ids say what's selected. And octane URL gives the address of the Core SDP server, so your page can call the REST API on the same origin.

**5:12**  Your page can also talk back to Core SDP with a small set of events. The most useful ones ask Core SDP to refresh the current item, or the whole list, after your extension has changed something. That way, users see the change right away.

**5:29**  And to look native, an extension can use Core SDP's own stylesheet and icons. The SDP Plugin Generator does that for you, with a light theme that matches the product.

## [5:42] The four extension types

**5:42**  Chapter three: the four extension types.

**5:45**  Let's look at each one, with real examples from the public examples repository.

**5:52**  Sidebar plugins add a panel beside the selected item. Release Overview charts a release's defects, by priority and severity, and its test results. The Defect SLA and Age Tracker shows how old each defect is, and flags every SLA breach, right beside the defect list.

**6:12**  And the release timeline puts sprints, milestones and scope counts in the same panel. It's a rich model when you start your own. Good sidebars answer one question, follow the selection, and show a friendly empty state.

**6:29**  External Action buttons appear in the toolbar of a list or a details page, and act on one item or on the whole selection. Think of a readiness check before sprint planning, an export of the selected items, a push to your pipeline, a bulk update, or a first draft of release notes.

**6:49**  When a button writes data, make it safe: show a preview, ask for confirmation, and report what changed. And remember that a button only appears for the item types in its manifest. A button scoped to stories shows on a story's details page, sometimes under the toolbar's more menu.

**7:09**  Dashboard widgets give the team a shared overview. The widget example analyzes the backlog by priority, and each row drills down to the matching items. Its Data tab lets the dashboard owner pick the item type and build a filter, with the filter dialog people already know. Widgets read data, and their settings are saved with each dashboard.

**7:33**  New-tab plugins are complete web pages, in their own browser tab: ideal for boards, importers, planning views, or anything that compares several workspaces. They still receive the context they need, like the workspace and the selected items.

**7:50**  Which one should you start with? A read-only sidebar. It's low risk, useful from day one, and it teaches your team the whole cycle: request, review, upload and test. Then move on to widgets, and to buttons that write, once your review routine is in place.

**8:08**  Here are a few ideas we see often. For sidebars: related defects beside each story, an audit view of a feature's key fields, or the test coverage of a requirement. For buttons: an export, a readiness gate, or a bulk update. For widgets: open defects by severity, stories by phase for each team, or features at risk in the current release. And for new-tab tools: an importer, or a portfolio board across workspaces.

**8:36**  Across a company, it looks like this. A QA lead asks for related defects beside each story. A PMO asks for a portfolio export. A release manager asks for a readiness gate. And an administrator asks for a tool to review API access keys. Four different features, each built for its own workspace.

## [8:57] Before you install

**8:57**  Before you install anything, take one minute for this checklist.

**9:03**  First, use a sandbox. Because extensions are shared by the whole space, do every first upload, and every change, in a sandbox space or workspace.

**9:13**  Second, check your access. Only a space administrator can upload extensions, in Settings, Management, External action editor. If you don't see it, ask your space administrator.

**9:27**  Third, take a backup of what's installed. Open the External action editor, and click Download Actions, to save the current list of actions. If you use the SDP Plugin Generator kit, its read-only backup script also saves the shared bundle, in one file.

**9:46**  And fourth, give every extension an owner, who knows what it does and who uses it. The kit notes that a shared space holds up to sixty External Actions, so remove the experiments you no longer need.

## [9:59] Step 1: Download the examples

**9:59**  Step one: download the examples.

**10:04**  Open the External Actions examples repository on GitHub. The link is in the description.

**10:11**  Click the green Code button, then Download zip. Unzip the file on your computer.

**10:18**  You'll find one folder per example: feature_work_items, external_panel_wsjf, external-details, external_panel_template, and external_action_widget.

**10:29**  In each example, the dist folder contains the bundle, ready to upload. The sidebar examples also include a JSON file with the action definition. The widget's zip already includes its definition.

**10:46**  Please note: these examples are provided by OpenText as pre-release software, and they are not officially supported. By downloading them, you agree to the Marketplace Terms of Service, and to the OpenText EULA, and or the Cloud General Terms and Conditions, as applicable.

## [11:04] Step 2: Upload an extension

**11:04**  Step two: upload an extension, with the External action editor. We'll start with the widget, because its bundle already contains everything.

**11:16**  In Core SDP, open Settings, then Management, then External action editor. The toolbar has four buttons: Save, Load Demo, Upload Bundle, and Download Actions.

**11:28**  Click Upload Bundle. If a privacy notice appears, click Accept.

**11:33**  Now, the most important click of this tutorial. Set the Upload Purpose to Upload New Action. The dialog may suggest updating an existing action. Don't keep that: you'd overwrite it.

**11:50**  Choose the file external_action_widget.zip, from the widget's dist folder, and click OK.

**11:57**  Core SDP confirms that the actions were updated, and asks you to reload. Reload your browser: new and updated actions only appear after a reload.

**12:10**  For a sidebar example, the repository adds one step. Upload the example's zip from its dist folder in the same way. Then add the contents of its JSON file as the action's definition in the editor, and click Save. Then reload your browser.

**12:32**  So, the whole upload in one breath: Settings, Management, External action editor. Upload Bundle. Upload New Action. Choose the zip. OK. Reload. That's the routine you'll use for every new extension, including the ones you build yourself.

## [12:51] Step 3: Turn it on and use it

**12:51**  Step three: find your extension, and turn it on.

**12:56**  Dashboard widgets are added from the widget gallery. Open a dashboard, and click Add widget. In the Widget Gallery, open My Organization: that's where your uploaded widgets are. Select yours, and click Add to dashboard.

**13:10**  Then open the widget's menu, the three dots in its corner, and choose Configure. Go to the Data tab. Pick the item type and the filter by type; use Configure Filter if you need more conditions. Click Save. Then check the numbers against the same query in a list view.

**13:30**  Sidebar plugins are off by default, for each user. Open an item of the right type: for example, a feature in the backlog.

**13:39**  At the top right of the backlog, click the panel settings icon: Manage sidebar tabs. Switch your plugin on, and click Apply. Not the close button: that discards your change.

**13:51**  The new tab appears in the right rail. Select another item, and the panel follows the selection.

**13:58**  Try the other examples the same way. The Defect SLA and Age Tracker shows how old each defect is, and flags every SLA breach. And the release timeline shows sprints, milestones and scope counts, for the whole release, in one panel.

**14:19**  External Action buttons appear in the toolbar of the views listed in their manifest. If you don't see one, open an item's details page, and look under the toolbar's more menu.

**14:31**  When you roll out a sidebar, tell your users where to turn it on. Each person does it once.

## [14:37] Step 4: The Extensibility Hub

**14:37**  Step four: install the Extensibility Hub. The Hub is itself an extension, and it's the easiest way to manage all the others.

**14:48**  Download the Extensibility Hub bundle from the same examples repository.

**14:54**  Upload it exactly like the widget: Settings, Management, External action editor. Upload Bundle. Set the purpose to Upload New Action. Choose the Hub's zip file, click OK, and reload your browser.

**15:11**  To open the Hub, go to Settings, then Spaces, then the API Access tab. In the toolbar, click the Extensibility Hub button.

**15:20**  The Manage tab lists every extension installed in the shared space. From here, you can edit an extension and the workspaces it's active in, replace its bundle with a new one, or delete it.

**15:34**  The Download tab lists the examples from the repository. Open an example's details, and click Install. Choose its workspaces, click Install, and accept the terms of use: the Hub adds the example for you. Then reload your browser, and turn it on as we just saw.

**15:53**  A good routine: install an example from the Download tab in your sandbox, try it, read its source, and decide what your own version should do differently.

## [16:05] Step 5: Update and remove

**16:05**  Step five: update and remove extensions.

**16:10**  To ship a new version, use the Hub: in the Manage tab, choose Replace on your extension. Or, in the External action editor, click Upload Bundle, set the purpose to Update Existing Action, and select your own action, never another one. Choose the new zip, click OK, and reload. The existing entry is updated, without a duplicate.

**16:34**  To remove an extension, delete it in the Hub's Manage tab. In the External action editor, you can also remove its entry and click Save. The editor lists the bundles it will delete: check that they are only the ones you expect, then confirm.

**16:52**  And after any change, test it the way your users will: open the panel, dialog or tab, compare the numbers with the same query in Core SDP, and check the browser console for errors.

**17:05**  Over time, keep the list tidy. Once a quarter, open the Hub's Manage tab, check that every extension still has an owner and users, and remove the ones you no longer need.

## [17:17] Troubleshooting

**17:17**  Troubleshooting.

**17:19**  Before we build our own, here are the problems people run into most often, and how to fix them.

**17:26**  The upload worked, but nothing changed? Reload your browser. Actions only take effect after a reload.

**17:33**  You can't find a sidebar? It's off by default. Open an item of the right type, open Manage sidebar tabs, switch it on, and click Apply. If it isn't listed, check the entity types and modules in its manifest.

**17:47**  You can't find a button? A button only appears for the item types in its manifest. Try the item's details page, and look under the toolbar's more menu.

**17:59**  The widget isn't in the gallery? Check that you uploaded it with Upload New Action, and reload. Then add it from the widget gallery of the dashboard.

**18:09**  Another extension stopped working right after an upload? The upload probably overwrote it. Restore the backup you took before the upload, and upload again with Upload New Action.

**18:21**  And a panel shows an error? Take a screenshot, or copy the error message, and share it with Claude. A 403 error often means a read-only field, or a missing permission. Re-run the schema step, and Claude fixes the part that failed.

## [18:37] Build your own: the SDP Plugin Generator

**18:37**  Now let's build your own. The SDP Plugin Generator is a free, pre-release Claude Skill from OpenText. You describe the feature in plain English, Claude shows you a plan, waits for your go, and builds a bundle that's ready to upload.

**18:56**  The kit contains more than a hundred proven patterns from real plugins, a design system and the Core SDP icon list, so everything looks native, a builder that validates and packages every bundle, and scripts for your workspace schema, backups and sanitizing.

**19:15**  It's provided as-is, with community support, and it's not covered by OpenText support agreements. Claude access is not included. Generated code is a starting point: review, test and security-validate it before production.

## [19:32] Step 6: Install the skill in Claude

**19:32**  Step six: install the skill in Claude.

**19:37**  Open the OpenText AppDelivery Marketplace, and search for SDP Plugin Generator. The link is in the description. Read the description, the minimum requirements and the notice. Then click Download. You can also download a specific version from the Releases list. You get a small zip file: upload it as it is.

**19:59**  In Claude, open Settings, then Capabilities, and make sure Create and edit files is on. In older layouts, it's called Code execution and file creation.

**20:11**  Then open Plugins, click Add, then Upload plugin. In older layouts, it's Customize, Skills, then Upload a skill. Select the zip file you downloaded.

**20:21**  The skill appears in your list. Make sure its toggle is on.

**20:27**  On a Team or Enterprise plan, an owner may first need to allow skills, and code execution, in the organization settings. If you don't see the upload option, ask your Claude administrator. The Claude Help Center link in the description has the latest steps.

**20:43**  In Claude Code, or through the Claude API, you add the same skill folder to your environment instead. Then, in each new conversation, type /core-sdp-plugin before you ask. Claude's first answer shows the disclaimer and the notice.

## [21:02] Step 7: Capture your workspace schema

**21:02**  Step seven: capture your workspace schema. This is what makes the results trustworthy: every plan is checked against your real entities, fields, phases and modules, including your custom fields.

**21:20**  In the kit you downloaded, open the scripts folder, and open the file core-sdp-introspect.js.txt in a text editor. Select all, and copy.

**21:32**  Sign in to your sandbox workspace, in Chrome or Edge, and open any workspace view, like the backlog.

**21:39**  Press F12, or Option Command J on a Mac, and open the Console tab. The first time you paste, Chrome asks you to type allow pasting, and press Enter.

**21:49**  Paste the script, and press Enter. It prints its progress, and takes one to three minutes. Then a file named core-sdp-schema, followed by your space and workspace ids, downloads automatically.

**22:04**  The script is plain, readable JavaScript. It only reads, and it only talks to your own Core SDP instance. Check that the workspace in the file's header is the one you expected.

**22:17**  Attach that file to your Claude conversation. Before sharing it with anyone else, the kit's sanitize script can remove the host name, user details and custom field names.

**22:28**  If you use Claude in Chrome, Claude's browser extension, it can also run the script for you, in your signed-in sandbox tab, once you've confirmed it's a sandbox. And without a schema, the skill still works, in a clearly labeled demo mode.

## [22:43] Step 8: Ask, review the plan, say go

**22:43**  Step eight: ask for your plugin. Start a new conversation in Claude, and type /core-sdp-plugin. Pick the SDP Plugin Generator skill in the list. Do this at the start of every new conversation. Then attach your schema file.

**23:01**  A good request says five things. Who it's for. Where it appears: which item type, list or details view. What it shows or does. Whether it only reads, or also writes. And, for a button, the dialog size.

**23:15**  For example: for our QA leads, a button on the defects list that exports the selected defects, with their severity, owner and phase, to a CSV file. Read only, in a medium dialog.

**23:30**  Here, we ask for a sidebar on features that lists their child stories, with their phase and story points.

**23:39**  Claude answers with a plan of record. Take a moment on it: it's your control point. It names the schema it was checked against. It previews the manifest. It lists every REST call, and every field it reads or writes. And it flags risks, like a permission the user will need.

**23:57**  Let's read this plan together. At the top, the schema source: here, the live schema of the sandbox workspace, with the date it was captured. Then the plugin type, a sidebar, and the manifest preview: entity type feature, list and details views, side panel mode, in the backlog modules. Then the REST calls: one query that reads the feature, and one that reads its child stories, with the exact fields: name, phase, story points and owner. Nothing is written. And finally, the phases the filter chips will use, taken from your own workflow.

**24:33**  If something isn't in your schema, the plan says so, and suggests an alternative instead of inventing it. Change anything you like. When the plan is right, say go.

**24:45**  Claude generates the code, and runs the builder. The builder checks the package, and reports errors and warnings. You get a zip file, ready to upload, and a short note on how to install and test it.

**24:58**  Look at the validation report. It shows the schema the build was checked against, then the errors and warnings, here zero and zero, then a self-check of the zip itself. If the builder finds a problem, Claude fixes it and builds again, before you ever see the file.

## [25:17] Step 9: Upload, test and iterate

**25:17**  Step nine: upload, test and improve.

**25:22**  Upload the zip exactly as in step two: External action editor, Upload Bundle, Upload New Action, choose the file, OK, and reload. Claude can also do the upload and the test for you through Claude in Chrome, in your sandbox.

**25:40**  Here's the result: the Child Stories sidebar. At the top, the feature, and how many stories are done. Below, filter chips by phase. Then the stories, where each id opens the item.

**25:52**  In the title bar, the version button shows exactly which build you're running, and the other button opens the plugin in a new tab.

**26:02**  The same works for widgets. This defects widget, generated from a short request, groups defects by severity or by priority, and its settings are saved with each dashboard.

**26:14**  Open the widget's menu, choose Configure, and go to the Data tab. It has two settings: group the defects by severity or by priority, and whether to include deferred defects. Each team can tune its own copy of the dashboard.

**26:30**  To improve it, ask for a change the way you'd ask a colleague. Add the owner of each story. Highlight the blocked items. Add an export button. Claude updates the plan, rebuilds, and the build number goes up. Then upload it with Update Existing Action, selecting your own action.

**26:50**  If something fails after the upload, take a screenshot, or copy the error message, and share it with Claude. The most common cause is a gap in the schema: re-run the schema step, and Claude fixes the part that failed.

**27:05**  And when you're happy with a plugin in the sandbox, follow your usual review: a code and security review, an owner, and a short note for your users on where to find it. Then upload it to the shared space your teams use.

## [27:19] Example 2: a dashboard widget

**27:19**  Let's run the whole cycle once more, this time for a dashboard widget.

**27:24**  The request: for our QA team, a dashboard widget that counts open defects, grouped by severity or by priority, with an option to include deferred defects. Read only.

**27:36**  The plan confirms a widget mode in the manifest, the defect fields it reads, from your schema, and two settings for the Data tab. It writes nothing. We say go, and the builder reports zero errors and zero warnings.

**27:52**  We upload the zip with Upload New Action, and reload. On the dashboard, we add the widget from the gallery, open its menu, choose Configure, and set the Data tab: severity, and no deferred defects.

**28:07**  Finally, we compare the counts with the same filter in the defects list. They match, so the widget is ready for review.

## [28:16] Built into every plugin

**28:16**  Every generated plugin comes with the same baseline. A title bar with its name, its version, and a button to open it in a new tab. A build number that increases with every build. And a light theme that matches Core SDP.

**28:33**  On the security side, the builder blocks inline event handlers, unsafe messages between windows, and unescaped HTML. The plugin checks that it's talking to its own Core SDP origin. And every control has an accessible name, with a visible keyboard focus.

**28:53**  Before production, test like your users: an item with no data, switching between items, and, for plugins that write, throw-away items only. Try an item whose name contains HTML, to make sure it shows as plain text. And have the code reviewed, like any code you deploy.

## [29:13] Frequently asked questions

**29:13**  Let's finish with the questions we hear most often.

**29:18**  Do I need to be a developer? To ask for an extension, no. But you need one technical person to capture the schema once, and to review the code, including security, before production.

**29:30**  Are the examples and the skill supported? The examples are not officially supported, and they're pre-release software. The skill is free and pre-release, provided as-is with community support, and it isn't covered by an OpenText support agreement.

**29:47**  Does my data leave Core SDP when I run the schema script? The script runs in your browser and only calls your own instance. You decide whether to share the schema file with Claude, and you can sanitize it first.

**30:02**  Can an extension change data? Sidebars and buttons can, through the REST API, always with the user's own permissions. Widgets read data. And the plan lists exactly what will be read and written.

**30:16**  What about Core SDP upgrades? Retest your extensions in your sandbox after an upgrade, and re-run the schema step. The skill warns you when your schema is more than sixty days old.

**30:29**  Will users see a new extension right away? After a browser refresh. Buttons appear where their manifest says, widgets in the widget gallery, and sidebars once each user turns them on.

**30:43**  Can we change the generated code ourselves? Absolutely. It's plain HTML, JavaScript and CSS in a zip. It's your code: review it, adapt it, and own it.

**30:56**  Can an extension call services outside Core SDP? It can, but make it a deliberate, reviewed choice. The builder warns whenever a plugin calls an outside address, so your reviewer can decide.

**31:10**  Which Core SDP versions does the kit support? Core SDP 26.1 and later. It was verified live on version 26.4, where plugins were built, uploaded and tested.

**31:25**  Who can install extensions? Only a space administrator, with the External action editor or the Extensibility Hub. The administrator then activates each extension for all workspaces, or only for the ones they choose.

**31:41**  Can the skill build dashboard widgets? Yes. The current kit builds sidebars, toolbar buttons, new-tab tools, and scripted dashboard widgets, like the defects widget you saw.

**32:17**  Where do I get help? For Core SDP itself, the online help and your usual support channel. For the skill, the OpenText Community. And for Claude, the Claude Help Center.

**31:53**  Can we use the examples as templates? Yes. The external panel template example is an empty plugin skeleton, and every example comes with its source code.

**32:05**  Is the Extensibility Hub required? No. The External action editor does everything. The Hub just makes installing, replacing and removing extensions easier.

## [32:30] Recap and resources

**32:30**  Let's recap. One framework, External Actions, gives you four ways to extend Core SDP: sidebars, buttons, widgets and new-tab tools.

**32:42**  Here's your checklist. One: download the examples. Two: upload with Upload New Action, and reload. Three: turn the extension on. Four: install the Extensibility Hub. Five: update and remove with care. Six: install the skill in Claude. Seven: capture your schema. Eight: ask, review the plan, and say go. And nine: upload, test, and iterate.

**33:08**  In short: one framework, four places to extend. Extensions run with each user's own permissions. Each is a zip, installed in the editor. And you can generate them, just by asking. Always review, and test in a sandbox first.

**33:25**  All the links are in the description: the examples repository, the SDP Plugin Generator on the Marketplace, and the Claude Help Center. Start small: pick one feature your team has been asking for, and just ask. Thanks for watching, and happy building.
