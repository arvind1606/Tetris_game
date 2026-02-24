# High Level Design (HLD) - Python Tetris

## 1. Introduction
This document outlines the high-level design for a classic Tetris game implemented in Python using the Pygame library. The goal is to provide a clear understanding of the system's architecture, components, and core logic.

## 2. System Architecture
The system follows a simple procedural architecture with object-oriented elements for managing game pieces.

```mermaid
graph TD
    A[Main Game Loop - main.py] --> B[Input Handling]
    A --> C[Game Logic]
    A --> D[Rendering]
    C --> E[Collision Detection]
    C --> F[Line Clearing]
    C --> G[Tetromino Management]
    G --> H[tetrominoes.py]
    D --> I[Pygame Display]
```

## 3. Component Design

### 3.1 `main.py`
This is the entry point of the application. It manages the global game state and coordinates all other components.
- **Game State**: Tracks the current piece, next piece, game board, score, and gravity timing.
- **Main Loop**: Executes at 60 FPS, handling input, updates, and drawing.
- **Collision Detection**: A critical function that prevents pieces from moving through boundaries or other blocks.
- **Line Clearing**: Checks for full rows and updates the board and score.

### 3.2 `tetrominoes.py`
This module handles the definition and behavior of the Tetris pieces.
- **Shapes & Colors**: Stores the grid representations and RGB values for each of the 7 standard pieces.
- **`Tetromino` Class**: 
    - Encapsulates the state of a single piece (shape, color, position).
    - Provides a `rotate` method using matrix transposition.

## 4. Data Structures

### 4.1 Game Board
Represented as a 2D list (grid) of size `ROWS x COLS` (20x10).
- Empty cells are represented by `0`.
- Occupied cells store the `RGB color tuple` of the block that settled there.

### 4.2 Tetromino Representation
Each piece is a nested list representing a small grid (e.g., 3x2 or 4x1). The values are binary (1 for block, 0 for empty space).

## 5. Key Algorithms

### 5.1 Collision Detection
Before any move (left, right, down) or rotation, the system "previews" the new position. It iterates through the tetromino's grid and checks if any "1" cell would overlap with:
- A cell outside the board boundaries.
- A non-zero cell on the game board.

### 5.2 Line Clearing
1. Iterate through each row of the board.
2. If a row contains no `0`s, it's marked for clearing.
3. A new board is constructed by skipping cleared rows and padding the top with empty rows.

### 5.3 Rotation
Rotation is achieved by:
1. Reversing the order of rows.
2. Zipping the rows to swap axes (Transposition).

## 6. User Interface Design
The screen is divided into two main areas:
1. **Game Area (Left)**: A 300x600 px area where pieces fall.
2. **Side Panel (Right)**: A 150x600 px area displaying:
    - Current Score.
    - "Next" piece preview.
    - Game status messages.

## 7. Control Flow
1. **Initialization**: Initialize Pygame, setup screen, and spawn the first two pieces.
2. **Loop Start**: 
    - Process keyboard events.
    - Check if gravity should pull the piece down.
    - If a piece "locks" (cannot move down), freeze it, clear lines, and spawn the next piece.
    - Check for "Game Over" (next piece cannot spawn).
    - Draw everything to the buffer.
    - Flip buffer to the screen.
3. **Shutdown**: Delay and close on Game Over or Quit.
