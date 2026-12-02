import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import chat_with_pdf as m
class T(unittest.TestCase):
    def test_cites_page(self):
        pdf = m.PdfChat()
        pdf.add_page(1, "Cats sleep often.")
        pdf.add_page(2, "Embeddings live in a vector index.")
        hit = pdf.ask("Where do embeddings live?")
        self.assertEqual(hit["page"], 2)
        self.assertIn("vector index", hit["answer"])
    def test_miss(self):
        pdf = m.PdfChat(); pdf.add_page(1, "Cats sleep often.")
        with self.assertRaises(LookupError):
            pdf.ask("quantum payroll")
    def test_bad_page(self):
        with self.assertRaises(ValueError):
            m.PdfChat().add_page(0, "x")
