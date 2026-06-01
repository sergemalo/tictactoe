# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the game

```
python tictactoe.py
```

Requires Python 3.11+. No external dependencies.

## Architecture

Single-file project (`tictactoe.py`). Key functions:

- `make_board()` — returns a fresh 9-element list of `" "` strings (indices 0–8)
- `winner(board)` — checks `WINNING_LINES` triples; returns `"X"`, `"O"`, or `None`
- `is_draw(board)` — true when all cells filled and no winner
- `get_move(board, player)` — input loop that validates and returns a 0-based index
- `play()` — one full game: alternates X/O until win or draw
- `main()` — outer loop offering replay

Board positions are displayed to players as 1–9 (top-left to bottom-right) and converted to 0-based indices internally.
