from typing import List

class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == ".":
                    empty.append((r, c))
                else:
                    rows[r].add(d)
                    cols[c].add(d)
                    boxes[(r // 3) * 3 + c // 3].add(d)

        def options(cell):
            r, c = cell
            used = rows[r] | cols[c] | boxes[(r // 3) * 3 + c // 3]
            return [d for d in "123456789" if d not in used]

        def backtrack():
            if not empty:
                return True

            # pick the cell with the fewest possible digits
            cell = min(empty, key=lambda x: len(options(x)))
            empty.remove(cell)
            r, c = cell
            b = (r // 3) * 3 + c // 3

            for d in options(cell):
                board[r][c] = d
                rows[r].add(d)
                cols[c].add(d)
                boxes[b].add(d)

                if backtrack():
                    return True

                board[r][c] = "."
                rows[r].remove(d)
                cols[c].remove(d)
                boxes[b].remove(d)

            empty.append(cell)
            return False

        backtrack()