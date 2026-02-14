# Nen Energy Grid Navigator 🎯

## Problem Statement

You are a Hunter navigating a Nen Energy Grid. Each cell of the grid contains a positive energy level. You start at the top-left cell and your goal is to reach the bottom-right cell to defeat a powerful enemy.

### Rules of Nen Flow

1. **Movement**: You can move only **right** or **down**
2. **Energy Accumulation**: Your Nen energy accumulates as you move through the grid
3. **Strict Increase**: At each step, your current accumulated energy must strictly increase (each step must give more power than the previous)
4. **Constraint**: You cannot step into a cell if it would not increase your total energy relative to the last step

### Objective

Determine if there exists a path from the top-left to the bottom-right following the Nen Flow rules.

## Solution Approach

### Algorithm: Depth-First Search (DFS)

The solution uses DFS to explore all possible paths from the top-left to the bottom-right of the grid.

**Key Insights:**
- Each cell we visit must have **strictly greater** energy than the previous cell
- We explore all valid paths recursively
- Time Complexity: O(2^(m+n)) in worst case, where m×n is the grid size
- Space Complexity: O(m+n) for recursion stack

### Implementation Details

```python
def can_reach_enemy(grid):
    """Returns True if a valid path exists, False otherwise"""
    # Uses DFS to explore paths where each cell has more energy than the previous
```

**Two main functions:**

1. **`can_reach_enemy(grid)`** - Returns boolean indicating if path exists
2. **`find_path(grid)`** - Returns the actual path coordinates if one exists

## Test Results

### Test Case 1: Simple Valid Path ✓
```
Grid:           Path Found:
 1   2   3      [1] [2] [3]
 4   5   6       4   5  [6]
 7   8   9       7   8  [9]

Path: 1 → 2 → 3 → 6 → 9
Result: True
```

### Test Case 2: No Valid Path ✗
```
Grid:
 5   4   3
 2   1   0
 9   8   7

Result: False (no strictly increasing path possible)
```

### Test Case 3: Complex Path ✓
```
Grid:           Path Found:
 1   5   2      [1]  5   2
 3   2   8      [3]  2   8
 4   6   9      [4] [6] [9]

Path: 1 → 3 → 4 → 6 → 9
Result: True
```

## Usage

### Running the Solution

```bash
python nen_grid.py
```

### Using in Your Code

```python
from nen_grid import can_reach_enemy, find_path

# Define your grid
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Check if path exists
if can_reach_enemy(grid):
    path = find_path(grid)
    print(f"Path found: {path}")
else:
    print("No valid path exists")
```

## Edge Cases Handled

- ✓ Empty grid
- ✓ Single cell grid (always returns True)
- ✓ No valid path exists
- ✓ Multiple possible paths (returns first found)
- ✓ Large grids

## Mathematical Analysis

Given a grid of size m × n:

- **Worst Case**: When all paths need to be explored → O(2^(m+n))
- **Best Case**: When path is found immediately → O(m+n)
- **Average Case**: Depends on grid structure and energy distribution

The constraint that energies must strictly increase significantly prunes the search space in practice.

## Optimization Possibilities

For very large grids, consider:

1. **Memoization**: Cache visited states to avoid recomputation
2. **Dynamic Programming**: Build solution bottom-up
3. **A* Search**: Use heuristics to guide search
4. **Pruning**: Early termination when impossible to reach goal

## Hunter × Hunter Reference 🎴

This problem is inspired by the Nen system from Hunter × Hunter, where:
- **Nen** is life energy that can be controlled
- Hunters must master their Nen flow
- Strategic navigation is crucial for survival

---

**Author**: Nen Grid Navigator System  
**Date**: February 14, 2026  
**Language**: Python 3.x
