# Notes for AI coding agents

- The owner is a science teacher, not a programmer. Explain changes in plain language (English or Cantonese) and ask before large changes.
- Never push directly to `main` — it is the live site. Use a branch and a pull request.
- Commit author: `BIOISteam <319409048+BIOISteam@users.noreply.github.com>`.
- Save every text file as UTF-8 (no BOM). UTF-16 files have broken the site before.
- Keep content (PDFs, JSON, question banks) separate from layout code.
- Student-facing text is bilingual: English + Traditional Chinese.
- This repo is public: no student names, photos, school test papers, or secrets.
- After a live change, tell the owner to hard refresh (Ctrl+Shift+R).
- Interactive tools are standalone HTML files in `content/chapter-XX/interactive/` and are listed in `hubs/lab.html`.
- `archive/` holds unused old files; do not delete them without asking.
