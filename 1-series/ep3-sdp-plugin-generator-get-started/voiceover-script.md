# Extend Core SDP, episode 3 of 4: SDP Plugin Generator: get started

Voice-over script (synthetic narrator). Duration 4:35.

## [0:00] Welcome

**0:00**  Describe a feature in Claude. Check the plan. Get a zip file, ready to upload to Core SDP. It all starts with a five-minute setup.

**0:11**  In this episode, you'll set up the SDP Plugin Generator, a free Claude Skill from OpenText, in about five minutes.

## [0:21] How it works

**0:21**  Here's how it works. You ask for a feature: a sidebar, a button, a dashboard widget, or a new-tab tool. Claude answers with a plan, in plain language: where it appears, what it reads, and what it changes. Nothing is built until you say go.

**0:39**  Then Claude writes the code, and a builder checks and packages it. You get a zip file, ready to upload to Core SDP, like any other extension.

**0:50**  One thing stays the same as with any code: before production, a technical colleague reviews and tests what Claude built. The plan, and the readable code, make that review quick.

## [1:06] What you need

**1:06**  Here's what you need. Core SDP 26.1 or later, and a sandbox workspace. Any Claude plan with code execution turned on, Claude Code, or the Claude API. And, to upload the result, a space administrator: that may be you, or a colleague.

## [1:28] Step 1: Download the skill

**1:28**  Step one: download the skill. Open the OpenText AppDelivery Marketplace, and search for SDP Plugin Generator. The link is in the description.

**1:39**  Read the description and the notice, then click Download. You get a small zip file. Upload it as it is; to get the scripts, unzip a copy.

**1:48**  The skill is free, pre-release software, provided as-is, with community support. By downloading it, you agree to the Marketplace Terms of Service, and to the OpenText EULA, and/or the Cloud General Terms and Conditions, as applicable.

## [2:08] Step 2: Add it to Claude

**2:08**  Step two: add it to Claude. In Claude, open Settings, then Capabilities, and make sure Create and edit files is on.

**2:17**  Then open Plugins, click Add, then Upload plugin, and select the zip file.

**2:26**  The skill appears in your list. Make sure its toggle is on. On a Team or Enterprise plan, if you don't see the upload option, ask your Claude administrator to allow skills.

**2:39**  In Claude Code, or through the Claude API, you add the same skill folder to your environment instead.

**2:48**  To use the skill, start a new conversation, and type /core-sdp-plugin. Pick it in the list. Do this at the start of every new conversation. Claude's first answer then shows the disclaimer and the notice.

## [3:05] Step 3: Capture your workspace schema

**3:05**  Step three, recommended: capture your workspace schema. It's what makes the results trustworthy: every plan is checked against your real entities, fields and phases, including your custom fields.

**3:20**  In your unzipped copy of the kit, open the scripts folder, and the introspect script, shown here, in a text editor. Select all, and copy.

**3:28**  Sign in to your sandbox, in Chrome or Edge. Press F12, or Option Command J on a Mac, and open the Console. The first time, type allow pasting, and press Enter.

**3:39**  Paste the script, and press Enter. After one to three minutes, a schema file downloads. Keep it: you'll attach it to your conversations with Claude.

**3:50**  The script only reads, and it only talks to your own Core SDP instance. And if you skip this step, the skill still works, in a clearly labeled demo mode.

## [4:02] Recap and next episode

**4:02**  That's it. Three steps: download the skill from the Marketplace, add it to Claude, and capture your schema.

**4:11**  In episode four, you'll put it to work: create your first extension, and improve existing ones, step by step. See you there.
