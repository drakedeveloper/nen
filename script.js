// Global state
let currentGrid = [];
let currentPath = null;
let isAnimating = false;

// Keyboard selection state (for game‑like movement)
let selectedRow = 0;
let selectedCol = 0;

// Predefined example grids
const examples = {
    1: {
        name: 'Simple Path',
        grid: [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
    },
    2: {
        name: 'Complex Path',
        grid: [
            [1, 5, 2],
            [3, 2, 8],
            [4, 6, 9]
        ]
    },
    3: {
        name: 'No Solution',
        grid: [
            [5, 4, 3],
            [2, 1, 6],
            [9, 8, 7]
        ]
    },
    4: {
        name: 'Zigzag Pattern',
        grid: [
            [1, 10, 11],
            [2, 9, 12],
            [3, 4, 13]
        ]
    },
    5: {
        name: 'Challenge',
        grid: [
            [1, 15, 3, 20],
            [2, 16, 4, 21],
            [10, 17, 8, 22],
            [11, 18, 9, 23]
        ]
    }
};

// Initialize with first example
window.onload = () => {
    loadExample(1);
};

// Load predefined example
function loadExample(num) {
    const example = examples[num];
    currentGrid = example.grid.map(row => [...row]);
    currentPath = null;
    selectedRow = 0;
    selectedCol = 0;
    renderGrid(false);
    clearResults();
}

// Create custom grid
function createCustomGrid() {
    const rows = parseInt(document.getElementById('rows').value);
    const cols = parseInt(document.getElementById('cols').value);
    
    if (rows < 1 || cols < 1 || rows > 10 || cols > 10) {
        alert('Please enter valid dimensions (1-10)');
        return;
    }
    
    // Create grid with incremental values as template
    currentGrid = [];
    for (let i = 0; i < rows; i++) {
        const row = [];
        for (let j = 0; j < cols; j++) {
            row.push(i * cols + j + 1);
        }
        currentGrid.push(row);
    }
    
    currentPath = null;
    selectedRow = 0;
    selectedCol = 0;
    renderGrid(true);
    clearResults();
}

// Render the grid
function renderGrid(editable = false) {
    const gridDisplay = document.getElementById('grid-display');
    const rows = currentGrid.length;
    const cols = currentGrid[0].length;
    
    gridDisplay.style.gridTemplateColumns = `repeat(${cols}, 1fr)`;
    gridDisplay.innerHTML = '';
    
    for (let i = 0; i < rows; i++) {
        for (let j = 0; j < cols; j++) {
            const cell = document.createElement('div');
            cell.className = 'cell';
            cell.dataset.row = i;
            cell.dataset.col = j;
            
            if (editable) {
                cell.classList.add('editable');
                const input = document.createElement('input');
                input.type = 'number';
                input.value = currentGrid[i][j];
                input.min = 1;
                input.onchange = (e) => {
                    const value = parseInt(e.target.value);
                    if (value > 0) {
                        currentGrid[i][j] = value;
                        currentPath = null;
                        clearResults();
                    }
                };
                cell.appendChild(input);
            } else {
                cell.textContent = currentGrid[i][j];
                // allow clicking on a cell to make it the selection
                cell.addEventListener('click', () => {
                    selectedRow = i;
                    selectedCol = j;
                    updateSelection();
                    updateSelectionInfo();
                });
            }
            
            gridDisplay.appendChild(cell);
        }
    }

    // keep selection in bounds and update display
    keepSelectionInBounds();
    updateSelection();
    updateSelectionInfo();
}

// DFS algorithm to find path
function findPathDFS(grid) {
    const rows = grid.length;
    const cols = grid[0].length;
    
    function dfs(row, col, prevEnergy, path) {
        const currentEnergy = grid[row][col];
        const currentPath = [...path, {row, col, energy: currentEnergy}];
        
        // Reached destination
        if (row === rows - 1 && col === cols - 1) {
            return currentPath;
        }
        
        // Try right
        if (col + 1 < cols && grid[row][col + 1] > currentEnergy) {
            const result = dfs(row, col + 1, currentEnergy, currentPath);
            if (result) return result;
        }
        
        // Try down
        if (row + 1 < rows && grid[row + 1][col] > currentEnergy) {
            const result = dfs(row + 1, col, currentEnergy, currentPath);
            if (result) return result;
        }
        
        return null;
    }
    
    return dfs(0, 0, grid[0][0], []);
}

// Find and display path
function findPath() {
    if (isAnimating) {
        alert('Animation in progress. Please wait...');
        return;
    }
    
    currentPath = findPathDFS(currentGrid);
    
    if (currentPath) {
        displayPath();
        showResults(true);
    } else {
        clearPath();
        showResults(false);
    }
}

// Display path on grid
function displayPath() {
    const cells = document.querySelectorAll('.cell');
    cells.forEach(cell => {
        cell.classList.remove('cell-start', 'cell-end', 'cell-path', 'cell-current');
        cell.removeAttribute('data-step');
    });
    
    if (!currentPath) return;
    
    currentPath.forEach((step, index) => {
        const cell = document.querySelector(`[data-row="${step.row}"][data-col="${step.col}"]`);
        if (!cell) return;
        
        if (index === 0) {
            cell.classList.add('cell-start');
            cell.setAttribute('data-step', '1');
        } else if (index === currentPath.length - 1) {
            cell.classList.add('cell-end');
            cell.setAttribute('data-step', currentPath.length);
        } else {
            cell.classList.add('cell-path');
            cell.setAttribute('data-step', index + 1);
        }
    });
}

// Clear path highlighting
function clearPath() {
    const cells = document.querySelectorAll('.cell');
    cells.forEach(cell => {
        cell.classList.remove('cell-start', 'cell-end', 'cell-path', 'cell-current');
        cell.removeAttribute('data-step');
    });
}

// Animate path step by step
async function animatePath() {
    if (!currentPath) {
        alert('Please find a path first!');
        return;
    }
    
    if (isAnimating) {
        return;
    }
    
    isAnimating = true;
    clearPath();
    
    for (let i = 0; i < currentPath.length; i++) {
        const step = currentPath[i];
        const cell = document.querySelector(`[data-row="${step.row}"][data-col="${step.col}"]`);
        
        if (i > 0) {
            const prevCell = document.querySelector(`[data-row="${currentPath[i-1].row}"][data-col="${currentPath[i-1].col}"]`);
            prevCell.classList.remove('cell-current');
            if (i === 1) {
                prevCell.classList.add('cell-start');
            } else {
                prevCell.classList.add('cell-path');
            }
        }
        
        cell.classList.add('cell-current');
        cell.setAttribute('data-step', i + 1);
        
        await sleep(500);
    }
    
    // Final cell becomes end
    const lastCell = document.querySelector(`[data-row="${currentPath[currentPath.length-1].row}"][data-col="${currentPath[currentPath.length-1].col}"]`);
    lastCell.classList.remove('cell-current');
    lastCell.classList.add('cell-end');
    
    isAnimating = false;
}

// Sleep utility
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Show results panel
function showResults(success) {
    const resultContent = document.getElementById('result-content');
    
    if (success) {
        const energySequence = currentPath.map(s => s.energy);
        const totalEnergy = energySequence.reduce((a, b) => a + b, 0);
        const startEnergy = energySequence[0];
        const endEnergy = energySequence[energySequence.length - 1];
        
        resultContent.innerHTML = `
            <p class="success">✓ Path Found!</p>
            <div class="stat">
                <span class="stat-label">Path Length:</span>
                <span class="stat-value">${currentPath.length} cells</span>
            </div>
            <div class="stat">
                <span class="stat-label">Energy Sequence:</span>
                <span class="stat-value">${energySequence.join(' → ')}</span>
            </div>
            <div class="stat">
                <span class="stat-label">Total Energy:</span>
                <span class="stat-value">${totalEnergy}</span>
            </div>
            <div class="stat">
                <span class="stat-label">Start Energy:</span>
                <span class="stat-value">${startEnergy}</span>
            </div>
            <div class="stat">
                <span class="stat-label">Final Energy:</span>
                <span class="stat-value">${endEnergy}</span>
            </div>
            <div class="stat">
                <span class="stat-label">Energy Gain:</span>
                <span class="stat-value">+${endEnergy - startEnergy}</span>
            </div>
        `;
    } else {
        resultContent.innerHTML = `
            <p class="failure">✗ No Valid Path</p>
            <p style="margin-top: 10px; color: #6b7280;">
                No path exists from top-left to bottom-right that maintains 
                strictly increasing energy values.
            </p>
        `;
    }
}

// Clear results
function clearResults() {
    const resultContent = document.getElementById('result-content');
    resultContent.innerHTML = '<p class="hint">Load a grid and click "Find Path" to see results!</p>';
}

// --- keyboard navigation helpers ---

// keep selection indices within current grid boundaries
function keepSelectionInBounds() {
    const rows = currentGrid.length;
    const cols = currentGrid[0].length;
    if (selectedRow >= rows) selectedRow = rows - 1;
    if (selectedCol >= cols) selectedCol = cols - 1;
    if (selectedRow < 0) selectedRow = 0;
    if (selectedCol < 0) selectedCol = 0;
}

// highlight the currently selected cell and optionally update info display
function updateSelection() {
    document.querySelectorAll('.cell').forEach(c => c.classList.remove('cell-selected'));
    const sel = document.querySelector(`[data-row="${selectedRow}"][data-col="${selectedCol}"]`);
    if (sel) sel.classList.add('cell-selected');
}

function updateSelectionInfo() {
    const info = document.getElementById('selection-info');
    if (!info) return;
    const val = currentGrid[selectedRow] ? currentGrid[selectedRow][selectedCol] : '';
    info.textContent = `Selected: (${selectedRow + 1}, ${selectedCol + 1}) Energy: ${val}`;
}

// handle arrow keys
window.addEventListener('keydown', e => {
    if (currentGrid.length === 0) return; // nothing to move
    switch (e.key) {
        case 'ArrowUp':
            selectedRow--;
            break;
        case 'ArrowDown':
            selectedRow++;
            break;
        case 'ArrowLeft':
            selectedCol--;
            break;
        case 'ArrowRight':
            selectedCol++;
            break;
        default:
            return; // ignore other keys
    }
    keepSelectionInBounds();
    updateSelection();
    updateSelectionInfo();
    e.preventDefault();
});
function resetGrid() {
    currentPath = null;
    clearPath();
    clearResults();
    // reset selection too
    selectedRow = 0;
    selectedCol = 0;
    renderGrid(false);
}
