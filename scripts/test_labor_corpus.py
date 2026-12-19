"""Compatibility entry point for scripts/tests/test_corpus_labor.py."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.tests.test_corpus_labor import (
    CourtSourceTests,
    LaborSnapshotTests,
    RepealAuthorityTests,
)


if __name__ == "__main__":
    unittest.main()
