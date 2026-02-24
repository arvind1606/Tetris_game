import pygame
import random
from tetrominoes import Tetromino, SHAPES

# Initialize Pygame engine
pygame.init()

# Game board configuration
ROWS = 20
COLS = 10
CELL_SIZE = 30

# Calculate screen dimensions (Board + Side Panel for Score/Next Piece)
SIDE_PANEL_WIDTH = 150
SCREEN_WIDTH = COLS * CELL_SIZE + SIDE_PANEL_WIDTH
SCREEN_HEIGHT = ROWS * CELL_SIZE

# Create the display window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Python Tetris")

# Initialize game state variables
game_board = [[0 for _ in range(COLS)] for _ in range(ROWS)]
current_tetromino = None
next_tetromino = None
score = 0
clock = pygame.time.Clock()
FALL_SPEED = 500 # Game gravity speed in milliseconds
last_fall_time = pygame.time.get_ticks()

def check_collision(tetromino, offset_x, offset_y, rotated_shape=None):
    """
    Validates if the tetromino can move to the target position without 
    colliding with board boundaries or existing blocks.
    """
    shape = rotated_shape if rotated_shape is not None else tetromino.get_shape()
    for r_idx, row in enumerate(shape):
        for c_idx, cell in enumerate(row):
            if cell:
                board_x = tetromino.x + c_idx + offset_x
                board_y = tetromino.y + r_idx + offset_y

                # Check boundary conditions
                if not (0 <= board_x < COLS and 0 <= board_y < ROWS):
                    return True  
                # Check collision with settled blocks
                if board_y >= 0 and game_board[board_y][board_x] != 0:
                    return True  
    return False

def spawn_tetromino():
    """
    Handles the creation of the next piece and moves it to the starting position.
    """
    global current_tetromino, next_tetromino
    
    if next_tetromino is None:
        shape_key = random.choice(list(SHAPES.keys()))
        next_tetromino = Tetromino(shape_key)
    
    current_tetromino = next_tetromino
    shape_key = random.choice(list(SHAPES.keys()))
    next_tetromino = Tetromino(shape_key)

    # Center the new piece horizontally
    current_tetromino.x = COLS // 2 - len(current_tetromino.get_shape()[0]) // 2
    current_tetromino.y = 0
    
    # Check if the new piece immediately collides (Game Over)
    if check_collision(current_tetromino, 0, 0):
        return None
    return current_tetromino

def freeze_tetromino(tetromino):
    """
    Locks the tetromino into the game board once it stops moving.
    """
    for r_idx, row in enumerate(tetromino.get_shape()):
        for c_idx, cell in enumerate(row):
            if cell:
                game_board[tetromino.y + r_idx][tetromino.x + c_idx] = tetromino.color

def clear_lines():
    """
    Identifies and removes completed rows, shifting everything above down.
    """
    global game_board
    lines_cleared = 0
    new_board = [([0] * COLS) for _ in range(ROWS)]
    current_row = ROWS - 1
    
    # Iterate from bottom to top
    for r in range(ROWS - 1, -1, -1):
        if 0 not in game_board[r]:  # Row is fully filled
            lines_cleared += 1
        else:
            new_board[current_row] = game_board[r]
            current_row -= 1
    
    game_board = new_board
    return lines_cleared

def update_score(lines_cleared):
    """
    Calculates points based on the number of cleared lines.
    """
    global score
    if lines_cleared == 1: score += 100
    elif lines_cleared == 2: score += 300
    elif lines_cleared == 3: score += 500
    elif lines_cleared == 4: score += 800  # Tetris!

