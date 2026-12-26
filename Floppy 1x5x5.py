# Sticker colors
WHITE, YELLOW, GREEN, BLUE, RED, ORANGE = range(6)

# Moves allowed in each metric
METRICS = {
    #"OBTM": ("F", "B", "R", "L", "Fw", "Rw", "Bw", "Lw"),
    #"BTM": ("F", "B", "R", "L", "Fw", "Rw", "Bw", "Lw", "f", "b", "r", "l", "m", "s", "rm", "lm", "fs", "bs", "M", "S"),
    "SSTM": ("F", "B", "R", "L", "f", "b", "r", "l", "m", "s"),
    "ATM": ("R", "r", "m", "l", "L",
            "Rw", "R+m", "R+l", "M", "rm", "r+l", "r+L", "lm", "m+L", "Lw",
            "F", "f", "s", "b", "B",
            "Fw", "F+s", "F+b", "S", "fs", "f+b", "f+B", "bs", "s+B", "Bw",)
}

# Every accepted input move, written as a sequence of basic operations.
# "y" is the only rotation that cannot be built from layer turns.
INPUT_MOVES = {
    # Single layers
    "R": "R", "L": "L", "F": "F", "B": "B", "r": "r", "l": "l", "f": "f", "b": "b", "m": "m", "s": "s",
    # Wide turns (two layers)
    "Rw": "Rr", "Lw": "Ll", "Fw": "Ff", "Bw": "Bb", "rm": "rm", "lm": "lm", "fs": "fs", "bs": "bs",
    # Wide turns (three layers)
    "M": "rml", "S": "fsb",
    # Rotations (x and z are defined as x2 and z2)
    "x": "RrmlL", "x2": "RrmlL", "y": "y", "y2": "yy", "y'": "yyy", "z": "FfsbB", "z2": "FfsbB"
}


class Floppy155:
    """State of a 1x5x5 Floppy Cube"""

    def __init__(self):
        # U and D: 25 stickers, read left to right and top to bottom
        self.up = [WHITE] * 25
        self.down = [YELLOW] * 25
        # Sides: 5 stickers, read left to right when facing that side
        self.front = [GREEN] * 5
        self.back = [BLUE] * 5
        self.right = [RED] * 5
        self.left = [ORANGE] * 5

    def copy(self):
        """Return an independent copy of the puzzle."""
        new = Floppy155()
        for name, stickers in vars(self).items():
            setattr(new, name, stickers[:])
        return new

    def _swap_up_down(self, index):
        """Swap the given U and D stickers (used by R, r, m, l and L)."""
        for i in range(index, 25, 5):
            self.up[i], self.down[i] = self.down[i], self.up[i]

    def _flip_up_down_row(self, up_start):
        """Swap a U row with a D row, reversing both (used by F, f, s, b and B)."""
        down_start = 20 - up_start
        u = slice(up_start, up_start + 5)
        d = slice(down_start, down_start + 5)
        self.up[u], self.down[d] = self.down[d][::-1], self.up[u][::-1]

    def _apply_basic(self, move):
        """Apply a single layer turn or the y rotation."""
        if move == "R":
            self.right.reverse()
            self.front[4], self.back[0] = self.back[0], self.front[4]
            self._swap_up_down(4)
        elif move == "r":
            self.front[3], self.back[1] = self.back[1], self.front[3]
            self._swap_up_down(3)
        elif move == "m":
            self.front[2], self.back[2] = self.back[2], self.front[2]
            self._swap_up_down(2)
        elif move == "l":
            self.front[1], self.back[3] = self.back[3], self.front[1]
            self._swap_up_down(1)
        elif move == "L":
            self.left.reverse()
            self.front[0], self.back[4] = self.back[4], self.front[0]
            self._swap_up_down(0)
        elif move == "F":
            self.front.reverse()
            self.right[0], self.left[4] = self.left[4], self.right[0]
            self._flip_up_down_row(20)
        elif move == "f":
            self.right[1], self.left[3] = self.left[3], self.right[1]
            self._flip_up_down_row(15)
        elif move == "s":
            self.right[2], self.left[2] = self.left[2], self.right[2]
            self._flip_up_down_row(10)
        elif move == "b":
            self.right[3], self.left[1] = self.left[1], self.right[3]
            self._flip_up_down_row(5)
        elif move == "B":
            self.back.reverse()
            self.right[4], self.left[0] = self.left[0], self.right[4]
            self._flip_up_down_row(0)
        elif move == "y":
            u, d = self.up, self.down
            
            # White face: clockwise
            u[0:5], u[5:10], u[10:15], u[15:20], u[20:25] = u[20::-5], u[21::-5], u[22::-5], u[23::-5], u[24::-5]

            # Yellow face: counterclockwise as seen from below
            d[0:5], d[5:10], d[10:15], d[15:20], d[20:25] = d[4::5], d[3::5], d[2::5], d[1::5], d[0::5]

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
    solved = Floppy155()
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

                    if len(depths)%265_420 == 0:
                        print(f"Computed {int(100*len(depths)/2_654_208)+1}%")
                    
        frontier = next_frontier

    return depths


def find_max_scramble(metric, depths, state=None, scramble=()):
    """Depth-first search for a scramble that needs the maximum number of moves"""
    state = state or Floppy155()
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

    print("Cube: 1x5x5")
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
    state = Floppy155()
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

