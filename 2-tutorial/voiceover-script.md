# Core SDP Extensibility, step by step: voice-over script

Single narrator (synthetic voice). Timestamps match the final video (34:50).

## [0:01] Introduction

**0:01**  Welcome. In this tutorial, you'll learn how to extend OpenText Core Software Delivery Platform with features of your own: in the sidebar, in the toolbar, on the dashboard, and in a full browser tab.

**0:15**  We'll start with how extensions work. Then, step by step, you'll download ready-made examples, upload them, turn them on, and manage them with the Extensibility Hub.

**0:26**  In the second half, you'll build your own extension with the SDP Plugin Generator, a Claude Skill, just by describing what you need in plain English.

**0:36**  Every procedure in this video is shown click by click, and you'll find all the steps and links in the video description. Use the chapters to jump to the part you need.

**0:47**  Here's what you need. Core SDP 26.1 or later. Access to Settings, Management, to upload extensions; that's usually a space administrator. A sandbox workspace for your first tests. And, for the second half, a Claude environment with Skills: a Claude Team or Enterprise plan with Skills enabled, Claude Code, or the Claude API.

## [1:16] Why extend Core SDP

**1:16**  Every team has its own process, and its own wish list. A readiness check that follows your definition of done. A panel that shows exactly the fields your auditors look at. An export in the format your finance team expects.

**1:32**  Core SDP's roadmap serves thousands of customers, so needs this specific may never reach the top of the list. Extensions close that gap. You add your own features on top of Core SDP, without changing the product, and without waiting for a release.

**1:51**  Three principles keep this safe. Extensions live in context, right where people work. They run with each user's own session and permissions, so they can't show or change anything that user couldn't already see or change. And they're yours: you decide what they do, who reviews them, and where they're installed.

## [2:16] How extensions work

**2:16**  All extensions use one framework, called External Actions. When a user opens a sidebar or clicks a button, Core SDP loads your web page from the bundle you uploaded.

**2:28**  It passes the context in the page address: the shared space, the workspace, the item type, and the ids of the selected items. Your page then calls the Core SDP REST API, with the user's own session, to read or update data. And it can ask Core SDP to refresh the item, or the list.

**2:50**  Where an extension appears is described in one small file, the manifest. Here's a real one. Name and title identify the extension. The icon comes from the Core SDP icon set. Entity type and views say which items it applies to: here, features, in the list and details views.

**3:10**  Single entity means one item at a time. The mode block makes it a side panel, in the backlog modules. And the URL tells Core SDP which page to open, and which context to pass.

**3:24**  Change the mode to widget, and it becomes a dashboard tile. Remove the mode and set a dialog size, small, medium or large, and it becomes a toolbar button that opens a dialog. Remove the dialog too, and it opens in a new tab.

**3:41**  Here are the three variants side by side. For a widget, the mode name is widget. For a toolbar button, there's no mode, and the dialog is small, medium or large. For a new-tab tool, there's no mode and no dialog. Everything else stays the same: name, title, icon, entity types, views and URL.

**4:03**  The page and its manifest travel together in a ZIP file, called a bundle. Core SDP hosts it for you, so there's no server to deploy. One bundle can even hold several actions that share the same files.

**4:17**  Inside the bundle, you'll usually find an index.html page, its scripts and styles, and the manifest file, called action-configuration.json. Generated bundles also carry a small version file, with the build number.

**4:35**  One important point: extensions are imported once, for the whole shared space, and the space administrator activates each one for all workspaces, or only for the ones they choose. That's why we'll always start in a sandbox, and keep the list tidy.

**4:52**  Let's look at the URL more closely, because it's how your page gets its context. The bundle URL token points to the root of your uploaded bundle. Shared space and workspace say where the user is. Entity type and entity ids say what's selected. And octane URL gives the address of the Core SDP server, so your page can call the REST API on the same origin.

**5:17**  Your page can also talk back to Core SDP with a small set of events. The most useful ones ask Core SDP to refresh the current item, or the whole list, after your extension has changed something. That way, users see the change right away.

**5:34**  And to look native, an extension can use Core SDP's own stylesheet and icons. The SDP Plugin Generator does that for you, with a light theme that matches the product.

