# Voice-over script: SDP Plugin Generator: extend Core SDP just by asking (3:53)

The text spoken in the film, with the time each line starts. The voice is synthetic (Kokoro, voice `af_heart`). To use a human narrator, record these lines at these times and replace the audio track; the captions file uses the same timings.

| Start | Chapter | Voice-over |
|---|---|---|
| 0:00 | The question | Every team works differently. And every team has ideas to make Core SDP fit its process even better. |
| 0:07 | The question | Normally, each idea means finding a developer, writing a spec, and waiting for a release cycle. |
| 0:15 | The question | The SDP Plugin Generator changes that. It's a free Claude Skill. Someone on your team asks, and Claude builds the extension. |
| 0:24 | What the skill is | It builds sidebar panels, toolbar buttons, and full-page tools. And the current kit also builds dashboard widgets. All from a request in plain English. |
| 0:36 | How it works | Here's how it works. Add the skill to Claude. Then, once, run a read-only script in your browser, to capture your workspace's schema: its real entities, fields and phases. |
| 0:46 | How it works | Now, in a new conversation, type /core-sdp-plugin, and ask for what you need. Claude answers with a Plan of Record, and builds nothing until you say go. |
| 0:57 | How it works | You get a ZIP. Test it, review it, and upload it to Core SDP. |
| 1:03 | 1 · Ask | Let's try it. In a new conversation, we type /core-sdp-plugin, and pick the skill in the list. Do this at the start of every new conversation. |
| 1:14 | 1 · Ask | Then we ask for a sidebar on features that lists the child stories, with phase badges and a progress summary. |
| 1:22 | 2 · Approve the plan | Claude replies with a Plan of Record: the plugin type, the manifest, the exact REST calls, the fields, and the phases. |
| 1:29 | 2 · Approve the plan | Every line is checked against the schema. This plugin is read-only. And it's in demo mode, because we used the kit's sample schema. |
| 1:38 | 3 · Build and check | We say go. Claude writes the code, and runs the kit's builder, which checks the package before anything ships. |
| 1:45 | 3 · Build and check | On the first build, it caught an unknown icon name, and a missing refresh handler. Claude fixed them, and rebuilt: zero errors, zero warnings. |
| 1:56 | The result | And here's the result: the feature's child stories, with phase badges, a progress bar and filters, plus the version and new-tab buttons that every generated plugin includes. |
| 2:08 | A dashboard widget | Need a dashboard view instead? Same approach. Ask for a widget with open defects by severity, configurable by priority, and you get a widget with its own Data tab. |
| 2:21 | Guardrails | Guardrails are built in. Ask for something your schema doesn't have, like a user story entity, and Claude refuses, and suggests the right one. |
| 2:29 | Guardrails | Generated code follows more than a hundred proven patterns, and a shared design system, so it blends into Core SDP. |
| 2:38 | Everyone can ask | This is what extensibility means. Every customer can define the features it needs, just by asking. |
| 2:45 | Everyone can ask | A QA lead, a PMO, a release manager, an administrator: each one can describe a feature, and get a plugin built for their own workspace. |
| 2:56 | What you need | What do you need? Claude with Skills, a space admin to upload extensions, and one person to run the schema step and do a final code and security review. No programming is needed to ask for an extension. The skill is pre-release, provided as-is, with community support. |
| 3:14 | How to start | New to extensions? Start with the examples on GitHub. Download the Extensibility Hub from the same repository, upload it as a new action, and refresh your browser. |
| 3:26 | How to start | In API Access, the Hub's Actions Manager lets you edit, replace, or delete every installed extension. And its Public tab installs the examples directly. |
| 3:36 | How to start | Then, create your own, with the SDP Plugin Generator. |
| 3:42 | How to start | Your process. Your features. Just ask. Get the SDP Plugin Generator on the OpenText AppDelivery Marketplace. |
