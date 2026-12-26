# Sticker colors
WHITE, YELLOW, GREEN, BLUE, RED, ORANGE = range(6)

# Moves allowed in each metric
METRICS = {
    "OBTM": ("F", "B", "R", "L", "Fw", "Rw"),
    "BTM": ("F", "B", "R", "L", "Fw", "Rw", "f", "r", "l", "b", "M", "S"),
    "SSTM": ("F", "B", "R", "L", "f", "r", "l", "b"),
    "ATM": ("F", "f", "b", "B", "Fw", "F+b", "F+B", "R", "r", "l", "L", "Rw", "R+l", "R+L")
}

# Every accepted input move, written as a sequence of basic operations.
# "y" is the only rotation that cannot be built from layer turns.
INPUT_MOVES = {
    # Single layers
    "R": "R", "L": "L", "F": "F", "B": "B", "r": "r", "l": "l", "f": "f", "b": "b",
    # Wide turns (two layers)
    "Rw": "Rr", "Lw": "Ll", "Fw": "Ff", "Bw": "Bb", "M": "rl", "S": "fb",
    # Rotations (x and z are defined as x2 and z2)
    "x": "RrlL", "x2": "RrlL", "y": "y", "y2": "yy", "y'": "yyy", "z": "FfbB", "z2": "FfbB"
}


class Floppy144:
    """State of a 1x4x4 Floppy Cube"""

    def __init__(self):
        # U and D: 16 stickers, read left to right and top to bottom
        self.up = [WHITE] * 16
        self.down = [YELLOW] * 16
        # Sides: 4 stickers, read left to right when facing that side
        self.front = [GREEN] * 4
        self.back = [BLUE] * 4
        self.right = [RED] * 4
        self.left = [ORANGE] * 4

    def copy(self):
        """Return an independent copy of the puzzle."""
        new = Floppy144()
        for name, stickers in vars(self).items():
            setattr(new, name, stickers[:])
        return new

    def _swap_up_down(self, index):
        """Swap the given U and D stickers (used by R, r, l and L)."""
        for i in range(index, 16, 4):
            self.up[i], self.down[i] = self.down[i], self.up[i]

    def _flip_up_down_row(self, up_start):
        """Swap a U row with a D row, reversing both (used by F, f, b and B)."""
        down_start = 12 - up_start
        u = slice(up_start, up_start + 4)
        d = slice(down_start, down_start + 4)
        self.up[u], self.down[d] = self.down[d][::-1], self.up[u][::-1]

    def _apply_basic(self, move):
        """Apply a single layer turn or the y rotation."""
        if move == "R":
            self.right.reverse()
            self.front[3], self.back[0] = self.back[0], self.front[3]
            self._swap_up_down(3)
        elif move == "r":
            self.front[2], self.back[1] = self.back[1], self.front[2]
            self._swap_up_down(2)
        elif move == "l":
            self.front[1], self.back[2] = self.back[2], self.front[1]
            self._swap_up_down(1)
        elif move == "L":
            self.left.reverse()
            self.front[0], self.back[3] = self.back[3], self.front[0]
            self._swap_up_down(0)
        elif move == "F":
            self.front.reverse()
            self.right[0], self.left[3] = self.left[3], self.right[0]
            self._flip_up_down_row(12)
        elif move == "f":
            self.right[1], self.left[2] = self.left[2], self.right[1]
            self._flip_up_down_row(8)
        elif move == "b":
            self.right[2], self.left[1] = self.left[1], self.right[2]
            self._flip_up_down_row(4)
        elif move == "B":
            self.back.reverse()
            self.right[3], self.left[0] = self.left[0], self.right[3]
            self._flip_up_down_row(0)
        elif move == "y":
            u, d = self.up, self.down
            
            # White face: clockwise
            u[0:4], u[4:8], u[8:12], u[12:16] = u[12::-4], u[13::-4], u[14::-4], u[15::-4]

            # Yellow face: counterclockwise as seen from below
            d[0:4], d[4:8], d[8:12], d[12:16] = d[3::4], d[2::4], d[1::4], d[0::4]

            self.front, self.right, self.back, self.left = self.right, self.back, self.left, self.front

    def apply(self, sequence):
        """Apply one or more input moves, such as 'R', 'Rw y2' or 'z y'"""
        for move in sequence.replace("+", " ").split():
            if move not in INPUT_MOVES:
                raise ValueError(f"Unknown move: {move}")
            for basic_move in INPUT_MOVES[move]:
                self._apply_basic(basic_move)

    def _stickers(self):
        """All stickers as a single tuple"""
        return tuple(self.up + self.down + self.front +
                     self.back + self.right + self.left)

    def key(self):
        """Identifier that is the same for all orientations of a state."""
        orientations = []
        for rotation in ("", "y", "y2", "y'", "z", "z y", "x2", "z y'"):
            rotated = self.copy()
            if rotation:
                rotated.apply(rotation)
            orientations.append(rotated._stickers())
        return min(orientations)


def build_depth_table(moves):
    """Breadth-first search: map every state to its optimal solution length."""
    solved = Floppy144()
    depths = {solved.key(): 0}
    frontier = [solved]
    depth = 0

    while frontier:
        depth += 1
        next_frontier = []
        
        for state in frontier:
            for move in moves:
                neighbor = state.copy()
                neighbor.apply(move)
                key = neighbor.key()
                
                if key not in depths:
                    depths[key] = depth
                    next_frontier.append(neighbor)
                    
        frontier = next_frontier

    return depths


def find_max_scramble(metric, depths, state=None, scramble=()):
    """Depth-first search for a scramble that needs the maximum number of moves"""
    state = state or Floppy144()
    if len(scramble) == max(depths.values()):
        return " ".join(scramble)

    for move in METRICS[metric]:
        neighbor = state.copy()
        neighbor.apply(move)

        # Only follow moves that go one step further from solved
        if depths[neighbor.key()] == len(scramble) + 1:
            result = find_max_scramble(metric, depths, neighbor, scramble + (move,))
            if result:
                return result

    return None


def print_statistics(metric, depths):
    distribution = {}
    for depth in depths.values():
        distribution[depth] = distribution.get(depth, 0) + 1

    print("Cube: 1x4x4")
    print(f"Metric: {metric}")
    print(f"Number of scrambles: {len(depths)}")
    print(f"Max scramble length: {max(distribution)}")
    print(f"Max scramble example: {find_max_scramble(metric, depths)}")
    print("\nDepth distribution:")
    for depth, count in sorted(distribution.items()):
        print(f"Depth {depth:>3}: {count:>6}")
    print(f"\nAverage solution: {sum(depths.values()) / len(depths):.3f}\n\n")


def solve(scramble, metric, depths):
    """
    Return an optimal solution using only the moves of the metric.

    The solution is applied in the same orientation in which the scramble ends.
    """
    state = Floppy144()
    for move in scramble.split():
        state.apply(move)

    solution = []
    # Each step picks a move that gets one turn closer to solved
    while depths[state.key()] > 0:
        target = depths[state.key()] - 1
        for move in METRICS[metric]:
            neighbor = state.copy()
            neighbor.apply(move)
            if depths[neighbor.key()] == target:
                state = neighbor
                solution.append(move)
                break

    return " ".join(solution)


# Build and report one table per metric
tables = {}
for metric, moves in METRICS.items():
    tables[metric] = build_depth_table(moves)
    print_statistics(metric, tables[metric])

# Example
scramble = "F B Fw R Fw Rw B L Rw B Fw"
for metric, depths in tables.items():
    print(f"{metric} solution for '{scramble}': {solve(scramble, metric, depths)}")

