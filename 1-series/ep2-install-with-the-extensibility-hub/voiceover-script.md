# Extend Core SDP, episode 2 of 4: Install extensions with the Extensibility Hub

Voice-over script (synthetic narrator). Duration 5:57.

## [0:00] Welcome

**0:00**  Install a ready-made extension in a few clicks, and manage every extension in your space from one screen. That's the Extensibility Hub.

**0:10**  In this episode, you'll install the Extensibility Hub, and use it to install and manage ready-made extensions for Core SDP, in a few clicks. You don't need to have seen episode one.

**0:23**  Here's what you need. Core SDP 26.1 or later. A space administrator account, because only space administrators can upload extensions. And a sandbox workspace: a safe space to explore and test.

## [0:39] The examples repository

**0:39**  Part one: the examples repository.

**0:42**  OpenText publishes ready-made extensions in a public examples repository on GitHub: a work items sidebar, a WSJF panel, a dashboard widget, a plugin template, and a reference plugin that shows everything a plugin receives. The link is in the description.

**1:03**  Please note: the examples are pre-release software, and they are not officially supported. By downloading them, you agree to the Marketplace Terms of Service, and to the OpenText EULA, and/or the Cloud General Terms and Conditions, as applicable.

**1:20**  You could download and upload them one by one. But there's an easier way: the Extensibility Hub.

## [1:30] Get the Extensibility Hub

**1:30**  The Extensibility Hub is itself an extension, and it's your control center. From one screen, it lists the examples, installs them for you, and manages everything that's installed in your space.

**1:44**  Download the Hub's zip file from the examples repository. Keep the zip as it is: don't unzip it.

## [1:52] Install the Hub, once

**1:52**  Part three: install the Hub, once.

**1:55**  You install the Hub once, with the External action editor. In Core SDP, open Settings, then Management, then External action editor.

**2:05**  First, a backup. Click Download Actions, to save the current list of actions.

**2:11**  Then click Upload Bundle. If a privacy notice appears, click Accept.

**2:16**  Now, the most important click. Set the Upload Purpose to Upload New Action. Never update an existing action here: you'd overwrite it.

**2:29**  Choose the Hub's zip file, and click OK. Core SDP confirms the update, and asks you to reload. Refresh your browser: new actions only appear after a refresh.

## [2:41] Open the Hub

**2:41**  Part four: open the Hub.

**2:44**  To open the Hub, go to Settings, then Spaces, then the API Access tab. In the toolbar, click the Extensibility Hub button.

**2:53**  The Hub has two tabs. Download, for the examples you can install. And Manage, for everything that's installed.

## [3:01] Install an extension

**3:01**  Part five: install an extension.

**3:04**  Open the Download tab. It lists the examples from the repository, with their status. Each row lets you download the example, see its details, or install it.

**3:16**  Let's install the Work Items sidebar. Click its details button to read what it does, then click Install. The install dialog shows what will be added, and where: all workspaces, or only the ones you select. Click Install, and accept the terms of use. The Hub uploads it for you, as a new action. Then reload your browser.

**3:38**  Sidebars are off by default, for each user. Open a feature in the backlog. At the top right, click Manage sidebar tabs, switch Work Items on, and click Apply. The panel appears, and follows your selection.

**3:52**  Other types are just as easy to find. Widgets are in the dashboard's widget gallery, under My Organization. And buttons appear in the toolbar of the views their manifest lists.

## [4:06] Manage your extensions

**4:06**  Part six: manage your extensions.

**4:09**  Now open the Manage tab. It lists every extension installed in the shared space, with its type, the item types and views it applies to, and its workspace scope.

**4:21**  Each extension has four actions. Edit its settings. Download its zip, to back it up, or to change it. Replace its bundle with a new one, without creating a duplicate. And Delete it, when you no longer need it.

**4:35**  Remember: you import an extension only one time, for the whole shared space. The space administrator then decides where it's active. To do that, click Edit. Under Workspaces, include only the ones that should see it, or exclude some. Leave both empty, and it's active in all workspaces.

## [4:53] Tips and troubleshooting

**4:53**  Part seven: tips and troubleshooting.

**4:56**  A few quick fixes. The install worked, but nothing changed? Reload your browser. You can't find a sidebar? Switch it on, in Manage sidebar tabs. Another extension stopped working after a manual upload? The upload probably overwrote it: restore your backup.

**5:13**  And keep the list tidy. Give every extension an owner, and once a quarter, remove the ones you no longer use. A shared space holds up to sixty External Actions.

## [5:26] Next episode

**5:26**  That's it: the Hub installed once, and every extension a few clicks away. In episode three, you'll set up the SDP Plugin Generator, to build extensions of your own, just by describing them. See you there.