## [5:52] The four extension types

**5:52**  Let's look at the four types, with real examples from the public examples repository.

**5:59**  Sidebar plugins add a panel beside the selected item. The Work Items plugin lists the defects and stories of the selected feature; click an id, and the item opens. The WSJF plugin shows a feature's weighted shortest job first data, and lets you update the job size from the panel.

**6:19**  And the details example shows every piece of context a plugin receives, and every event it can send. It's the best reference when you start your own. Good sidebars answer one question, follow the selection, and show a friendly empty state.

**6:36**  External Action buttons appear in the toolbar of a list or a details page, and act on one item or on the whole selection. Think of a readiness check before sprint planning, an export of the selected items, a push to your pipeline, a bulk update, or a first draft of release notes.

**6:56**  When a button writes data, make it safe: show a preview, ask for confirmation, and report what changed. And remember that a button only appears for the item types in its manifest. A button scoped to stories shows on a story's details page, sometimes under the toolbar's more menu.

**7:16**  Dashboard widgets give the team a shared overview. The widget example analyzes the backlog by priority, and each row drills down to the matching items. Its Data tab lets the dashboard owner pick the item type and build a filter, with the filter dialog people already know. Widgets read data, and their settings are saved with each dashboard.

**7:40**  New-tab plugins are complete web pages, in their own browser tab: ideal for boards, importers, planning views, or anything that compares several workspaces. They still receive the context they need, like the workspace and the selected items.

**7:57**  Which one should you start with? A read-only sidebar. It's low risk, useful from day one, and it teaches your team the whole cycle: request, review, upload and test. Then move on to widgets, and to buttons that write, once your review routine is in place.

**8:15**  Here are a few ideas we see often. For sidebars: related defects beside each story, an audit view of a feature's key fields, or the test coverage of a requirement. For buttons: an export, a readiness gate, or a bulk update. For widgets: open defects by severity, stories by phase for each team, or features at risk in the current release. And for new-tab tools: an importer, or a portfolio board across workspaces.

**8:43**  Across a company, it looks like this. A QA lead asks for related defects beside each story. A PMO asks for a portfolio export. A release manager asks for a readiness gate. And an administrator asks for a tool to review API access keys. Four different features, each built for its own workspace.

## [9:10] Before you install

**9:10**  Before you install anything, take one minute for this checklist.

**9:14**  First, use a sandbox. Because extensions are shared by the whole space, do every first upload, and every change, in a sandbox space or workspace.

**9:25**  Second, check your access. Only a space administrator can upload extensions, in Settings, Management, External action editor. If you don't see it, ask your space administrator.

**9:39**  Third, take a backup of what's installed. Open the External action editor, and click Download Actions, to save the current list of actions. If you use the SDP Plugin Generator kit, its read-only backup script also saves the shared bundle, in one file.

**9:58**  And fourth, give every extension an owner, who knows what it does and who uses it. The kit notes that a shared space holds up to sixty External Actions, so remove the experiments you no longer need.

## [10:17] Step 1: Download the examples

**10:17**  Step one: download the examples.

**10:20**  Open the External Actions examples repository on GitHub. The link is in the description.

**10:28**  Click the green Code button, then Download ZIP. Unzip the file on your computer.

**10:35**  You'll find one folder per example: feature_work_items, external_panel_wsjf, external-details, external_panel_template, and external_action_widget.

**10:46**  In each example, the dist folder contains the bundle, ready to upload. The sidebar examples also include a JSON file with the action definition. The widget's ZIP already includes its definition.

**11:03**  Please note: these examples are provided by OpenText as pre-release software, and they are not officially supported. By downloading them, you agree to the Marketplace Terms of Service, and to the OpenText EULA, and or the Cloud General Terms and Conditions, as applicable.

## [11:27] Step 2: Upload an extension

**11:27**  Step two: upload an extension, with the External action editor. We'll start with the widget, because its bundle already contains everything.

**11:36**  In Core SDP, open Settings, then Management, then External action editor. The toolbar has four buttons: Save, Load Demo, Upload Bundle, and Download Actions.

