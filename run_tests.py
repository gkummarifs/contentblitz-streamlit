"""Run regression tests (same logic as notebook Cells 13-14)."""

# from contentblitz.tests import run_tests, TEST_CASES

# if __name__ == "__main__":
#     passed = run_tests()
#     print(f"✅ Passed {passed}/{len(TEST_CASES)} tests")

"""
Standalone test runner.

Runs the test suite defined in contentblitz/tests.py
"""

from contentblitz.tests import run_tests, TEST_CASES
from contentblitz.config import SETTINGS
from dotenv import load_dotenv
import shutil
import os


# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv(override=True)

# --------------------------------------------------
# Optional: Clear cache before tests
# --------------------------------------------------
if os.path.exists("cache"):
    shutil.rmtree("cache", ignore_errors=True)


# --------------------------------------------------
# Execute Tests
# --------------------------------------------------
if __name__ == "__main__":
    print(f"🤖 Using OpenAI model: {SETTINGS.openai_model}")
    print("🚀 Running Test Suite...\n")

    passed = run_tests()

    print(f"\n✅ Passed {passed}/{len(TEST_CASES)} tests")