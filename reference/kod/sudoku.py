def solve_sudoku(board):
    rows = [set() for _ in range(9)]; cols = [set() for _ in range(9)]; boxes = [set() for _ in range(9)]; empty = []
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v == 0:
                empty.append((r, c)); continue
            b = r // 3 * 3 + c // 3
            if v in rows[r] or v in cols[c] or v in boxes[b]:
                return False
            rows[r].add(v); cols[c].add(v); boxes[b].add(v)
    def go(i):
        if i == len(empty):
            return True
        r, c = empty[i]; b = r // 3 * 3 + c // 3
        for v in range(1, 10):
            if v not in rows[r] and v not in cols[c] and v not in boxes[b]:
                board[r][c] = v; rows[r].add(v); cols[c].add(v); boxes[b].add(v)
                if go(i + 1):
                    return True
                board[r][c] = 0; rows[r].discard(v); cols[c].discard(v); boxes[b].discard(v)
        return False
    return go(0)