**11:49**  Click Upload Bundle. If a privacy notice appears, click Accept.

**11:54**  Now, the most important click of this tutorial. Set the Upload Purpose to Upload New Action. The dialog may suggest updating the existing Common action. Don't keep that: Common is shared by every action in the space, and you'd overwrite it.

**12:11**  Choose the file external_action_widget.zip, from the widget's dist folder, and click OK.

**12:18**  Core SDP confirms that the actions were updated, and asks you to reload. Reload your browser: new and updated actions only appear after a reload.

**12:31**  For a sidebar example, the repository adds one step. Upload the example's ZIP from its dist folder in the same way. Then add the contents of its JSON file as the action's definition in the editor, and click Save. Then reload your browser.

**12:50**  So, the whole upload in one breath: Settings, Management, External action editor. Upload Bundle. Upload New Action. Choose the ZIP. OK. Reload. That's the routine you'll use for every new extension, including the ones you build yourself.

## [13:15] Step 3: Turn it on and use it

**13:15**  Step three: find your extension, and turn it on.

**13:19**  Dashboard widgets are added from the widget gallery. Open a dashboard, and click Add widget. In the Widget Gallery, open My Organization: that's where your uploaded widgets are. Select yours, and click Add to dashboard.

**13:34**  Then open the widget's menu, the three dots in its corner, and choose Configure. Go to the Data tab. Pick the item type and the filter by type; use Configure Filter if you need more conditions. Click Save. Then check the numbers against the same query in a list view.

**13:53**  Sidebar plugins are off by default, for each user. Open an item of the right type: for the Work Items plugin, a feature in the backlog.

**14:03**  At the top right of the backlog, click the panel settings icon: Manage sidebar tabs. Switch your plugin on, and click Apply. Not the close button: that discards your change.

**14:15**  The new tab appears in the right rail. Select another feature, and the panel follows the selection.

**14:22**  Try the other examples the same way. In the WSJF panel, change a feature's job size, click Update, and the grid refreshes. And the Custom Preview example lists every value your plugin receives in its address, and lets you send each event, so you can see exactly what happens.

**14:43**  External Action buttons appear in the toolbar of the views listed in their manifest. If you don't see one, open an item's details page, and look under the toolbar's more menu.

**14:54**  When you roll out a sidebar, tell your users where to turn it on. Each person does it once.

## [15:07] Step 4: The Extensibility Hub

**15:07**  Step four: install the Extensibility Hub. The Hub is itself an extension, and it's the easiest way to manage all the others.

**15:16**  Download the Extensibility Hub bundle from the same examples repository.

**15:22**  Upload it exactly like the widget: Settings, Management, External action editor. Upload Bundle. Set the purpose to Upload New Action. Choose the Hub's ZIP file, click OK, and reload your browser.

**15:38**  To open the Hub, go to Settings, then Spaces, then the API Access tab. In the toolbar, click the Extensibility Hub button.

**15:48**  The Actions Manager tab lists every extension installed in the shared space. From here, you can edit an extension and the workspaces it's active in, replace its bundle with a new one, or delete it.

**16:02**  The Public tab lists the examples from the repository. Open an example's details, and click Install. Choose its workspaces, click Install, and accept the terms of use: the Hub adds the example for you. Then reload your browser, and turn it on as we just saw.

**16:21**  A good routine: install an example from the Public tab in your sandbox, try it, read its source, and decide what your own version should do differently.

## [16:37] Step 5: Update and remove

**16:37**  Step five: update and remove extensions.

**16:41**  To ship a new version, use the Hub: in Actions Manager, choose Replace on your extension. Or, in the External action editor, click Upload Bundle, set the purpose to Update Existing Action, and select your own action, never Common. Choose the new ZIP, click OK, and reload. The existing entry is updated, without a duplicate.

**17:05**  To remove an extension, delete it in the Hub's Actions Manager. In the External action editor, you can also remove its entry and click Save. The editor lists the bundles it will delete: check that they are only the ones you expect, then confirm.

**17:23**  And after any change, test it the way your users will: open the panel, dialog or tab, compare the numbers with the same query in Core SDP, and check the browser console for errors.

