#!/usr/bin/env python3
# Jeandel-Rao 11-tile aperiodic Wang set, T' (Figure 4, 4 colors)
# source: framagit.org/mrao/small-wang-tile-sets  src/11tiles.cpp
#   set 1 = "3331 3111 3122 1102 1022 0010 0321 1323 3011 2210 2202"
# encoding (from add() + tile_t): 4 chars = (west, east, south, north)
#   char0=west char1=east char2=south char3=north
# T' = T (set0, 5 colors) with vertical color 4 collapsed to 0 (paper sec 4)

RAW = "3331 3111 3122 1102 1022 0010 0321 1323 3011 2210 2202"
TILES = [tuple(int(c) for c in g) for g in RAW.split()]   # (w,e,s,n)
assert len(TILES) == 11


def colors():
    ws = {t[0] for t in TILES}; es = {t[1] for t in TILES}
    ss = {t[2] for t in TILES}; ns = {t[3] for t in TILES}
    return ws, es, ss, ns


def grow(W, H, seed_first=True):
    """backtracking tiler. place row-major. cell (x,y) constrained by
    west color = east of (x-1,y), south color = north of (x,y-1)."""
    grid = [[None]*W for _ in range(H)]

    def ok(x, y, t):
        if x > 0 and grid[y][x-1][1] != t[0]:   # west neighbor east == my west
            return False
        if y > 0 and grid[y-1][x][3] != t[2]:   # south neighbor north == my south
            return False
        return True

    # candidate tiles per cell, index by (west_needed, south_needed)
    def cands(x, y):
        w = grid[y][x-1][1] if x > 0 else None
        s = grid[y-1][x][3] if y > 0 else None
        out = []
        for t in TILES:
            if w is not None and t[0] != w: continue
            if s is not None and t[2] != s: continue
            out.append(t)
        return out

    def solve(i):
        if i == W*H:
            return True
        x, y = i % W, i // W
        for t in cands(x, y):
            grid[y][x] = t
            if solve(i+1):
                return True
            grid[y][x] = None
        return False

    if solve(0):
        return grid
    return None


if __name__ == '__main__':
    ws, es, ss, ns = colors()
    print('tiles:', len(TILES))
    print('W colors', sorted(ws), 'E', sorted(es))
    print('S colors', sorted(ss), 'N', sorted(ns))
    print('all colors', sorted(ws | es | ss | ns))
    for W, H in [(16, 16)]:
        g = grow(W, H)
        print(f'patch {W}x{H}:', 'OK' if g else 'FAILED')
        if g:
            # write coords for svg: each cell -> tile index
            idx = {t: i for i, t in enumerate(TILES)}
            with open(f'/home/yuzuki/yuzuki/home/projects/jr_patch_{W}.txt', 'w') as f:
                for row in g:
                    f.write(' '.join(str(idx[t]) for t in row) + '\n')
            break
