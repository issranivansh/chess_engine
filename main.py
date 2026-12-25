import os
import pygame
from src.board import chess

WIDTH, HEIGHT = 640, 640
SQ_SIZE = WIDTH // 8
LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
HIGHLIGHT = (186, 202, 68)

def load_images():
    images = {}
    pieces = ["wP", "wN", "wB", "wR", "wQ", "wK", "bP", "bN", "bB", "bR", "bQ", "bK"]
    for p in pieces:
        png = f"assets/images/{p}.png"
        if os.path.exists(png):
            img = pygame.image.load(png).convert_alpha()
            images[p] = pygame.transform.smoothscale(img, (SQ_SIZE, SQ_SIZE))
    return images

def load_sounds():
    sounds = {}
    for name in ("move", "capture"):
        for ext in (".wav", ".mp3", ".ogg"):
            path = f"assets/sounds/{name}{ext}"
            if os.path.exists(path):
                sounds[name] = pygame.mixer.Sound(path)
                break
    return sounds

def draw_board(screen, board, images,selected):
    for r in range(8):
        for c in range(8):
            color = LIGHT if (r + c) % 2 == 0 else DARK
            if selected==(r,c):
                color=HIGHLIGHT
            rect = pygame.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE)
            pygame.draw.rect(screen, color, rect)

            piece = board.grid[r][c]
            if piece != "--" and piece in images:
                screen.blit(images[piece], rect)

def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Chess Engine")
    clock = pygame.time.Clock()

    board = chess()
    images = load_images()
    sounds = load_sounds()
    selected = None

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                r, c = y // SQ_SIZE, x // SQ_SIZE
                turn_color = "w" if board.white_to_move else "b"

                if selected is None:
                    if board.grid[r][c].startswith(turn_color):
                        selected = (r, c)
                else:
                    if (r, c) == selected:
                        selected = None  # Clicking same square cancels selection
                    elif board.grid[r][c].startswith(turn_color):
                        selected = (r, c)  # Switch to another friendly piece
                    else:
                        is_capture = board.make_move(selected, (r, c))
                        sound_key = "capture" if is_capture else "move"
                        if sound_key in sounds:
                            sounds[sound_key].play()
                        selected = None

        draw_board(screen, board, images, selected)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    pygame.quit()

if __name__ == "__main__":
    main()