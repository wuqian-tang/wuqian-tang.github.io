"""Verify that published session feedback stays local and matches its course term."""
import importlib.util
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

SPEC = importlib.util.spec_from_file_location('homepage_build', Path(__file__).with_name('build.py'))
build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build)


class Anchors(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.links = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.append(dict(attrs))


class SessionFeedbackTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        original_site = build.SITE
        self.addCleanup(setattr, build, 'SITE', original_site)
        build.SITE = Path(self.folder.name)
        (build.SITE / 'files/teaching').mkdir(parents=True)
        self.path = 'files/teaching/2026-fall-vibe-coding-feedback.pdf'
        # Renderer checks a real local file; PDF byte validity is audited separately.
        (build.SITE / self.path).touch()
        self.course = dict(title='Introduction to Programming', instructors='Prof. Yu-Guang Chen',
                           department='Department of Electrical Engineering', terms='Fall 2026',
                           website_url='https://itp.wqtang.com/')
        self.feedback = dict(url=self.path, terms=['Fall 2026'], session='Vibe Coding')

    def test_feedback_is_accessible_new_tab_link_after_course_website(self):
        result = build.course(dict(self.course, session_feedback=self.feedback))
        links = Anchors(result).links
        self.assertEqual(len(links), 2)
        self.assertEqual(links[0]['href'], 'https://itp.wqtang.com/')
        link = links[1]
        self.assertEqual(link['href'], self.path)
        self.assertEqual(link['target'], '_blank')
        self.assertEqual(set(link['rel'].split()), {'noopener', 'noreferrer'})
        self.assertIn('Vibe Coding', link['aria-label'])
        self.assertIn('Fall 2026', link['aria-label'])
        self.assertIn('[Session Feedback]', result)
        self.assertNotIn('[Student Evaluations]', result)

    def test_feedback_without_valid_local_pdf_is_rejected(self):
        for url in ['https://example.com/report.pdf', '../private.pdf',
                    'files/teaching/../private.pdf', 'files/teaching/missing.pdf',
                    'files/teaching/2026-fall-feedback.jpg']:
            with self.subTest(url=url), self.assertRaises(ValueError):
                build.course(dict(self.course, session_feedback=dict(self.feedback, url=url)))

    def test_feedback_requires_matching_nonempty_terms_and_session_name(self):
        for changes in [dict(terms=['Spring 2026']), dict(terms=[]),
                        dict(terms=['Fall 2026', 'Fall 2025']), dict(session=''),
                        dict(session='   ')]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                build.course(dict(self.course, session_feedback=dict(self.feedback, **changes)))

    def test_course_without_session_feedback_keeps_only_existing_website(self):
        result = build.course(self.course)
        self.assertEqual([a['href'] for a in Anchors(result).links], ['https://itp.wqtang.com/'])
        self.assertNotIn('Session Feedback', result)

    def test_present_feedback_requires_a_complete_object(self):
        for feedback in [{}, None, [], '', False,
                         dict(terms=['Fall 2026'], session='Vibe Coding'),
                         dict(url=self.path, session='Vibe Coding'),
                         dict(url=self.path, terms=['Fall 2026'])]:
            with self.subTest(feedback=feedback), self.assertRaises(ValueError):
                build.course(dict(self.course, session_feedback=feedback))


if __name__ == '__main__':
    unittest.main()
