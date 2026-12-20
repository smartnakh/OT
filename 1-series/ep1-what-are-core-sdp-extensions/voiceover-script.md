# Extend Core SDP, episode 1 of 4: What are Core SDP extensions?

Voice-over script (synthetic narrator). Duration 6:01.

## [0:00] Welcome

**0:00**  This panel isn't built into Core SDP. It's an extension: a feature added on top, without waiting for a release. Here's how extensions work, and what you can build.

**0:13**  Welcome to this four-part series on extending OpenText Core Software Delivery Platform. Each episode stands on its own, and takes about six minutes.

**0:24**  This first one covers how extensions work, and the four types you can build. Already familiar with them? Jump to episode two, and install your first extension with the Extensibility Hub.

## [0:37] Why extend Core SDP

**0:37**  Part one: why extend Core SDP.

**0:40**  Every team has its own process, and its own wish list. A readiness check that follows your definition of done. A panel with exactly the fields your auditors look at. An export in the format your finance team expects.

**0:56**  Some needs are so specific to your team that they will never be part of an out-of-the-box product. Extensions close that gap: you add your own features on top of Core SDP, without changing the product, and without waiting for a release.

**1:12**  And they work within your security model. Extensions sit right where people work, and run with each user's own session and permissions: they can do everything that user can do, and never more. That's why every extension gets a review before it's installed. And they're yours: you decide what they do, who reviews them, and where they're enabled.

## [1:33] How extensions work

**1:33**  Part two: how extensions work.

**1:36**  All extensions use one framework, called External Actions. When a user opens a panel or clicks a button, Core SDP loads your web page, and passes the context in its address: the shared space, the workspace, the item type, and the selected items.

**1:53**  Your page then calls the Core SDP REST API, with the user's own session, to read or update data. And it can ask Core SDP to refresh the item, or the list, so users see the change right away.

**2:09**  Where an extension appears is described in one small file, the manifest. Here's a real one. Name, title and icon identify it. Entity type and views say which items it applies to: here, features, in the list and details views. The mode block makes it a side panel in the backlog. And the URL says which page to open, with which context.

**2:32**  Change one setting, and you get another type. Mode widget makes a dashboard tile. No mode, and a dialog size, makes a toolbar button. No mode and no dialog opens a new tab.

**2:49**  The page and its manifest travel together in a zip file, called a bundle. Core SDP hosts it for you, so there's no server to deploy.

**3:01**  One more point. Only a space administrator can upload extensions. Each one is imported once, at the level of the shared space, and the administrator then activates it for all workspaces, or only for the ones they choose. That's why every first upload belongs in a sandbox.

## [3:19] The four extension types

**3:19**  Part three: the four extension types.

**3:22**  Now, the four types, with real examples from the public examples repository.

**3:30**  Sidebar plugins add a panel beside the selected item. Release Overview charts a release's defects and test results. The Defect SLA and Age Tracker shows how old each defect is, and flags every SLA breach, right beside the defect list.

**3:48**  And the release timeline puts sprints, milestones and scope counts in the same panel: a rich model when you start your own.

**3:59**  External Action buttons sit in the toolbar of a list or a details page, and act on one item or on the whole selection: a readiness check, an export, a bulk update. When a button writes data, it shows a preview, asks for confirmation, and reports what changed.

**4:18**  Dashboard widgets give the team a shared overview. This one analyzes the backlog by priority, and each row drills down to the matching items. The dashboard owner picks the data in the widget's settings.

**4:32**  And new-tab plugins are complete web pages in their own browser tab: ideal for boards, importers, or views across several workspaces.

**4:44**  Across a company, it looks like this. A QA lead asks for related defects beside each story. A PMO asks for a portfolio export. A release manager asks for a readiness gate. Different needs, each met by its own extension.

**5:01**  Where to start? With a read-only sidebar. It's low risk, useful from day one, and it teaches your team the whole cycle: request, review, upload and test.

## [5:13] Recap and next episode

**5:13**  To recap: one framework, External Actions. Four types: sidebars, buttons, widgets and new-tab tools. Each one is a web page and a manifest, in a bundle that Core SDP hosts for you.

**5:29**  In episode two, you'll install the Extensibility Hub, and from there, install and manage ready-made extensions in a few clicks. Then, in episodes three and four, you'll build your own with Claude, just by describing them. All the links are in the description.
