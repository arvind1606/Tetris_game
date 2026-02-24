# Python Tetris

A classic Tetris clone built from scratch using Python and the Pygame library. This project features smooth controls, a scoring system, a "Next Piece" preview, and a polished game-over screen.

## Features

- **Standard Tetrominoes**: All 7 classic shapes (I, J, L, O, S, T, Z) with their traditional colors.
- **Preview System**: See the next incoming piece in the side panel.
- **Scoring**: Earn points by clearing lines. Clearing multiple lines at once grants bonus points!
- **Fluid Controls**: Responsive movement and rotation.
- **Game Over State**: Visual feedback when the game ends with your final score displayed.

## Installation

### Prerequisites

- Python 3.6 or higher
- Pip (Python package installer)

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/python-tetris.git
   cd python-tetris
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## How to Play

Run the game using Python:

```bash
python main.py
```

### Controls

- **Left Arrow**: Move piece left
- **Right Arrow**: Move piece right
- **Up Arrow**: Rotate piece
- **Down Arrow**: Soft drop (move down faster)

## Project Structure

- `main.py`: Contains the game loop, rendering logic, and collision detection.
- `tetrominoes.py`: Defines the shapes, colors, and rotation behavior of the pieces.
- `requirements.txt`: Project dependencies.

## License

This project is open-source and available under the [MIT License](LICENSE).
