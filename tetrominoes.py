import pygame

"""
Shape definitions for Tetris pieces.
Each list represents the grid of a Tetromino.
"""
SHAPES = {
    'I': [
        [1, 1, 1, 1]
    ],
    'J': [
        [1, 0, 0],
        [1, 1, 1]
    ],
    'L': [
        [0, 0, 1],
        [1, 1, 1]
    ],
    'O': [
        [1, 1],
        [1, 1]
    ],
    'S': [
        [0, 1, 1],
        [1, 1, 0]
    ],
    'T': [
        [0, 1, 0],
        [1, 1, 1]
    ],
    'Z': [
        [1, 1, 0],
        [0, 1, 1]
    ]
}

"""
Color definitions corresponding to each Tetromino shape.
"""
COLORS = {
    'I': (0, 255, 255), # Cyan
    'J': (0, 0, 255),   # Blue
    'L': (255, 165, 0), # Orange
    'O': (255, 255, 0), # Yellow
    'S': (0, 255, 0),   # Green
    'T': (128, 0, 128), # Purple
    'Z': (255, 0, 0)    # Red
}

class Tetromino:
    """
    Represents an individual Tetris piece.
    """
    def __init__(self, shape_key):
        self.shape_key = shape_key
        self.shape = list(SHAPES[shape_key])  # Make a mutable copy
        self.color = COLORS[shape_key]
        self.x = 0
        self.y = 0

    def rotate(self):
        """
        Rotates the piece 90 degrees clockwise using matrix transposition.
        """
        self.shape = [list(row) for row in zip(*self.shape[::-1])]

    def get_shape(self):
        """
        Returns the current grid representation of the piece.
        """
        return self.shape
