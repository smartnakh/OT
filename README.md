# Core SDP Extensibility: videos and YouTube kits

Videos about extending OpenText Core Software Delivery Platform (Core SDP): what
extensions are, how to install them with the Extensibility Hub, and how to build
your own with the SDP Plugin Generator, a Claude Skill (`/core-sdp-plugin`).

## The films

| Folder | Film | Length | Quality | YouTube kit |
|--------|------|--------|---------|-------------|
| [`1-series/`](1-series/) | **Extend Core SDP**, a series of four short episodes | 23 min in all | 1080p | Yes |
| [`2-tutorial/`](2-tutorial/) | **Full tutorial**: install the examples, then build your own plugin with Claude | 34:53 | 720p | Yes |
| [`3-webinar/`](3-webinar/) | **Webinar**, with a host and a specialist | 32:31 | 720p | No |
| [`4-learning-film/`](4-learning-film/) | **Learning film**: a short overview of Core SDP extensibility | 6:36 | 1080p | No |
| [`5-skill-film/`](5-skill-film/) | **Skill film**: the SDP Plugin Generator in under four minutes | 3:41 | 1080p | No |

### The series episodes

Each episode stands on its own.

| # | Folder | Episode | Length |
|---|--------|---------|--------|
| 1 | [`ep1-what-are-core-sdp-extensions`](1-series/ep1-what-are-core-sdp-extensions/) | What are Core SDP extensions? | 6:06 |
| 2 | [`ep2-install-with-the-extensibility-hub`](1-series/ep2-install-with-the-extensibility-hub/) | Install extensions with the Extensibility Hub | 6:04 |
| 3 | [`ep3-sdp-plugin-generator-get-started`](1-series/ep3-sdp-plugin-generator-get-started/) | SDP Plugin Generator: get started | 5:21 |
| 4 | [`ep4-build-and-improve-with-claude`](1-series/ep4-build-and-improve-with-claude/) | Build and improve extensions with Claude | 5:35 |

The playlist description is in [`1-series/playlist-description.txt`](1-series/playlist-description.txt).

## What's in each folder

Every film folder uses the same file names:

| File | What it is |
|------|------------|
| `<film name>.mp4` | The video |
| `captions.vtt` | English captions |
| `voiceover-script.md` | The narration, as spoken |
| `thumbnail.jpg` | 1280×720 YouTube thumbnail (series and tutorial) |
| `youtube-title-tags.txt` | Title, tags, playlist and upload settings (series and tutorial) |
| `youtube-description.txt` | Description with chapters and links (series and tutorial) |

Every film ends with the OpenText bumper.

## Notes

- Only a space admin uploads extensions. An extension is imported at shared-space level,
  then activated per workspace.
- The Extensibility Hub is in
  [MicroFocus/octane-external-actions-examples](https://github.com/MicroFocus/octane-external-actions-examples),
  folder `extensibility-hub`.
- The tutorial is in 720p because its 1080p master (177 MB) is over GitHub's 100 MB file limit.