**17:36**  Over time, keep the list tidy. Once a quarter, open Actions Manager, check that every extension still has an owner and users, and remove the ones you no longer need.

## [17:54] Troubleshooting

**17:54**  Before we build our own, here are the problems people run into most often, and how to fix them.

**18:00**  The upload worked, but nothing changed? Reload your browser. Actions only take effect after a reload.

**18:07**  You can't find a sidebar? It's off by default. Open an item of the right type, open Manage sidebar tabs, switch it on, and click Apply. If it isn't listed, check the entity types and modules in its manifest.

**18:22**  You can't find a button? A button only appears for the item types in its manifest. Try the item's details page, and look under the toolbar's more menu.

**18:34**  The widget isn't in the gallery? Check that you uploaded it with Upload New Action, and reload. Then add it from the widget gallery of the dashboard.

**18:44**  Another extension stopped working right after an upload? The upload probably targeted Common. Restore the backup you took before the upload, and upload again with Upload New Action.

**18:56**  And a panel shows an error? Open the browser console and the network tab. A 403 error often means the plugin tried to write a field that's read-only, or that the user lacks a permission. The response's description tells you which.

## [19:18] Build your own: the SDP Plugin Generator

**19:18**  Now let's build your own. The SDP Plugin Generator is a free, pre-release Claude Skill from OpenText. You describe the feature in plain English, Claude shows you a plan, waits for your go, and builds a bundle that's ready to upload.

**19:35**  The kit contains more than a hundred proven patterns from real plugins, a design system and the Core SDP icon list, so everything looks native, a builder that validates and packages every bundle, and scripts for your workspace schema, backups and sanitizing.

**19:54**  It's provided as-is, with community support, and it's not covered by OpenText support agreements. Claude access is not included. Generated code is a starting point: review, test and security-validate it before production.

## [20:16] Step 6: Install the skill in Claude

**20:16**  Step six: install the skill in Claude.

**20:19**  Open the OpenText AppDelivery Marketplace, and search for SDP Plugin Generator. The link is in the description. Read the description, the minimum requirements and the notice. Then click Download. You can also download a specific version from the Releases list. You get a small ZIP file: keep it as it is.

**20:42**  In Claude, open Settings, then Capabilities, and make sure Code execution and file creation is on. In the newer settings layout, it's called Create and edit files.

**20:54**  Then go to Customize, then Skills. Click the plus button, then Create skill, then Upload a skill. Select the ZIP file you downloaded.

**21:04**  The skill appears in your list. Make sure its toggle is on.

**21:10**  On a Team or Enterprise plan, an owner may first need to allow skills, and code execution, in the organization settings. If you don't see the upload option, ask your Claude administrator. The Claude Help Center link in the description has the latest steps.

**21:26**  In Claude Code, or through the Claude API, you add the same skill folder to your environment instead. Then, in each new conversation, type /core-sdp-plugin before you ask. Claude's first answer shows the disclaimer and the notice.

## [21:49] Step 7: Capture your workspace schema

**21:49**  Step seven: capture your workspace schema. This is what makes the results trustworthy: every plan is checked against your real entities, fields, phases and modules, including your custom fields.

**22:04**  In the kit you downloaded, open the scripts folder, and open the file core-sdp-introspect.js.txt in a text editor. Select all, and copy.

**22:17**  Sign in to your sandbox workspace, in Chrome or Edge, and open any workspace view, like the backlog.

**22:24**  Press F12, and open the Console tab. The first time you paste in the console, Chrome asks you to type allow pasting, and press Enter.

**22:34**  Paste the script, and press Enter. It prints its progress, and takes one to three minutes. Then a file named core-sdp-schema, followed by your space and workspace ids, downloads automatically.

**22:49**  The script is plain, readable JavaScript. It only reads, and it only talks to your own Core SDP instance. Check that the workspace in the file's header is the one you expected.

**23:02**  Attach that file to your Claude conversation. Before sharing it with anyone else, the kit's sanitize script can remove the host name, user details and custom field names.

