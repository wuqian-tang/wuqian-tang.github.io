# Vibe Coding Recaps Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans inline. Steps use checkbox syntax.

**Goal:** Publish the approved two activity recaps in Teaching, retaining original feedback and private instructional archives.
**Architecture:** Extend the existing validated session resource kinds with Recap. Replace the live slides resource with local original-byte recap PDFs, preserving existing flow and new-tab behavior.
**Tech Stack:** Python/unittest, original PDFs, Playwright Chromium, explicit public asset manifest, GitHub Pages.
**Spec:** docs/superpowers/specs/2026-12-18-vibe-recaps-design.md

## Global Constraints
- Show Course Website / Vibe Coding I Recap Feedback / Vibe Coding II Recap Feedback in that order.
- Preserve the two full three-page feedback reports, all CVs, Research, News, publications and other courses. No CSS/JS changes.
- New recap PDFs are exactly 8/11 pages with original bytes. Retire only the public 20-page instructional PDF; private original stays intact.
- Commit/push only scoped files, verify Pages and live hashes before removing the two approved outer source duplicates.

## Review Focus
- Recap fields must produce distinct links for the correct session, rather than silently displaying only Feedback.
- Empty, external, traversal, missing or non-PDF recap paths must fail with the same validation as existing resources.
- Colons must stay with the first link and separators must not start wrapped lines on phones; links open new tabs.
- Both feedback URLs/PDFs and the private 20-page original must survive unchanged while the retired public file is removed from the allowlist and output.
- All unrelated profile data, generated pages and existing assets remain byte-identical.

### Task 1: Archive, render, verify and publish recaps

**Files:** scripts/build.py, scripts/test_session_feedback.py, content/profile.json, content/public-assets.json, site/index.html, site/files/teaching/*-recap.pdf and retired *-ii-slides.pdf, README.md, WEBSITE_STATUS.md, preview/vibe-recaps-validation.json; private README.md and Teaching/.../Recap_*.pdf.
**Interfaces:** optional session `recap_url` joins the existing local resource validation/rendering before Feedback; legacy slides_url continues working. Reuses course_session_materials(item), inline_group and existing typography.

- [ ] Add tests for two Recap/Feedback pairs, accessible new-tab link order and title binding; test seven unsafe/missing values in each session and observe expected RED before code edits.
- [ ] Implement the minimal Recap resource kind; archive and register both unchanged PDFs, remove the public old slides and update live session data. Run all unit methods, build/allowlist and scoped byte comparisons.
- [ ] Verify 320/390/768/1440px light/dark, all four Recap/Feedback links and original hashes/new tabs, no-JS link access, no stranded separators/colons or overflow. Inspect screenshots, update documentation and commit both branches.
- [ ] Fresh read-only whole-change review; resolve material findings, integrate into main/master and push both. Confirm Pages, live bytes and retired PDF HTTP404.
- [ ] Remove only verified root duplicates, record live evidence and completed plan, push documentation and clean this task workspace. All unrelated untracked folders and notes stay intact.
