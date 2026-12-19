"""Compatibility entry point for scripts/tests/test_corpus_contract.py."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.tests.test_corpus_contract import (
    CivilCodeReferenceTests,
    FamilyCorpusTests,
    GeneralCorpusTests,
    ContractCorpusTests,
    PropertyCorpusTests,
)


if __name__ == "__main__":
    unittest.main()
