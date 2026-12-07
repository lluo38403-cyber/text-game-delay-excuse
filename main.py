"""Entry writer for the One Line, One Excuse bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "We delayed the game again because the final boss kept crashing on Tuesdays, and honestly, so would you if your entire kingdom ran on a spreadsheet from 2019."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
