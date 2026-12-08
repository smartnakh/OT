# Extend Core SDP, episode 3 of 4: SDP Plugin Generator: get started

Voice-over script (synthetic narrator). Duration 5:18.

## [0:00] Welcome

**0:00**  Describe a feature in Claude. Check the plan. Get a ZIP file, ready to upload to Core SDP. It all starts with a five-minute setup.

**0:11**  What if you could build your own Core SDP extension, just by describing it? In this episode, you'll set up the SDP Plugin Generator, a free Claude Skill from OpenText, in about five minutes.

**0:26**  And here's the good news: you don't need to write code. If you can explain what your team needs, you can build it. You describe the feature in plain English, and Claude writes the code.

## [0:40] How it works

**0:40**  Here's how it works. You ask for a feature: a sidebar, a button, a dashboard widget, or a new-tab tool. Claude answers with a plan, in plain language: where it appears, what it reads, and what it changes. Nothing is built until you say go.

**0:58**  Then Claude writes the code, and a builder checks and packages it. You get a ZIP file, ready to upload to Core SDP, like any other extension.

**1:09**  Behind the scenes, the kit carries more than a hundred proven patterns from real plugins, a design system, and the Core SDP icon set, so everything looks native. And every plan is checked against your own workspace, so the fields it uses really exist there.

**1:28**  One thing stays the same as with any code: before production, a technical colleague reviews and tests what Claude built. The plan, and the readable code, make that review quick.

## [1:44] What you need

**1:44**  Here's what you need. Core SDP 26.1 or later, and a sandbox workspace. A Claude plan with Skills: Team or Enterprise with Skills enabled, Claude Code, or the Claude API. And, to upload the result, a space administrator: that may be you, or a colleague.

## [2:06] Step 1: Download the skill

**2:06**  Step one: download the skill. Open the OpenText AppDelivery Marketplace, and search for SDP Plugin Generator. The link is in the description.

**2:17**  Read the description and the notice, then click Download. You get a small ZIP file. Keep it as it is.

**2:26**  The skill is free, pre-release software, provided as-is, with community support. By downloading it, you agree to the Marketplace Terms of Service, and to the OpenText EULA, and/or the Cloud General Terms and Conditions, as applicable.

## [2:46] Step 2: Add it to Claude

**2:46**  Step two: add it to Claude. In Claude, open Settings, then Capabilities, and make sure Code execution and file creation is on.

**2:55**  Then go to Customize, then Skills. Click the plus button, then Create skill, then Upload a skill, and select the ZIP file.

**3:04**  The skill appears in your list. Make sure its toggle is on. On a Team or Enterprise plan, if you don't see the upload option, ask your Claude administrator to allow skills.

**3:17**  In Claude Code, or through the Claude API, you add the same skill folder to your environment instead.

**3:26**  To use the skill, start a new conversation, and type /core-sdp-plugin. Pick it in the list. Do this at the start of every new conversation. Claude's first answer then shows the disclaimer and the notice.

## [3:43] Step 3: Capture your workspace schema

**3:43**  Step three, recommended: capture your workspace schema. It's what makes the results trustworthy: every plan is checked against your real entities, fields and phases, including your custom fields.

**3:58**  In the kit, open the scripts folder, and open the introspect script, shown here, in a text editor. Select all, and copy.

**4:06**  Sign in to your sandbox workspace, in Chrome or Edge. Press F12, and open the Console tab. The first time, type allow pasting, and press Enter.

**4:17**  Paste the script, and press Enter. After one to three minutes, a schema file downloads. Keep it: you'll attach it to your conversations with Claude.

**4:28**  The script only reads, and it only talks to your own Core SDP instance. And if you skip this step, the skill still works, in a clearly labeled demo mode.

## [4:40] Recap and next episode

**4:40**  That's it. Three steps: download the skill from the Marketplace, add it to Claude, and capture your schema.

**4:49**  In episode four, you'll put it to work: create your first extension, and improve existing ones, step by step. See you there.
