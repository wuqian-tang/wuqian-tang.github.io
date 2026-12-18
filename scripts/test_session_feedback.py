"""Verify that published session feedback stays local and matches its course term."""
import importlib.util
import copy
import re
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
        self.slides = 'files/teaching/2026-fall-vibe-coding-ii-slides.pdf'
        self.second_feedback = 'files/teaching/2026-fall-vibe-coding-ii-feedback.pdf'
        for path in [self.slides, self.second_feedback]:
            (build.SITE / path).touch()
        self.materials = [
            dict(session='Vibe Coding I', terms=['Fall 2026'], feedback_url=self.path),
            dict(session='Vibe Coding II', terms=['Fall 2026'],
                 slides_url=self.slides, feedback_url=self.second_feedback)]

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

    def test_two_sessions_render_distinct_accessible_new_tab_resources(self):
        result = build.course(dict(self.course, session_materials=self.materials))
        links = Anchors(result).links
        self.assertEqual([a['href'] for a in links],
                         ['https://itp.wqtang.com/', self.path, self.slides, self.second_feedback])
        for link in links:
            self.assertEqual(link['target'], '_blank')
            self.assertEqual(set(link['rel'].split()), {'noopener', 'noreferrer'})
        self.assertIn('Vibe Coding I', links[1]['aria-label'])
        self.assertIn('Slides', links[2]['aria-label'])
        self.assertIn('Vibe Coding II', links[3]['aria-label'])
        self.assertIn('Fall 2026', links[3]['aria-label'])
        self.assertIn('course-materials', result)
        self.assertNotIn('[Session Feedback]', result)
        # A colon and the first resource share the existing nowrap lead span.
        self.assertRegex(result, r'<span class="inline-flow-lead">(?:<span[^>]*>.*?</span>)?Vibe Coding II: <a[^>]*>\[Slides\]</a></span>')
        self.assertEqual(re.findall(r'>\[(Course Website|Slides|Feedback)\]</a>', result),
                         ['Course Website', 'Feedback', 'Slides', 'Feedback'])

    def test_session_materials_reject_empty_or_incomplete_objects(self):
        for materials in [None, {}, '', [], [None], [{}],
                          [dict(session='Vibe Coding I', terms=['Fall 2026'])],
                          [dict(terms=['Fall 2026'], feedback_url=self.path)]]:
            with self.subTest(materials=materials), self.assertRaises(ValueError):
                build.course(dict(self.course, session_materials=materials))

    def test_session_names_link_to_recaps_and_stay_with_matching_feedback(self):
        materials = copy.deepcopy(self.materials)
        materials[1].pop('slides_url')
        recaps = ['files/teaching/2026-fall-vibe-coding-i-recap.pdf',
                  'files/teaching/2026-fall-vibe-coding-ii-recap.pdf']
        for session, path in zip(materials, recaps):
            (build.SITE / path).touch()
            session['recap_url'] = path
        course = dict(self.course, session_materials=materials)
        course.pop('website_url')
        result = build.course(course)
        links = Anchors(result).links
        self.assertEqual([link['href'] for link in links],
                         [recaps[0], self.path, recaps[1], self.second_feedback])
        self.assertEqual(re.findall(r'>\[([^]]+)\]</a>', result),
                         ['Vibe Coding I', 'Feedback', 'Vibe Coding II', 'Feedback'])
        self.assertNotIn('[Slides]', result)
        for link in links:
            self.assertEqual(link['target'], '_blank')
            self.assertEqual(set(link['rel'].split()), {'noopener', 'noreferrer'})
        for index, session in enumerate(materials):
            self.assertEqual(links[index * 2]['title'], 'View activity recap')
            for link in links[index * 2:2 + index * 2]:
                self.assertIn(session['session'], link['aria-label'])
                self.assertIn('Fall 2026', link['aria-label'])
            self.assertRegex(result, r'<span class="inline-flow-lead">'
                             r'(?:<span[^>]*>.*?</span>)?<a[^>]*>\[' +
                             session['session'] + r'\]</a> <a[^>]*>\[Feedback\]</a></span>')
        # The first session is not preceded by a dot after removing Course Website.
        self.assertTrue(build.course_session_materials(course).startswith(
            '<span class="inline-flow-group"><span class="inline-flow-lead"><a'))

    def test_recaps_reject_unsafe_missing_and_empty_paths_in_either_session(self):
        for index in range(2):
            for url in [None, '', 'https://example.com/private.pdf', '../private.pdf',
                        'files/teaching/../private.pdf', 'files/teaching/missing.pdf',
                        'files/teaching/report.jpg']:
                materials = copy.deepcopy(self.materials)
                materials[index]['recap_url'] = url
                with self.subTest(session=index, url=url), self.assertRaises(ValueError):
                    build.course(dict(self.course, session_materials=materials))

    def test_session_materials_validate_both_resource_paths(self):
        for key in ['slides_url', 'feedback_url']:
            for url in [None, '', 'https://example.com/private.pdf', '../private.pdf',
                        'files/teaching/../private.pdf', 'files/teaching/missing.pdf',
                        'files/teaching/report.jpg']:
                materials = copy.deepcopy(self.materials)
                materials[1][key] = url
                with self.subTest(key=key, url=url), self.assertRaises(ValueError):
                    build.course(dict(self.course, session_materials=materials))

    def test_session_materials_require_matching_terms_and_session(self):
        for changes in [dict(terms=[]), dict(terms='Fall 2026'), dict(terms=['Spring 2026']),
                        dict(terms=['Fall 2026', 'Fall 2025']), dict(session=None),
                        dict(session=''), dict(session='   ')]:
            materials = copy.deepcopy(self.materials)
            materials[1].update(changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                build.course(dict(self.course, session_materials=materials))

    def test_legacy_feedback_and_new_materials_cannot_both_be_present(self):
        with self.assertRaises(ValueError):
            build.course(dict(self.course, session_feedback=self.feedback,
                              session_materials=self.materials))


if __name__ == '__main__':
    unittest.main()
