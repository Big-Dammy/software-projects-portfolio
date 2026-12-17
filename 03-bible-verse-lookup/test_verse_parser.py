import unittest
from verse_parser import parse_reference, format_reference

class TestParser(unittest.TestCase):
    def check(self, text, expected):
        self.assertEqual(format_reference(parse_reference(text)), expected)
    def test_colon_form(self): self.check("John 3:16", "John 3:16")
    def test_chapter_verse_words(self): self.check("John chapter 3 verse 16", "John 3:16")
    def test_dash_form(self): self.check("Luke 5-7", "Luke 5:7")
    def test_psalm_singular(self): self.check("Psalm 23", "Psalms 23")
    def test_spoken_numbers(self): self.check("Psalm twenty three", "Psalms 23")
    def test_ordinal_book(self):
        self.check("first Corinthians thirteen verse four", "1 Corinthians 13:4")
    def test_bare_mention_is_none(self):
        self.assertIsNone(parse_reference("John said to them"))
    def test_ordinary_speech(self):
        self.assertIsNone(parse_reference("we thank God for today"))
if __name__ == "__main__": unittest.main()
