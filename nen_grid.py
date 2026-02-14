"""
Nen Energy Grid Navigator

A Hunter must navigate a grid where each cell contains positive energy.
Starting from top-left, goal is to reach bottom-right.
Rules:
- Can only move right or down
- Each cell visited must have STRICTLY MORE energy than the previous cell
"""


def can_reach_enemy(grid):
    """
    Determines if there exists a valid path from top-left to bottom-right
    following Nen Flow rules.
    
    Args:
        grid: 2D list of positive integers representing energy levels
        
    Returns:
        bool: True if a valid path exists, False otherwise
    """
    if not grid or not grid[0]:
        return False
    
    rows, cols = len(grid), len(grid[0])
    
    # Special case: single cell
    if rows == 1 and cols == 1:
        return True
    
    def dfs(row, col, prev_energy):
        """
        Depth-first search to find a valid path.
        
        Args:
            row: current row position
            col: current column position
            prev_energy: energy level of the previous cell
            
        Returns:
            bool: True if path to bottom-right exists from current position
        """
        # Base case: reached destination
        if row == rows - 1 and col == cols - 1:
            return True
        
        current_energy = grid[row][col]
        
        # Try moving right
        if col + 1 < cols and grid[row][col + 1] > current_energy:
            if dfs(row, col + 1, current_energy):
                return True
        
        # Try moving down
        if row + 1 < rows and grid[row + 1][col] > current_energy:
            if dfs(row + 1, col, current_energy):
                return True
        
        return False
    
    # Start from top-left cell
    return dfs(0, 0, grid[0][0])


def find_path(grid):
    """
    Finds and returns a valid path from top-left to bottom-right.
    
    Args:
        grid: 2D list of positive integers representing energy levels
        
    Returns:
        list: Path as list of (row, col) tuples, or None if no path exists
    """
    if not grid or not grid[0]:
        return None
    
    rows, cols = len(grid), len(grid[0])
    
    # Special case: single cell
    if rows == 1 and cols == 1:
        return [(0, 0)]
    
    def dfs(row, col, prev_energy, path):
        """
        DFS to find and return a valid path.
        
        Args:
            row: current row position
            col: current column position
            prev_energy: energy level of the previous cell
            path: current path taken
            
        Returns:
            list or None: Valid path if found, None otherwise
        """
        current_energy = grid[row][col]
        current_path = path + [(row, col)]
        
        # Base case: reached destination
        if row == rows - 1 and col == cols - 1:
            return current_path
        
        # Try moving right
        if col + 1 < cols and grid[row][col + 1] > current_energy:
            result = dfs(row, col + 1, current_energy, current_path)
            if result:
                return result
        
        # Try moving down
        if row + 1 < rows and grid[row + 1][col] > current_energy:
            result = dfs(row + 1, col, current_energy, current_path)
            if result:
                return result
        
        return None
    
    # Start from top-left cell
    return dfs(0, 0, grid[0][0], [])


def print_grid_with_path(grid, path=None):
    """
    Pretty print the grid with optional path highlighting.
    
    Args:
        grid: 2D list of positive integers
        path: Optional list of (row, col) tuples representing the path
    """
    if not grid:
        return
    
    path_set = set(path) if path else set()
    
    print("\nNen Energy Grid:")
    print("-" * (len(grid[0]) * 6))
    
    for i, row in enumerate(grid):
        row_str = ""
        for j, energy in enumerate(row):
            if (i, j) in path_set:
                row_str += f"[{energy:2d}] "
            else:
                row_str += f" {energy:2d}  "
        print(row_str)
    
    if path:
        print("\nPath (energy levels):", [grid[r][c] for r, c in path])
        print(f"Path coordinates: {path}")


# Test cases
if __name__ == "__main__":
    print("=" * 60)
    print("NEN ENERGY GRID NAVIGATOR")
    print("=" * 60)
    
    # Test Case 1: Simple valid path
    print("\n\nTest Case 1: Simple valid path")
    grid1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    print_grid_with_path(grid1)
    result1 = can_reach_enemy(grid1)
    path1 = find_path(grid1)
    print(f"Can reach enemy: {result1}")
    if path1:
        print_grid_with_path(grid1, path1)
    
    # Test Case 2: No valid path
    print("\n\nTest Case 2: No valid path (decreasing values)")
    grid2 = [
        [5, 4, 3],
        [2, 1, 0],
        [9, 8, 7]
    ]
    print_grid_with_path(grid2)
    result2 = can_reach_enemy(grid2)
    path2 = find_path(grid2)
    print(f"Can reach enemy: {result2}")
    if path2:
        print_grid_with_path(grid2, path2)
    
    # Test Case 3: Complex path required
    print("\n\nTest Case 3: Complex path required")
    grid3 = [
        [1, 5, 2],
        [3, 2, 8],
        [4, 6, 9]
    ]
    print_grid_with_path(grid3)
    result3 = can_reach_enemy(grid3)
    path3 = find_path(grid3)
    print(f"Can reach enemy: {result3}")
    if path3:
        print_grid_with_path(grid3, path3)
    
    # Test Case 4: Valid path exists
    print("\n\nTest Case 4: Specific valid path")
    grid4 = [
        [1, 3, 7],
        [2, 4, 6],
        [5, 8, 10]
    ]
    print_grid_with_path(grid4)
    result4 = can_reach_enemy(grid4)
    path4 = find_path(grid4)
    print(f"Can reach enemy: {result4}")
    if path4:
        print_grid_with_path(grid4, path4)
    
    # Test Case 5: Single cell grid
    print("\n\nTest Case 5: Single cell")
    grid5 = [[5]]
    print_grid_with_path(grid5)
    result5 = can_reach_enemy(grid5)
    path5 = find_path(grid5)
    print(f"Can reach enemy: {result5}")
    if path5:
        print_grid_with_path(grid5, path5)
    
    # Test Case 6: Larger grid
    print("\n\nTest Case 6: Larger grid")
    grid6 = [
        [1, 2, 5, 10],
        [3, 4, 6, 11],
        [7, 8, 9, 12],
        [13, 14, 15, 16]
    ]
    print_grid_with_path(grid6)
    result6 = can_reach_enemy(grid6)
    path6 = find_path(grid6)
    print(f"Can reach enemy: {result6}")
    if path6:
        print_grid_with_path(grid6, path6)
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)
