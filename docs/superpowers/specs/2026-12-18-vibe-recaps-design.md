# Approved Vibe Coding recap replacement

The owner approved replacing the public teaching instructions with the two supplied activity recaps and publishing after verification. Vibe_Coding_I_Recap.pdf is 8 pages; Vibe_Coding_II_Recap.pdf is 11 pages. Both original files and all page contents stay byte-identical.

- Display `[Course Website] · Vibe Coding I: [Recap] [Feedback] · Vibe Coding II: [Recap] [Feedback]` in the existing Introduction to Programming resource paragraph. Preserve typography, new tabs, bound colons and inline-flow wrapping.
- Add optional `recap_url` to each session; reuse existing local teaching-PDF validation. Preserve legacy slides_url rendering for older inputs, but remove it from this live course.
- Public files: files/teaching/2026-fall-introduction-to-programming-vibe-coding-i-recap.pdf and ...-ii-recap.pdf. Remove public ...-ii-slides.pdf and its manifest record; retain its existing 20-page private archive unchanged.
- Add private Recap_2026_Fall_NTHU_Introduction_to_Programming_Vibe_Coding_{I,II}_EN.pdf to Teaching/2026_Fall_NTHU_Introduction_to_Programming/. Both original three-page feedback reports and stable URLs remain untouched.
- Only course resources, recap assets and relevant maintenance documents change. All CVs, publications (including C21/P1/P2), News, Research, other courses, project page, styles and scripts stay unchanged.
- Use dedicated update/vibe-coding-recaps branches in both existing checkouts. Both repository pushes and Pages deployment are already authorized. Delete root source duplicates only after committed private archives and live PDF bytes match; leave unrelated files untouched.

The owner chose public Recap links with complete Feedback reports over retaining the lengthy instructions on the homepage or publishing both versions side by side. No thumbnails, inline PDF embeds or new sections are needed.
