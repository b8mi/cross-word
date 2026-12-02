# Crossword Forge

A desktop crossword puzzle game built with Python and Tkinter. Each generated board uses a **25 × 25** grid, with intersecting across and down entries, numbered starts, clues, keyboard navigation, hints, a timer, and local save/load.

## Features

- Procedurally generated 25 × 25 crossword boards
- Intersecting across and down words with numbered clue lists
- Select cells with the mouse or select entries from the clue panels
- Type answers directly into the board
- Arrow-key navigation and Tab/Space direction switching
- Check the current answer, reveal one letter, or reveal a full word
- Completion tracking, elapsed-time counter, and pause
- Save and load the current puzzle locally

## Requirements

- Python 3.10 or newer
- Tkinter (included with most standard Python installations)

## Run

```bash
python main.py
```

No third-party packages are required. On some Linux distributions, Tkinter may need to be installed separately (for example, `python3-tk`).

## Controls

| Input | Action |
|---|---|
| Letter key | Enter a letter |
| Arrow keys | Move to an adjacent open cell |
| Tab or Space | Switch Across / Down |
| Backspace | Clear current cell, or move back and clear |
| Delete | Clear current cell |
| Ctrl + S | Save |
| Ctrl + N | New puzzle |

## Save location

The save file is stored in your home directory as `.crossword_forge_save.json`.
