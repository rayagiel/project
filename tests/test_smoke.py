"""Smoke test — does the program run at all, start to finish, without crashing?

It runs code/project.py the same way you would from a terminal. Add a test like
this for each program in your project (for a Streamlit app, see
streamlit.testing.v1.AppTest).
"""

import subprocess
import sys


def test_cleaning_runs():
    result = subprocess.run(
        [sys.executable, "code/pipeline_code/cleaning.py"],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    assert "Data loaded" in result.stdout

def test_analysis_runs():
    result = subprocess.run(
        [sys.executable, "code/pipeline_code/analysis.py"],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    assert "Menu classified!" in result.stdout

def test_locator_runs():
    result = subprocess.run(
        [sys.executable, "code/pipeline_code/locator.py"],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    assert "address" in result.stdout

