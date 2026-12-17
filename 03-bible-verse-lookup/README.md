# Bible Verse Reference Parser

Turns references as people actually say them into structured
`{book, chapter, verse}` data — the detection core of a church
presentation tool that listens while a pastor preaches and displays
the verse being mentioned.

Handles: `John 3:16`, `John chapter 3 verse 16`, `Luke 5-7`,
`Psalm twenty three`, `first Corinthians thirteen verse four`.
Ordinary speech (`John said to them`) correctly returns `None`.

## Run
```bash
python3 verse_parser.py
python3 -m unittest -v
```
Standard library only. Verse text itself is intentionally not bundled;
pair this parser with a public-domain translation (e.g. KJV) or a
licensed text provider.
