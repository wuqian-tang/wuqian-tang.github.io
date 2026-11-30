# Session Feedback Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this approved small change inline. Steps use checkbox syntax for tracking.

**Goal:** Archive and publish the complete three-page Vibe Coding questionnaire through its existing Teaching course.
**Architecture:** Add an optional session_feedback object to the course renderer with local-file and term validation; reuse existing inline-flow groups, styles and new-tab semantics. Register the original PDF in the exact public asset allowlist.
**Tech Stack:** Python static renderer, native PDF, unittest, Playwright Chromium, Git and GitHub Pages.
**Spec:** docs/superpowers/specs/2026-11-30-session-feedback-design.md

## Global Constraints
- Publish all three pages byte-for-byte: SHA-256 211c581e5fc444a7157a8a99e5fb278487c51c4682343767c4c7154001ecf9c1.
- Display [Session Feedback] after [Course Website] for Introduction to Programming / Fall 2026 / Prof. Yu-Guang Chen / Department of Electrical Engineering.
- Public PDF: files/teaching/2026-fall-introduction-to-programming-vibe-coding-feedback.pdf.
- Private original: Teaching/2026_Fall_NTHU_Introduction_to_Programming/Questionnaire_2026_Fall_NTHU_Introduction_to_Programming_Vibe_Coding_ZH_EN.pdf.
- No CV, News, award, score, chart, existing PDF, style or script changes.
- Owner authorization covers implementation, established-branch integration, both pushes and deployment; do not ask again.

## Review Focus
- Malformed or missing PDF paths must fail rendering rather than publish a broken or external resource.
- Course term mismatch must not mislabel feedback as another semester.
- Existing courses and Student Evaluations must render unchanged.
- Wrapped dots must not lead a new line; link labels must remain unbroken on phones.
- Original comments and all three pages must survive archival and publication.

### Task 1: Archive, render, verify and deploy the approved feedback

**Files:** private README.md and Teaching/2026_Fall_NTHU_Introduction_to_Programming/*.pdf; public scripts/build.py, scripts/test_session_feedback.py, content/profile.json, content/public-assets.json, site/files/teaching/2026-fall-introduction-to-programming-vibe-coding-feedback.pdf, generated index/sitemap, README.md, WEBSITE_STATUS.md, preview/session-feedback-validation.json.
**Interfaces:** consumes course session_feedback {url: local PDF path, terms: matching course-term list, session: descriptive session name}; produces one validated inline [Session Feedback] new-tab anchor after existing course resources.

- [x] Write focused renderer tests for a valid local PDF, missing/external/traversal paths and mismatched/empty terms; observe expected failure before implementation.
- [x] Preserve the three-page original in private Teaching; register a byte-identical public copy and add session_feedback to the existing course. Implement minimal validation and inline rendering; run focused tests plus build audit.
- [x] Verify 320/390/768/1440px light/dark layouts, Course Website → Session Feedback order, real PDF new-tab/HTTP/hash, no leading wrapped dots, no-JS link, and unchanged CV/News/awards/other assets. Record evidence and maintenance documentation.
- [x] Obtain one read-only whole-change review; resolve material findings and rerun affected checks.
- [ ] Commit/push only task files to private main and public master; verify Pages and live PDF/homepage; update records. Remove the outer duplicate only after durable copies are verified.
