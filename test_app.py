import unittest
from compat import run


class Compat(unittest.TestCase):
    def test_exit(self):
        self.assertFalse(run(dict(argv=['{python}', '-c', 'exit(2)']))['passed'])

    def test_budget(self):
        self.assertFalse(run(dict(argv=['{python}', '--version'], baseline_ms=0))['passed'])

    def test_timeout(self):
        self.assertEqual(run(dict(argv=['{python}', '-c', 'import time;time.sleep(2)'], timeout=.1))['error'], 'TimeoutExpired')

    def test_success(self):
        self.assertTrue(run(dict(argv=['{python}', '--version'], contains='Python'))['passed'])
