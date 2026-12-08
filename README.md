# Core SDP Extensibility: videos and YouTube kits

Videos about extending OpenText Core Software Delivery Platform (Core SDP): what
extensions are, how to install them with the Extensibility Hub, and how to build
your own with the SDP Plugin Generator, a Claude Skill (`/core-sdp-plugin`).

Every film has English captions (`.vtt`) and ends with the OpenText bumper.

## Extend Core SDP: the YouTube series

Four short episodes. Each one stands on its own. Folder: [`youtube-series/`](youtube-series/)

| # | Episode | Length |
|---|---------|--------|
| 1 | [What are Core SDP extensions?](youtube-series/Extend-Core-SDP-Ep1-What-are-Core-SDP-extensions/) | 6:06 |
| 2 | [Install extensions with the Extensibility Hub](youtube-series/Extend-Core-SDP-Ep2-Install-with-the-Extensibility-Hub/) | 6:04 |
| 3 | [SDP Plugin Generator: get started](youtube-series/Extend-Core-SDP-Ep3-SDP-Plugin-Generator-get-started/) | 5:21 |
| 4 | [Build and improve extensions with Claude](youtube-series/Extend-Core-SDP-Ep4-Build-and-improve-with-Claude/) | 5:35 |

Each episode folder holds:

- `…-720p.mp4`: the video (1280×720)
- `….vtt`: English captions
- `thumbnail.jpg`: 1280×720 YouTube thumbnail
- `youtube-title-tags.txt`: title, tags, playlist, end-screen timing
- `youtube-description.txt`: description with chapters and links
- `voiceover-script.md`: the narration

[`youtube-series/playlist-description.txt`](youtube-series/playlist-description.txt) is the playlist description.

## The full tutorial

`Core-SDP-Extensibility-Tutorial.mp4` (34:53, 720p): install the examples, then build your
own plugin with Claude, step by step. Its YouTube kit is in [`youtube-tutorial/`](youtube-tutorial/):
description with chapters, thumbnail, title, tags and settings.

## Other films

| File | Length | Size | What it is |
|------|--------|------|------------|
| `Core-SDP-Extensibility-Learning-Film.mp4` | 6:36 | 1080p | Short overview of Core SDP extensibility |
| `SDP-Plugin-Generator-Skill-Film.mp4` | 3:41 | 1080p | The SDP Plugin Generator in under four minutes |
| `Core-SDP-Extensibility-Webinar.mp4` | 32:31 | 720p | Webinar format, with a host and a specialist |

Each film has a `.vtt` caption file with the same name, and a `voiceover-script-*.md`.

## Notes

- Only a space admin uploads extensions. An extension is imported at shared-space level,
  then activated per workspace.
- The Extensibility Hub is in
  [MicroFocus/octane-external-actions-examples](https://github.com/MicroFocus/octane-external-actions-examples),
  folder `extensibility-hub`.
