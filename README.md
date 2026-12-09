# S1-S2 Integrated Science — UNI+ study platform

Live site: https://bioisteam.github.io/s1-s2-science/ (GitHub Pages, served from `main`).

Static site, no build step. Interactive tools load React, Babel and Tailwind from CDN.

## Folders

| Path | What it is |
|---|---|
| `index.html`, `script.js` | Platform shell: top tab bar (Slides, Notes, Virtual Lab, Flashcards, Quiz, Comics). Each tab is an iframe into `hubs/`. |
| `hubs/` | One page per tab, plus the notes viewer and flashcard study pages. |
| `css/` | Shell styles (copied from the S3 Biology platform). |
| `content/chapter-01/` | Chapter 1 content: `slides/` PDFs + `slides.json`, `flashcards.json`, `interactive/` tools, `quiz/` drafts and sources. |
| `quiz/ch1/` | Chapter 1 quiz app (sections 1.1–1.7). |
| `images/` | UNI+ logo. |
| `planning/` | Topic lists and helper scripts. Not part of the website. |
| `archive/` | Old files no longer used by the site, kept for reference. |

## Backups

- Tag `backup/before-cleanup-2026-12-09`: the whole site as it was before the December 2026 cleanup.
- Tags `archive/branch-*`: old working branches.
