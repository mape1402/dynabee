"""Exercise the read-only source branch guard; this is not a human-acceptance authority."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('release_verify', Path(__file__).parents[1] / 'release_verify.py')
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)


class ReleaseSourceTests(unittest.TestCase):
    def test_stable_branch_and_matching_metadata_select_only_a_verification_version(self):
        self.assertEqual('1.2.3', release.release_version('refs/heads/releases/v1.2.3', 'v1.2.3\n', '## [v1.2.3]\nNotes'))

    def test_main_pull_request_and_unapproved_branch_shapes_are_rejected(self):
        for ref in ['refs/heads/main', 'refs/pull/12/merge', 'refs/heads/feature/release', 'refs/tags/v1.2.3', 'refs/heads/releases/v01.2.3']:
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                release.release_version(ref, 'v1.2.3', '## [v1.2.3]')

    def test_missing_stale_or_ambiguous_markers_and_changelog_are_rejected(self):
        for marker, changelog in [('', '## [v1.2.3]'), ('v1.2.2', '## [v1.2.3]'), ('v1.2.3\nv1.2.4', '## [v1.2.3]'), ('v1.2.3', '## [v1.2.2]')]:
            with self.subTest(marker=marker), self.assertRaises(ValueError):
                release.release_version('refs/heads/releases/v1.2.3', marker, changelog)


if __name__ == '__main__':
    unittest.main()
