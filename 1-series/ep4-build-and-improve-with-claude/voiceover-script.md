# Extend Core SDP, episode 4 of 4: Build and improve extensions with Claude

Voice-over script (synthetic narrator). Duration 5:27.

## [0:00] Welcome

**0:00**  One request in Claude. One plan to check. And this sidebar, running in Core SDP. Let's build it, step by step.

**0:10**  In this episode, you'll create your own Core SDP extension with Claude, step by step. Then you'll improve extensions that already exist, whether they come from the examples repository, or from Claude.

**0:24**  Before you start, you need three things: the SDP Plugin Generator skill in Claude, your workspace schema file, and a sandbox workspace. Episode three shows how to set them up, in about five minutes.

## [0:40] Step 1: Ask

**0:40**  Step one: ask. Start a new conversation in Claude, and type /core-sdp-plugin. That's the SDP Plugin Generator skill: pick it in the list. Do this at the start of every new conversation: it tells Claude to use the generator.

**0:59**  Then attach your schema file, and describe what you need. A good request says five things. Who it's for. Where it appears: which item type, list or details view. What it shows or does. Whether it only reads, or also writes. And, for a button, the dialog size.

**1:16**  Here's ours: for our product owners, a sidebar on features that lists their child stories, with their phase and story points. Read only. And no dialog size: it's a sidebar.

## [1:29] Step 2: Review the plan, say go

**1:29**  Step two: review the plan, say go.

**1:32**  Claude answers with a plan of record. It's your control point. It names the schema it was checked against: here, the sample schema from the kit, because this demo has no real workspace. It previews the manifest, lists every REST call and every field it reads or writes, and flags risks, like a permission the user will need.

**1:54**  If something isn't in your schema, the plan says so, and suggests an alternative instead of inventing it. Change anything you like. When the plan is right, just say go.

## [2:05] Step 3: Build

**2:05**  Step three: build.

**2:07**  Claude writes the code, and runs the builder, which checks the package. You get a zip file, and a validation report: here, zero errors and zero warnings. If the builder finds a problem, Claude fixes it, and builds again, before you ever see the file.

## [2:28] Step 4: Upload and test

**2:28**  Step four: upload. As a space administrator, open Settings, Management, External action editor. Click Upload Bundle, set the purpose to Upload New Action, choose the zip, and click OK. Then reload your browser.

**2:44**  Turn it on: open a feature, click Manage sidebar tabs, switch on Child Stories, and click Apply. Here's the result: the feature, how many stories are done, filter chips by phase, and the stories, where each id opens the item.

**3:01**  Now test it with a few user scenarios: open an item with no data, switch between items, and compare the numbers with the same query in Core SDP.

## [3:13] Step 5: Improve any extension

**3:13**  Step five: improve any extension.

**3:16**  To improve it, ask for a change, the way you'd ask a colleague. Add the owner of each story. Highlight the blocked items. Claude updates the plan, waits for your go, and rebuilds it, with a higher build number.

**3:31**  The same works for any extension: one from the examples repository, or one a colleague built. In the Hub's Manage tab, choose Download, to get its zip. Start a new Claude conversation with /core-sdp-plugin, attach the zip and your schema, and describe the change, or the bug. For example: add the release of each item to the Work Items panel.

**3:55**  Claude reads the existing code, shows a plan of exactly what will change, and waits for your go. Then it builds the new version.

**4:05**  To ship any new version, open the Hub's Manage tab, and choose Replace on that extension. Pick the new zip, then reload your browser, and test again.

## [4:15] Troubleshoot and ship

**4:15**  Step six: troubleshoot and ship.

**4:18**  If something fails, take a screenshot of what you see, or copy the error message, and share it with Claude. The most common cause is a gap in the schema: capture it again, and Claude fixes the part that failed.

**4:32**  When you're happy with it in the sandbox, follow your usual review: a code and security review, an owner, and a short note for your users. Then upload it to the space your teams use.

## [4:45] Series wrap-up

**4:45**  That's the series. Extensions add the features your teams ask for. The Extensibility Hub installs and manages them. And with the SDP Plugin Generator, you build them by describing what you need, with a quick review before they ship.

**5:02**  All the links are in the description. Pick one feature your team has been asking for, and make it happen. Thanks for watching, and happy building.
