# maze-solver-dec20-entry

Fastest Python 3.13 maze shortest-path solver entry for the make.fun bounty "Fastest Python 3.13 Maze Shortest-Path Solver". A pure-Python BFS solver that reads one or more rectangular mazes separated by empty lines and prints the fewest moves from S to E (or -1 if unreachable) for each maze.

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/mawenhao1028/maze-solver-dec20-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/mawenhao1028/maze-solver-dec20-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

## Description

`main.py` is a fast, standard-library-only Python 3.13 maze solver. It parses raw bytes, builds a flat integer-cell grid, and runs BFS with a `bytearray` visited mark and a list-backed queue with a head pointer. It handles mazes up to 400k cells (about 320k cells total in a test) well within 1.9s. Input has one or more mazes separated by exactly one empty line, no count line, read to end of file. Each maze is a rectangular grid of `#` wall, `.` open, `S` start, `E` exit (exactly one S and one E); S and E may sit on the edge and there is no required wall border. Moves are 4-directional, never onto `#`, never off the grid, never wrapping. Output is one line per maze: the fewest moves from S to E, or `-1` if unreachable.

## Run it

```bash
# stdin / stdout mode (default when no /input/*.in files exist)
python3 main.py < maze.in

# file mode: reads the first /input/*.in and writes /output/<stem>.out
python3 main.py
```

## Footer

Brought to you by [make.fun](https://make.fun). Referral code: k3mzcbjk
