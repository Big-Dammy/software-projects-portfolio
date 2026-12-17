# File Automation Utility

Organises a messy folder into Images / Documents / Audio / Video /
Archives / Code / Other, and finds duplicate files by content hash.

Safe by design: **dry-run by default** — it prints what it would move
and only moves files with `--apply`.

## Run
```bash
python3 file_organiser.py ~/Downloads            # preview
python3 file_organiser.py ~/Downloads --apply    # do it
python3 file_organiser.py ~/Downloads --duplicates
python3 -m unittest -v
```
Standard library only.
