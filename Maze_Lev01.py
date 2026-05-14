import pygame
import sys

pygame.init()

# --- Window setup ---
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 15, 15
TILE_SIZE = WIDTH // COLS
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Escape Game")

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
GREEN = (0, 255, 0)
BLUE = (70, 130, 180)
RED = (255, 50, 50)
GRAY = (100, 100, 100)

# --- Font ---
font = pygame.font.SysFont("consolas", 35)

# --- Game data ---
levels = [
    {
        "maze": [
            "###############",
            "#S     #     G#",
            "# ### ##### ###",
            "#   #     #   #",
            "### # ### # # #",
            "#   # #   # # #",
            "# ### # ### # #",
            "#     #     # #",
            "##### ##### # #",
            "#     #     # #",
            "# ### # ##### #",
            "#   # #       #",
            "### # #########",
            "#             #",
            "###############",
        ]
    },
    {
        "maze": [
            "###############",
            "#S#       #   #",
            "# # ##### # # #",
            "# #     #   # #",
            "# ##### ##### #",
            "#     #       #",
            "##### # #######",
            "#   # #     G #",
            "# # # ####### #",
            "# # #         #",
            "# # ######### #",
            "#   #       # #",
            "### ### ### # #",
            "#         #   #",
            "###############",
        ]
    },
]

current_level = 0
player_pos = [1, 1]
goal_pos = [13, 1]
clock = pygame.time.Clock()

# --- Helper functions ---
def load_level(level_index):
    global player_pos, goal_pos
    maze = levels[level_index]["maze"]
    for y, row in enumerate(maze):
        for x, tile in enumerate(row):
            if tile == "S":
                player_pos = [x, y]
            if tile == "G":
                goal_pos = [x, y]


def draw_maze():
    screen.fill(BLACK)
    maze = levels[current_level]["maze"]
    for y, row in enumerate(maze):
        for x, tile in enumerate(row):
            rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            if tile == "#":
                pygame.draw.rect(screen, GRAY, rect)
            elif tile == "G":
                pygame.draw.rect(screen, GREEN, rect)
    # Player
    pygame.draw.rect(
        screen, BLUE, (player_pos[0] * TILE_SIZE + 5, player_pos[1] * TILE_SIZE + 5, TILE_SIZE - 10, TILE_SIZE - 10)
    )
    pygame.display.flip()


def move_player(dx, dy):
    global current_level
    x, y = player_pos
    new_x, new_y = x + dx, y + dy
    maze = levels[current_level]["maze"]
    if maze[new_y][new_x] != "#":
        player_pos[0], player_pos[1] = new_x, new_y
    if [new_x, new_y] == goal_pos:
        if current_level + 1 < len(levels):
            current_level += 1
            load_level(current_level)
        else:
            win_screen()


def win_screen():
    screen.fill(GREEN)
    text = font.render("🎉 YOU WON THE GAME! 🎉", True, BLACK)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - 20))
    pygame.display.update()
    pygame.time.wait(3000)
    pygame.quit()
    sys.exit()


# --- Game Loop ---
load_level(current_level)

while True:
    draw_maze()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                move_player(0, -1)
            elif event.key == pygame.K_DOWN:
                move_player(0, 1)
            elif event.key == pygame.K_LEFT:
                move_player(-1, 0)
            elif event.key == pygame.K_RIGHT:
                move_player(1, 0)
    clock.tick(10)
