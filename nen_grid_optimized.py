"""
Optimized Nen Energy Grid Navigator with Memoization

This version uses dynamic programming with memoization to improve performance
on larger grids by avoiding recomputation of already-explored states.
"""


def can_reach_enemy_optimized(grid):
    """
    Optimized version using memoization to cache results.
    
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
    
    # Memoization cache: (row, col, prev_energy) -> bool
    memo = {}
    
    def dfs(row, col, prev_energy):
        """
        DFS with memoization.
        
        Args:
            row: current row position
            col: current column position
            prev_energy: energy level of the previous cell
            
        Returns:
            bool: True if path to bottom-right exists from current position
        """
        # Check memo cache
        state = (row, col, prev_energy)
        if state in memo:
            return memo[state]
        
        # Base case: reached destination
        if row == rows - 1 and col == cols - 1:
            memo[state] = True
            return True
        
        current_energy = grid[row][col]
        result = False
        
        # Try moving right
        if col + 1 < cols and grid[row][col + 1] > current_energy:
            if dfs(row, col + 1, current_energy):
                result = True
        
        # Try moving down (only if right didn't succeed)
        if not result and row + 1 < rows and grid[row + 1][col] > current_energy:
            if dfs(row + 1, col, current_energy):
                result = True
        
        memo[state] = result
        return result
    
    # Start from top-left cell
    return dfs(0, 0, grid[0][0])


def can_reach_enemy_dp(grid):
    """
    Dynamic Programming approach: checks all possible minimum values
    that could lead to each cell.
    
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
    
    # dp[i][j] = set of possible previous energy values that can reach cell (i,j)
    dp = [[set() for _ in range(cols)] for _ in range(rows)]
    
    # Starting cell - we use -1 as a sentinel to indicate the start
    # (since all energies are positive)
    dp[0][0].add(-1)
    
    # Fill the DP table
    for i in range(rows):
        for j in range(cols):
            if not dp[i][j]:
                continue
            
            current_energy = grid[i][j]
            
            # Try moving right
            if j + 1 < cols and grid[i][j + 1] > current_energy:
                # We can reach (i, j+1) from (i, j)
                # The previous energy when arriving at (i, j+1) would be current_energy
                for prev in dp[i][j]:
                    if prev < current_energy:  # Valid transition
                        dp[i][j + 1].add(current_energy)
            
            # Try moving down
            if i + 1 < rows and grid[i + 1][j] > current_energy:
                # We can reach (i+1, j) from (i, j)
                for prev in dp[i][j]:
                    if prev < current_energy:  # Valid transition
                        dp[i + 1][j].add(current_energy)
    
    # Check if we can reach the bottom-right cell
    return len(dp[rows - 1][cols - 1]) > 0


import time


def benchmark_algorithms(grid, name):
    """
    Benchmark different algorithms on the same grid.
    
    Args:
        grid: 2D list of positive integers
        name: Name of the test case
    """
    from nen_grid import can_reach_enemy
    
    print(f"\n{'='*60}")
    print(f"Benchmarking: {name}")
    print(f"Grid size: {len(grid)} x {len(grid[0])}")
    print(f"{'='*60}")
    
    # Test basic DFS
    start = time.time()
    result1 = can_reach_enemy(grid)
    time1 = time.time() - start
    print(f"Basic DFS:           {result1:5} | Time: {time1*1000:.4f} ms")
    
    # Test memoized DFS
    start = time.time()
    result2 = can_reach_enemy_optimized(grid)
    time2 = time.time() - start
    print(f"Memoized DFS:        {result2:5} | Time: {time2*1000:.4f} ms")
    
    # Test DP approach
    start = time.time()
    result3 = can_reach_enemy_dp(grid)
    time3 = time.time() - start
    print(f"Dynamic Programming: {result3:5} | Time: {time3*1000:.4f} ms")
    
    # Verify all give same result
    assert result1 == result2 == result3, "Results don't match!"
    
    # Calculate speedup
    if time1 > 0:
        speedup_memo = time1 / time2 if time2 > 0 else float('inf')
        speedup_dp = time1 / time3 if time3 > 0 else float('inf')
        print(f"\nSpeedup (Memoized): {speedup_memo:.2f}x")
        print(f"Speedup (DP):       {speedup_dp:.2f}x")


if __name__ == "__main__":
    print("=" * 60)
    print("OPTIMIZED NEN ENERGY GRID NAVIGATOR")
    print("=" * 60)
    
    # Small grids
    grid1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    benchmark_algorithms(grid1, "Small Grid (3x3)")
    
    # Medium grid
    grid2 = [
        [1, 2, 5, 10, 15],
        [3, 4, 6, 11, 16],
        [7, 8, 9, 12, 17],
        [13, 14, 18, 19, 20],
        [21, 22, 23, 24, 25]
    ]
    benchmark_algorithms(grid2, "Medium Grid (5x5)")
    
    # Larger grid with increasing values
    size = 8
    grid3 = [[i * size + j + 1 for j in range(size)] for i in range(size)]
    benchmark_algorithms(grid3, f"Large Grid ({size}x{size})")
    
    # Challenging grid (random-like values)
    grid4 = [
        [1, 15, 3, 20, 5],
        [2, 16, 4, 21, 6],
        [10, 17, 8, 22, 12],
        [11, 18, 9, 23, 13],
        [14, 19, 24, 25, 26]
    ]
    benchmark_algorithms(grid4, "Challenging Grid (5x5)")
    
    # Grid with no solution
    grid5 = [
        [10, 9, 8],
        [7, 6, 5],
        [4, 3, 2]
    ]
    benchmark_algorithms(grid5, "No Solution Grid (3x3)")
    
    print("\n" + "=" * 60)
    print("All benchmarks completed!")
    print("=" * 60)
