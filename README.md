# Crossword Forge

A crossword puzzle game developed using Python and Tkinter. Puzzles are procedurally generated on a **25 × 25** grid, featuring numbered clues, intersecting words, interactive controls, and local progress saving.

## Features

- Procedurally generated 25 × 25 crossword puzzles
- Intersecting Across and Down entries with numbered clues
- Cell selection through the board or clue panels
- Direct keyboard input and arrow-key navigation
- Direction switching between Across and Down
- Answer checking, individual letter hints, and full word reveals
- Puzzle completion tracking
- Elapsed-time counter with pause functionality
- Local puzzle saving and loading

## Requirements

- Python 3.10+
- Tkinter

No third-party packages are required. Tkinter comes with most standard Python installations, although some Linux distributions may require installing `python3-tk` separately.

## Run

```bash
python main.py
```

## Controls

| Key | Action |
| --- | --- |
| Letter keys | Enter letters into selected cells |
| Arrow keys | Navigate between adjacent open cells |
| Tab / Space | Switch between Across and Down |
| Backspace | Clear the current cell or move backward and clear |
| Delete | Clear the selected cell |
| Ctrl + N | Generate a new puzzle |
| Ctrl + S | Save the current puzzle |

## Save Data

Puzzle progress is stored locally in your home directory under the filename `.crossword_forge_save.json`.