**23:13**  If you use Claude in Chrome, Claude can also run the script for you, in your signed-in sandbox tab, once you've confirmed it's a sandbox. And without a schema, the skill still works, in a clearly labeled demo mode.

## [23:33] Step 8: Ask, review the plan, say go

**23:33**  Step eight: ask for your plugin. Start a new conversation in Claude, and type /core-sdp-plugin. Pick the SDP Plugin Generator skill in the list. Do this at the start of every new conversation. Then attach your schema file.

**23:50**  A good request says five things. Who it's for. Where it appears: which item type, list or details view. What it shows or does. Whether it only reads, or also writes. And, for a button, the dialog size.

**24:04**  For example: for our QA leads, a button on the defects list that exports the selected defects, with their severity, owner and phase, to a CSV file. Read only, in a medium dialog.

**24:19**  Here, we ask for a sidebar on features that lists their child stories, with their phase and story points.

**24:27**  Claude answers with a plan of record. Take a moment on it: it's your control point. It names the schema it was checked against. It previews the manifest. It lists every REST call, and every field it reads or writes. And it flags risks, like a permission the user will need.

**24:45**  Let's read this plan together. At the top, the schema source: here, the live schema of the sandbox workspace, with the date it was captured. Then the plugin type, a sidebar, and the manifest preview: entity type feature, list and details views, side panel mode, in the backlog modules. Then the REST calls: one query that reads the feature, and one that reads its child stories, with the exact fields: name, phase, story points and owner. Nothing is written. And finally, the phases the filter chips will use, taken from your own workflow.

**25:22**  If something isn't in your schema, the plan says so, and suggests an alternative instead of inventing it. Change anything you like. When the plan is right, say go.

**25:34**  Claude generates the code, and runs the builder. The builder checks the package, and reports errors and warnings. You get a ZIP file, ready to upload, and a short note on how to install and test it.

**25:47**  Look at the validation report. It shows the schema the build was checked against, then the errors and warnings, here zero and zero, then a self-check of the ZIP itself. If the builder finds a problem, Claude fixes it and builds again, before you ever see the file.

## [26:11] Step 9: Upload, test and iterate

**26:11**  Step nine: upload, test and improve.

**26:15**  Upload the ZIP exactly as in step two: External action editor, Upload Bundle, Upload New Action, choose the file, OK, and reload. Claude can also do the upload and the test for you through Claude in Chrome, in your sandbox.

**26:33**  Here's the result: the Child Stories sidebar. At the top, the feature, and how many stories are done. Below, filter chips by phase. Then the stories, where each id opens the item.

**26:45**  In the title bar, the version button shows exactly which build you're running, and the other button opens the plugin in a new tab.

**26:55**  The same works for widgets. This defects widget, generated from a short request, groups defects by severity or by priority, and its settings are saved with each dashboard.

**27:07**  Open the widget's menu, choose Configure, and go to the Data tab. It has two settings: group the defects by severity or by priority, and whether to include deferred defects. Each team can tune its own copy of the dashboard.

**27:23**  To improve it, ask for a change the way you'd ask a colleague. Add the owner of each story. Highlight the blocked items. Add an export button. Claude updates the plan, rebuilds, and the build number goes up. Then upload it with Update Existing Action, selecting your own action.

**27:43**  If something fails after the upload, open the browser console and the network tab, and share what you see with Claude. The most common cause is a gap in the schema: re-run the schema step, and Claude fixes the part that failed.

**27:58**  And when you're happy with a plugin in the sandbox, follow your usual review: a code and security review, an owner, and a short note for your users on where to find it. Then upload it to the shared space your teams use.

## [28:17] Example 2: a dashboard widget

**28:17**  Let's run the whole cycle once more, this time for a dashboard widget.

**28:22**  The request: for our QA team, a dashboard widget that counts open defects, grouped by severity or by priority, with an option to include deferred defects. Read only.

**28:34**  The plan confirms a widget mode in the manifest, the defect fields it reads, from your schema, and two settings for the Data tab. It writes nothing. We say go, and the builder reports zero errors and zero warnings.

**28:50**  We upload the ZIP with Upload New Action, and reload. On the dashboard, we add the widget from the gallery, open its menu, choose Configure, and set the Data tab: severity, and no deferred defects.