# --- MAIN GAME LOOP ---
running = True
while running:
    current_time = pygame.time.get_ticks()
    
    # Manage piece spawning and line clearing
    if current_tetromino is None:
        cleared = clear_lines()
        update_score(cleared)
        if spawn_tetromino() is None:
            # Game Over display logic
            screen.fill((0, 0, 0))
            font = pygame.font.Font(None, 74)
            text = font.render("GAME OVER", True, (255, 0, 0))
            text_rect = text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 - 50))
            screen.blit(text, text_rect)
            
            font = pygame.font.Font(None, 36)
            score_text = font.render(f"Final Score: {score}", True, (255, 255, 255))
            score_rect = score_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 20))
            screen.blit(score_text, score_rect)
            
            pygame.display.flip()
            pygame.time.delay(3000)
            running = False
            continue

    # Event handling (Keyboard Input)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN and current_tetromino:
            if event.key == pygame.K_LEFT:
                if not check_collision(current_tetromino, -1, 0):
                    current_tetromino.x -= 1
            elif event.key == pygame.K_RIGHT:
                if not check_collision(current_tetromino, 1, 0):
                    current_tetromino.x += 1
            elif event.key == pygame.K_DOWN:
                if not check_collision(current_tetromino, 0, 1):
                    current_tetromino.y += 1
                else:
                    freeze_tetromino(current_tetromino)
                    current_tetromino = None
            elif event.key == pygame.K_UP:
                # Preview rotation to check for collisions before applying
                rotated_shape = [list(row) for row in zip(*current_tetromino.get_shape()[::-1])]
                if not check_collision(current_tetromino, 0, 0, rotated_shape):
                    current_tetromino.rotate()

    # Automatic gravity descent
    if current_tetromino and current_time - last_fall_time > FALL_SPEED:
        if not check_collision(current_tetromino, 0, 1):
            current_tetromino.y += 1
        else:
            freeze_tetromino(current_tetromino)
            current_tetromino = None
        last_fall_time = current_time

    # --- RENDERING ---
    screen.fill((0, 0, 0)) # Clear screen with black

    # Render fixed blocks on the board
    for r_idx, row in enumerate(game_board):
        for c_idx, cell in enumerate(row):
            if cell != 0:
                pygame.draw.rect(screen, cell, (c_idx * CELL_SIZE, r_idx * CELL_SIZE, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(screen, (50, 50, 50), (c_idx * CELL_SIZE, r_idx * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

    # Render the active floating piece
    if current_tetromino:
        for r_idx, row in enumerate(current_tetromino.get_shape()):
            for c_idx, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(screen, current_tetromino.color,
                                     ((current_tetromino.x + c_idx) * CELL_SIZE,
                                      (current_tetromino.y + r_idx) * CELL_SIZE,
                                      CELL_SIZE, CELL_SIZE))
                    pygame.draw.rect(screen, (50, 50, 50),
                                     ((current_tetromino.x + c_idx) * CELL_SIZE,
                                      (current_tetromino.y + r_idx) * CELL_SIZE,
                                      CELL_SIZE, CELL_SIZE), 1)

    # Render Side Panel (UI)
    pygame.draw.rect(screen, (30, 30, 30), (COLS * CELL_SIZE, 0, SIDE_PANEL_WIDTH, SCREEN_HEIGHT))

    # Draw Score Text
    font = pygame.font.Font(None, 36)
    score_label = font.render("SCORE", True, (150, 150, 150))
    screen.blit(score_label, (COLS * CELL_SIZE + 20, 20))
    score_val = font.render(f"{score}", True, (255, 255, 255))
    screen.blit(score_val, (COLS * CELL_SIZE + 20, 50))

    # Draw Next Piece Preview
    next_label = font.render("NEXT", True, (150, 150, 150))
    screen.blit(next_label, (COLS * CELL_SIZE + 20, 120))

    if next_tetromino:
        next_shape = next_tetromino.get_shape()
        for r_idx, row in enumerate(next_shape):
            for c_idx, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(screen, next_tetromino.color,
                                     (COLS * CELL_SIZE + 30 + c_idx * CELL_SIZE,
                                      150 + r_idx * CELL_SIZE,
                                      CELL_SIZE, CELL_SIZE))
                    pygame.draw.rect(screen, (50, 50, 50),
                                     (COLS * CELL_SIZE + 30 + c_idx * CELL_SIZE,
                                      150 + r_idx * CELL_SIZE,
                                      CELL_SIZE, CELL_SIZE), 1)

    # Update display and maintain framerate
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
