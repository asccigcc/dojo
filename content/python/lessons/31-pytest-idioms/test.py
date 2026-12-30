import pytest
from dojo_helper import part  # also puts work/ on the import path

import practice


class PassCounter:
    """pytest plugin that counts passing test cases in a nested run."""

    def __init__(self):
        self.passed = 0

    def pytest_runtest_logreport(self, report):
        if report.when == "call" and report.passed:
            self.passed += 1


def test_slugify_still_works():
    assert practice.slugify("Care Team Notes") == "care-team-notes"


def test_your_tests_pass_and_cover_the_four_cases():
    counter = PassCounter()
    exit_code = pytest.main([practice.__file__, "-q", "-p", "no:cacheprovider", "-o", "addopts="], plugins=[counter])
    assert exit_code == 0
    assert counter.passed >= 4
