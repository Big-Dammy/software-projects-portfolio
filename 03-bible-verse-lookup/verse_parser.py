"""Parse spoken/typed Bible references into structured form.

Handles the ways people actually say references while preaching:
"John 3:16", "John chapter 3 verse 16", "Luke 5-7" (= Luke 5:7),
"Psalm 23", "1 Corinthians 13:4", "first Corinthians thirteen verse four".
Returns None for ordinary speech that is not a reference.
"""
from __future__ import annotations
import re

BOOKS = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges",
  "Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles",
  "Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes",
  "Song of Solomon","Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel",
  "Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk",
  "Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John",
  "Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians",
  "Philippians","Colossians","1 Thessalonians","2 Thessalonians",
  "1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter",
  "2 Peter","1 John","2 John","3 John","Jude","Revelation"]
ALIASES = {"psalm": "Psalms", "song of songs": "Song of Solomon",
           "revelations": "Revelation", "acts of the apostles": "Acts"}
WORD_NUMBERS = {"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,
  "eight":8,"nine":9,"ten":10,"eleven":11,"twelve":12,"thirteen":13,
  "fourteen":14,"fifteen":15,"sixteen":16,"seventeen":17,"eighteen":18,
  "nineteen":19,"twenty":20,"thirty":30,"forty":40,"fifty":50,"sixty":60,
  "seventy":70,"eighty":80,"ninety":90,"hundred":100}
ORDINALS = {"first":"1","second":"2","third":"3"}

def _words_to_numbers(text):
    # "twenty three" -> 23, "thirteen" -> 13, simple two-word compounds
    tokens, out, i = text.split(), [], 0
    while i < len(tokens):
        t = tokens[i]
        if t in WORD_NUMBERS:
            val = WORD_NUMBERS[t]
            if val >= 20 and i + 1 < len(tokens) and WORD_NUMBERS.get(tokens[i+1], 99) < 10:
                val += WORD_NUMBERS[tokens[i+1]]; i += 1
            out.append(str(val))
        else:
            out.append(t)
        i += 1
    return " ".join(out)

def parse_reference(text):
    """Return {'book','chapter','verse'} or None."""
    if not text: return None
    t = " " + re.sub(r"[^a-z0-9: -]", " ", text.lower()).strip() + " "
    for word, digit in ORDINALS.items():
        t = t.replace(f" {word} ", f" {digit} ")
    t = _words_to_numbers(t.strip())
    # find the longest matching book name
    candidates = [(b.lower(), b) for b in BOOKS] + list(ALIASES.items())
    candidates.sort(key=lambda x: -len(x[0]))
    for name, canonical in candidates:
        m = re.search(r"(?<![a-z])" + re.escape(name) + r"(?![a-z])", t)
        if not m: continue
        rest = t[m.end():].strip()
        rest = re.sub(r"^(chapter|chap)\s+", "", rest)
        nums = re.findall(r"\d+", rest.split("verse")[0] if "verse" in rest else rest)
        verse = None
        if "verse" in rest:
            vm = re.search(r"verse\s+(\d+)", rest)
            if vm: verse = int(vm.group(1))
        if not nums:
            continue  # bare book mention, e.g. "John said to them"
        chapter = int(nums[0])
        if verse is None and len(nums) > 1:
            verse = int(nums[1])
        return {"book": canonical, "chapter": chapter, "verse": verse}
    return None

def format_reference(ref):
    if ref is None: return None
    base = f"{ref['book']} {ref['chapter']}"
    return base + (f":{ref['verse']}" if ref["verse"] else "")

if __name__ == "__main__":
    for s in ["John 3:16", "Luke 5-7", "Psalm twenty three",
              "first Corinthians thirteen verse four", "John said to them"]:
        print(s, "->", format_reference(parse_reference(s)))
