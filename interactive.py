"""
Interactive Nen Energy Grid Navigator

Run this script to test custom grids interactively.
"""

from nen_grid import can_reach_enemy, find_path, print_grid_with_path


def get_grid_from_user():
    """Get grid input from user."""
    print("\n" + "="*60)
    print("CREATE YOUR NEN ENERGY GRID")
    print("="*60)
    
    while True:
        try:
            rows = int(input("\nEnter number of rows: "))
            cols = int(input("Enter number of columns: "))
            if rows > 0 and cols > 0:
                break
            print("Please enter positive numbers!")
        except ValueError:
            print("Please enter valid integers!")
    
    print(f"\nEnter {rows}x{cols} grid values (positive integers):")
    print("You can enter all values in one line separated by spaces,")
    print("or enter row by row.\n")
    
    grid = []
    for i in range(rows):
        while True:
            try:
                row_input = input(f"Row {i+1}: ")
                row = [int(x) for x in row_input.split()]
                if len(row) != cols:
                    print(f"Please enter exactly {cols} values!")
                    continue
                if any(x <= 0 for x in row):
                    print("All values must be positive!")
                    continue
                grid.append(row)
                break
            except ValueError:
                print("Please enter valid integers separated by spaces!")
    
    return grid


def predefined_examples():
    """Show predefined example grids."""
    examples = [
        {
            'name': 'Simple Increasing Grid',
            'grid': [
                [1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]
            ]
        },
        {
            'name': 'Complex Path Required',
            'grid': [
                [1, 5, 2],
                [3, 2, 8],
                [4, 6, 9]
            ]
        },
        {
            'name': 'No Valid Path',
            'grid': [
                [5, 4, 3],
                [2, 1, 0],
                [9, 8, 7]
            ]
        },
        {
            'name': 'Zigzag Pattern',
            'grid': [
                [1, 10, 11],
                [2, 9, 12],
                [3, 4, 13]
            ]
        },
        {
            'name': 'Large Values',
            'grid': [
                [100, 200, 150],
                [110, 120, 300],
                [130, 140, 400]
            ]
        }
    ]
    
    print("\n" + "="*60)
    print("PREDEFINED EXAMPLES")
    print("="*60)
    
    for idx, example in enumerate(examples, 1):
        print(f"\n{idx}. {example['name']}")
    print(f"{len(examples) + 1}. Enter custom grid")
    print(f"{len(examples) + 2}. Exit")
    
    while True:
        try:
            choice = int(input(f"\nSelect option (1-{len(examples) + 2}): "))
            if 1 <= choice <= len(examples):
                return examples[choice - 1]['grid']
            elif choice == len(examples) + 1:
                return get_grid_from_user()
            elif choice == len(examples) + 2:
                return None
            else:
                print("Invalid choice!")
        except ValueError:
            print("Please enter a valid number!")


def analyze_grid(grid):
    """Analyze and display results for a grid."""
    print("\n" + "="*60)
    print("ANALYSIS RESULTS")
    print("="*60)
    
    # Show the grid
    print_grid_with_path(grid)
    
    # Check if path exists
    path_exists = can_reach_enemy(grid)
    print(f"\n{'✓' if path_exists else '✗'} Can reach enemy: {path_exists}")
    
    if path_exists:
        # Find and display the path
        path = find_path(grid)
        if path:
            print_grid_with_path(grid, path)
            
            # Show statistics
            energy_sequence = [grid[r][c] for r, c in path]
            print(f"\nPath Statistics:")
            print(f"  - Path length: {len(path)} cells")
            print(f"  - Total energy collected: {sum(energy_sequence)}")
            print(f"  - Starting energy: {energy_sequence[0]}")
            print(f"  - Final energy: {energy_sequence[-1]}")
            print(f"  - Energy increase: {energy_sequence[-1] - energy_sequence[0]}")
            
            # Verify strictly increasing
            is_increasing = all(energy_sequence[i] < energy_sequence[i+1] 
                              for i in range(len(energy_sequence)-1))
            print(f"  - Strictly increasing: {'✓' if is_increasing else '✗'}")
    else:
        print("\nNo valid path exists from top-left to bottom-right.")
        print("The grid structure prevents strictly increasing navigation.")


def main():
    """Main interactive loop."""
    print("="*60)
    print("          NEN ENERGY GRID NAVIGATOR")
    print("          Interactive Testing Mode")
    print("="*60)
    print("\nNavigate from top-left to bottom-right with")
    print("strictly increasing energy values!")
    
    while True:
        grid = predefined_examples()
        
        if grid is None:
            print("\nThank you for using Nen Energy Grid Navigator!")
            print("May your Nen flow strong! ⚡")
            break
        
        analyze_grid(grid)
        
        print("\n" + "="*60)
        input("Press Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting... May your Nen flow strong! ⚡")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please report this issue if it persists.")