**29:05**  Finally, we compare the counts with the same filter in the defects list. They match, so the widget is ready for review.

## [29:19] Built into every plugin

**29:19**  Every generated plugin comes with the same baseline. A title bar with its name, its version, and a button to open it in a new tab. A build number that increases with every build. And a light theme that matches Core SDP.

**29:35**  On the security side, the builder blocks inline event handlers, unsafe messages between windows, and unescaped HTML. The plugin checks that it's talking to its own Core SDP origin. And every control has an accessible name, with a visible keyboard focus.

**29:55**  Before production, test like your users: an item with no data, switching between items, and, for plugins that write, throw-away items only. Try an item whose name contains HTML, to make sure it shows as plain text. And have the code reviewed, like any code you deploy.

## [30:15] Frequently asked questions

**30:15**  Let's finish with the questions we hear most often.

**30:20**  Do I need to be a developer? To ask for an extension, no. But you need one technical person to capture the schema once, and to review the code, including security, before production.

**30:32**  Are the examples and the skill supported? The examples are not officially supported, and they're pre-release software. The skill is free and pre-release, provided as-is with community support, and it isn't covered by an OpenText support agreement.

**30:49**  Does my data leave Core SDP when I run the schema script? The script runs in your browser and only calls your own instance. You decide whether to share the schema file with Claude, and you can sanitize it first.

**31:04**  Can an extension change data? Sidebars and buttons can, through the REST API, always with the user's own permissions. Widgets read data. And the plan lists exactly what will be read and written.

**31:18**  What about Core SDP upgrades? Retest your extensions in your sandbox after an upgrade, and re-run the schema step. The skill warns you when your schema is more than sixty days old.

**31:31**  Will users see a new extension right away? After a browser refresh. Buttons appear where their manifest says, widgets in the widget gallery, and sidebars once each user turns them on.

**31:45**  Can we change the generated code ourselves? Absolutely. It's plain HTML, JavaScript and CSS in a ZIP. It's your code: review it, adapt it, and own it.

**31:58**  Can an extension call services outside Core SDP? It can, but make it a deliberate, reviewed choice. The builder warns whenever a plugin calls an outside address, so your reviewer can decide.

**32:12**  Which Core SDP versions does the kit support? Core SDP 26.1 and later. It was verified live on version 26.4, where plugins were built, uploaded and tested.

**32:27**  Who can install extensions? Only a space administrator, with the External action editor or the Extensibility Hub. The administrator then activates each extension for all workspaces, or only for the ones they choose.

**32:43**  Can the skill build dashboard widgets? Yes. The current kit builds sidebars, toolbar buttons, new-tab tools, and scripted dashboard widgets, like the defects widget you saw.

**33:19**  Where do I get help? For Core SDP itself, the online help and your usual support channel. For the skill, the OpenText Community. And for Claude, the Claude Help Center.

**32:55**  Can we use the examples as templates? Yes. The external panel template example is an empty plugin skeleton, and every example comes with its source code.

**33:07**  Is the Extensibility Hub required? No. The External action editor does everything. The Hub just makes installing, replacing and removing extensions easier.

## [33:32] Recap and resources

**33:32**  Let's recap. One framework, External Actions, gives you four ways to extend Core SDP: sidebars, buttons, widgets and new-tab tools.

**33:44**  Here's your checklist. One: download the examples. Two: upload with Upload New Action, and reload. Three: turn the extension on. Four: install the Extensibility Hub. Five: update and remove with care. Six: install the skill in Claude. Seven: capture your schema. Eight: ask, review the plan, and say go. And nine: upload, test, and iterate.

**34:10**  Start with the examples, upload them with Upload New Action, reload, and turn them on. Manage everything with the Extensibility Hub. And when you're ready, describe your own feature to the SDP Plugin Generator, review the plan, and say go.

**34:27**  All the links are in the description: the examples repository, the SDP Plugin Generator on the Marketplace, and the Claude Help Center. Start small: pick one feature your team has been asking for, and just ask. Thanks for watching, and happy building.
