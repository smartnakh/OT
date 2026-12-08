# Voice-over script: Extending Core SDP: External Actions, sidebar plugins and dashboard widgets (6:41)

The text spoken in the film, with the time each line starts. The voice is synthetic (Kokoro, voice `af_heart`). To use a human narrator, record these lines at these times and replace the audio track; the captions file uses the same timings.

| Start | Chapter | Voice-over |
|---|---|---|
| 0:01 | Introduction | Welcome. In this lesson, you'll learn how to extend OpenText Core Software Delivery Platform with features of your own. |
| 0:09 | Introduction | Every team has its own process, and its own wish list. |
| 0:13 | Introduction | A panel that shows related defects. A button that pushes a story to your pipeline. A board that tracks sprint velocity. |
| 0:20 | Introduction | Core SDP lets you add exactly these features, without waiting for a product release. |
| 0:27 | Introduction | In the next few minutes, you'll learn the places where you can extend Core SDP, when to use each one, how an extension is packaged and installed, how to get started with ready-made examples, and how to build your own, just by asking. |
| 0:43 | One framework: External Actions | All of these extensions use one framework, called External Actions. |
| 0:47 | One framework: External Actions | An extension is a small web page. Core SDP hosts it, and shows it in the right place: beside an item, behind a toolbar button, on a dashboard, or in its own tab. |
| 0:58 | One framework: External Actions | It runs inside Core SDP, with the signed-in user's own session and permissions. So people only see and change what they are already allowed to. |
| 1:09 | 1 · Sidebar plugins | Chapter one: sidebar plugins. |
| 1:12 | 1 · Sidebar plugins | A sidebar plugin is a panel that opens beside the item you select. Here, the Entity Workflow plugin shows where a defect can go next. |
| 1:21 | 1 · Sidebar plugins | Select another item, and the panel follows your selection. |
| 1:26 | 1 · Sidebar plugins | Use a sidebar when people need context while they work: related items, progress, rules, or guidance. |
| 1:32 | 1 · Sidebar plugins | Sidebar panels are off by default. Each user turns them on, in the panel preferences of the page. |
| 1:40 | 2 · External Action buttons | Chapter two: External Action buttons. |
| 1:44 | 2 · External Action buttons | An External Action adds a button to the toolbar of a list, or of a details page. Click it, and your page opens in a dialog, small, medium or large, or in a new tab. |
| 1:55 | 2 · External Action buttons | It can act on one item, or on every item the user selected. Here, Aviator Studio checks whether the selected features are ready to build. |
| 2:05 | 2 · External Action buttons | Use a button when people want to do something: check, export, push to another tool, or update several items at once. |
| 2:14 | 3 · Dashboard widgets | Chapter three: dashboard widgets. |
| 2:17 | 3 · Dashboard widgets | A scripted widget is a tile on a Core SDP dashboard. You add it from the widget gallery, like any other widget. |
| 2:24 | 3 · Dashboard widgets | Its Data tab lets each dashboard owner configure it. Here, the same widget switches from severity to priority. |
| 2:32 | 3 · Dashboard widgets | Use a widget for an overview the whole team shares. By default, widgets only read data. |
| 2:39 | New-tab plugins | And when you need the whole screen, a new-tab plugin opens a full page: a board, an importer, or an overview. |
| 2:47 | Which one should I use? | So, which one should you use? |
| 2:49 | Which one should I use? | Context beside an item: a sidebar. An action on selected items: a button. A shared overview: a widget. A full-page tool: a new tab. |
| 3:00 | 4 · Package and install | Chapter four: how an extension is packaged. |
| 3:04 | 4 · Package and install | Every extension is a small ZIP file. The manifest says where it appears, and for which items. The HTML, JavaScript and style files are the page itself. And a version file records the build number. |
| 3:19 | 4 · Package and install | To install it, a space admin opens the External Actions editor, chooses Upload Bundle, and selects Upload New Action. Only a space admin uploads extensions. The extension is imported at the shared-space level, then activated for each workspace. |
| 3:35 | 4 · Package and install | Reload Core SDP, open an item, and try it. Always test in a sandbox workspace first. Extensions are trusted code, shared by the whole space. |
| 3:47 | 5 · How to get started | Chapter five: how to get started. |
| 3:50 | 5 · How to get started | Start with the examples. The External Actions examples repository on GitHub contains sample sidebar plugins and a dashboard widget, with their source code and screenshots. They show how far you can enrich the solution. |
| 4:05 | 5 · How to get started | These examples are not officially supported. They come with OpenText's official notice: by downloading them, you agree to the Marketplace Terms of Service and the OpenText license terms, and they are provided as pre-release software. |
| 4:21 | Install the Extensibility Hub | From the same repository, download the Extensibility Hub. Then, in Core SDP, open the External Actions editor, click Upload Bundle, keep Upload New Action as the purpose, select the bundle, and click OK. |
| 4:35 | Install the Extensibility Hub | Once it's uploaded, refresh your browser. |
| 4:40 | Install the Extensibility Hub | Now open the API Access settings. A new Extensibility Hub button appears in the toolbar. |
| 4:48 | Hub: Actions Manager | The Hub has two tabs. In Actions Manager, you manage every extension that is installed: External Actions, sidebar panels and widgets. Filter them, then edit, replace, or delete any of them. |
| 5:03 | Hub: Public tab | In the Public tab, you see every example from the repository, with its type and status. Download any of them, or install it directly from the Hub. |
| 5:14 | 6 · Create your own | Chapter six. The next step: create your own External Actions, with the Claude Skill. |
| 5:20 | 6 · Create your own | The SDP Plugin Generator is a free Claude Skill, on the OpenText Marketplace. In a new conversation, type /core-sdp-plugin, then describe the extension in plain English. Claude shows you a plan, waits for your go, and builds the ZIP. |
| 5:37 | 6 · Create your own | The Child Stories sidebar and the defects widget in this lesson were generated this way, and are shown here with sample data. |
| 5:44 | 6 · Create your own | For a step-by-step demo, watch our companion video, and the SDP Academy video on YouTube. |
| 5:52 | Knowledge check | Let's check what you've learned. Your testers want related defects next to each story. |
| 5:58 | Knowledge check | A sidebar plugin. |
| 6:00 | Knowledge check | Your PMO wants to export the selected features to a spreadsheet. |
| 6:05 | Knowledge check | An External Action button. |
| 6:07 | Knowledge check | Your team wants a live count of open defects on its dashboard. |
| 6:12 | Knowledge check | A dashboard widget. |
| 6:15 | Key takeaways | To sum up: one framework, four places to extend. Extensions run with each user's permissions, install as a ZIP, and can be generated just by asking. Always review them, and test them in a sandbox first. |
| 6:31 | Key takeaways | Your process. Your features. Find the SDP Plugin Generator on the OpenText AppDelivery Marketplace. |
