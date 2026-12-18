# Merged Vibe Coding Recaps Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans inline. Steps use checkbox syntax.

**Goal:** Publish the approved inline links to complete activity recap/feedback PDFs.
**Architecture:** Explicit feedback_included session flag reuses local PDF validation. Session resources join the existing teacher/department inline flow. Original PDFs are concatenated as native PDF pages with section bookmarks.
**Tech Stack:** Python/unittest, PyMuPDF, Playwright Chromium, GitHub Pages.
**Spec:** docs/superpowers/specs/2026-12-18-merged-vibe-recaps-design.md

## Global Constraints
- Exact resource text: `[Vibe Coding I Recap] · [Vibe Coding II Recap]`, after teacher and department in the same paragraph; no forced new row.
- I=9+3=12 pages; II=11+3=14 pages. Keep native page sizes and every feedback page/comment, with bookmarks at 1 and 10/12.
- Preserve public URLs; old feedback files stay byte-identical. Keep current raw originals, combined PDFs and dated previous private originals.
- Preserve all CVs, News, Research, publications, other courses, CSS/JS and other assets. Source duplicate cleanup follows durable/live verification.

## Review Focus
- A combined resource must not produce an extra Feedback link or a missing/unsafe recap path.
- A non-boolean flag, flag without recap or flag conflicting with separate feedback/slides must fail clearly.
- Teacher, department and both recap links share one paragraph; both separators disappear when they would start a line.
- All 26 merged pages must match their actual source/feedback pages, including page geometry, rendered pixels and extracted text; correct bookmarks and stable URLs.
- Old questionnaire bytes and archived previous originals survive; no CV or unrelated public file changes.

### Task 1: Merge, archive, render, verify and publish

**Files:** scripts/build.py, scripts/test_session_feedback.py, content/profile.json, content/public-assets.json, site/index.html, two existing site/files/teaching/*-recap.pdf; README.md, WEBSITE_STATUS.md, preview/merged-vibe-recaps-validation.json and screenshots; private README.md and Teaching/2026_Fall_NTHU_Introduction_to_Programming/ raw/combined/Archive PDFs.
**Interfaces:** feedback_included=true requires only recap_url in each session; course_session_materials(item) returns inline resource groups consumed by course(item)'s teacher/department paragraph. Existing separate feedback/slides inputs remain valid.

- [x] Update the legacy paragraph placement checks and add combined-resource behavior plus invalid flag/path tests; run unittest discovery and observe RED before editing implementation.
- [x] Implement minimal shared rendering/validation; preserve old private originals, archive exact new raw PDFs, concatenate complete source/feedback pages, add bookmarks, register the two new hashes and update session data. Unit suite and build/allowlist must pass; all 26 page renders/text/sizes and every unrelated baseline hash must match.
- [x] Check 320/390/768/1440px light/dark, desktop/phone real PDF new tabs/hashes, no-JS access and resizing. Inspect screenshots; update maintenance records and commit both repositories. Expected: two links in teacher paragraph, middle dots only between same-line groups, no overflow and no PDF corruption.
- [x] One fresh read-only whole-change review, fixes if needed, integrate main/master and push. Expected: clean review, Pages success, live homepage/PDF bytes and bookmarks correct, old Feedback URLs still exact.
- [x] Verify private GitHub bytes, clean exact root duplicates, record final evidence and push docs. Complete task test command: python3 -m unittest discover -s scripts -p 'test_*.py' -v. Preserve all unrelated untracked files.
