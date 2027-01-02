"""Two things for speed. Many small sums run far quicker on one thread, so say so before numpy starts. And slow tests are marked here.

    python -m pytest                          the quick set, under two minutes
    python -m pytest -m "slow or not slow"    everything. GitHub runs this on every change
"""
import os
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(name, "1")
import pytest

SLOW = ("test_answers_with_a_blank_still_keep_the_promise", "test_used_truly_runs", "which-treatment/tests/", "its_own_tests[which-treatment]", "its_own_tests[where-how-fast]", "its_own_tests[another-test]", "its_own_tests[what-is-wrong]", "test_refresh_follows_the_settings", "test_the_first_commands_from_start_to_finish", "test_none_of_these_is_an_answer")

@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items):
    for i in items:
        if any(s in i.nodeid for s in SLOW): i.add_marker("slow")
