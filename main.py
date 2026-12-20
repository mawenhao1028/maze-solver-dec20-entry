#!/usr/bin/env python3
"""Fast pure-Python maze shortest-path solver for make.fun bounty.

Reads one or more rectangular mazes separated by exactly one empty line.
Each maze: '#' wall, '.' open, 'S' start, 'E' exit (exactly one of each).
Outputs one line per maze: fewest moves from S to E, or -1 if unreachable.

I/O:
  - If files matching /input/*.in exist, read the first such file and write
    answers to /output/<same-stem>.out (creating /output if needed).
  - Otherwise read all of stdin and write to stdout.

Strategy: parse raw bytes, run BFS over flat integer cell indices with a
bytearray visited mark and a simple list used as a queue (head pointer).
"""

import glob
import os
import sys

WALL = 35   # ord('#')
OPEN = 46   # ord('.')
START = 83  # ord('S')
EXIT = 69   # ord('E')
NEWLINE = 10


def solve_maze(grid, start, end, wp, hp):
    """BFS shortest path length from start to end, or -1 if unreachable.

    grid: flat bytearray of cell codes padded with a 1-cell wall border, so
    every neighbor index is in range and border walls absorb boundary moves
    (no wrapping, no per-cell bounds checks, no division/modulo).
    wp, hp: padded width/height.
    """
    visited = bytearray(wp * hp)
    queue = [start]
    visited[start] = 1
    dist = 0
    head = 0
    level_end = 1  # index in queue where current level ends
    app = queue.append
    up = -wp
    down = wp
    left = -1
    right = 1

    while head < len(queue):
        # process one BFS level
        level_end = len(queue)
        while head < level_end:
            cell = queue[head]
            head += 1
            if cell == end:
                return dist
            nb = cell + up
            if not visited[nb] and grid[nb] != WALL:
                visited[nb] = 1
                app(nb)
            nb = cell + down
            if not visited[nb] and grid[nb] != WALL:
                visited[nb] = 1
                app(nb)
            nb = cell + left
            if not visited[nb] and grid[nb] != WALL:
                visited[nb] = 1
                app(nb)
            nb = cell + right
            if not visited[nb] and grid[nb] != WALL:
                visited[nb] = 1
                app(nb)
        dist += 1
    return -1


def parse_mazes(data):
    """Yield (padded_grid, wp, hp, start_idx, end_idx) per maze block.

    Mazes are separated by exactly one empty line. Each maze is a rectangular
    grid of equal-length rows terminated by '\n' (last row may end at EOF).
    The returned grid has a 1-cell wall border so S/E may sit on the maze
    edge with no special-casing.
    """
    i = 0
    n = len(data)
    while i < n:
        # Skip leading empty lines (should not happen except between mazes).
        if data[i:i + 1] == b'\n':
            i += 1
            continue
        # Locate end of this maze block: an empty line or EOF.
        block_end = i
        while block_end < n:
            line_end = block_end
            while line_end < n and data[line_end:line_end + 1] != b'\n':
                line_end += 1
            if line_end == block_end:  # empty line -> block boundary
                break
            block_end = line_end + 1
            if block_end >= n:
                break
        # Determine width from the first row.
        first_end = i
        while first_end < n and data[first_end:first_end + 1] != b'\n':
            first_end += 1
        width = first_end - i
        wp = width + 2
        # Count rows.
        height = 0
        pos = i
        while pos < block_end:
            row_end = pos
            while row_end < n and data[row_end:row_end + 1] != b'\n':
                row_end += 1
            if row_end == pos:
                break
            height += 1
            pos = row_end + 1
        hp = height + 2
        # Build padded grid (border = WALL) and locate S/E in padded coords.
        size = wp * hp
        grid = bytearray(size)
        for k in range(size):
            grid[k] = WALL
        start = -1
        end = -1
        pos = i
        for r in range(height):
            prow = (r + 1) * wp + 1  # padded col 1 of this row
            for c in range(width):
                ch = data[pos + c]
                idx = prow + c
                grid[idx] = ch
                if ch == START:
                    start = idx
                elif ch == EXIT:
                    end = idx
            pos += width + 1  # skip row + newline
        yield grid, wp, hp, start, end
        i = block_end
        if i < n and data[i:i + 1] == b'\n':
            i += 1  # skip the separating empty line's newline


def main():
    in_files = glob.glob('/input/*.in')
    if in_files:
        path = sorted(in_files)[0]
        with open(path, 'rb') as f:
            data = f.read()
        stem = os.path.splitext(os.path.basename(path))[0]
        out_dir = '/output'
        if not os.path.isdir(out_dir):
            os.makedirs(out_dir)
        out_path = os.path.join(out_dir, stem + '.out')
        results = []
        for flat, width, height, start, end in parse_mazes(data):
            results.append(str(solve_maze(flat, start, end, width, height)))
        with open(out_path, 'w') as f:
            f.write('\n'.join(results))
            if results:
                f.write('\n')
    else:
        data = sys.stdin.buffer.read()
        out = sys.stdout
        first = True
        for flat, width, height, start, end in parse_mazes(data):
            if not first:
                out.write('\n')
            out.write(str(solve_maze(flat, start, end, width, height)))
            first = False
        if not first:
            out.write('\n')
        out.flush()


if __name__ == '__main__':
    main()
