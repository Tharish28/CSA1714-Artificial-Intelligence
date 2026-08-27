import heapq
class PuzzleState:
    def __init__(self, board, g=0, parent=None):
        self.board = board
        self.g = g  # Path cost from start node
        self.h = self._manhattan_distance()  # Heuristic cost to goal
        self.f = self.g + self.h
        self.parent = parent
    def _manhattan_distance(self):
        # Target position map for goal state: 1-8 in order, 0 at the end
        goal_positions = {
            1: (0, 0), 2: (0, 1), 3: (0, 2),
            4: (1, 0), 5: (1, 1), 6: (1, 2),
            7: (2, 0), 8: (2, 1), 0: (2, 2)
        }
        dist = 0
        for r in range(3):
            for c in range(3):
                val = self.board[r][c]
                if val != 0:
                    tr, tc = goal_positions[val]
                    dist += abs(r - tr) + abs(c - tc)
        return dist
    def get_neighbors(self):
        neighbors = []
        # Locate blank tile (0)
        r, c = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == 0][0]
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_board = [row[:] for row in self.board]
                new_board[r][c], new_board[nr][nc] = new_board[nr][nc], new_board[r][c]
                neighbors.append(PuzzleState(new_board, self.g + 1, self))
        return neighbors
    def __lt__(self, other):
        return self.f < other.f
def solve_8_puzzle(initial_board):
    start_state = PuzzleState(initial_board)
    open_set = []
    heapq.heappush(open_set, start_state)
    visited = set()
    while open_set:
        current = heapq.heappop(open_set)
        board_tuple = tuple(tuple(row) for row in current.board)
        if board_tuple in visited:
            continue
        visited.add(board_tuple)
        if current.h == 0:
            path = []
            while current:
                path.append(current.board)
                current = current.parent
            return path[::-1]
        for neighbor in current.get_neighbors():
            if tuple(tuple(row) for row in neighbor.board) not in visited:
                heapq.heappush(open_set, neighbor)
    return None
# --- Example Execution ---
initial_state = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]
steps = solve_8_puzzle(initial_state)
print(f"Total moves to solve: {len(steps) - 1}\n")
for idx, board in enumerate(steps):
    print(f"Step {idx}:")
    for row in board:
        print(row)
    print()
