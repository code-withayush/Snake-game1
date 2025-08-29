import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen size
WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐍 Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
TAIL_GREEN = (0, 250, 150)
RED = (200, 0, 0)
WHITE = (255, 255, 255)

# Clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("bahnschrift", 25, bold=True)
big_font = pygame.font.SysFont("bahnschrift", 40, bold=True)


# Draw snake with head, body, tail
def draw_snake(snake_list):
    for i, block in enumerate(snake_list):
        x, y = block
        if i == len(snake_list) - 1:  # Head
            pygame.draw.rect(screen, DARK_GREEN, [x, y, BLOCK_SIZE, BLOCK_SIZE], border_radius=7)
            # Eyes
            eye_size = 4
            pygame.draw.circle(screen, WHITE, (x + 5, y + 6), eye_size)
            pygame.draw.circle(screen, WHITE, (x + 15, y + 6), eye_size)
            pygame.draw.circle(screen, BLACK, (x + 5, y + 6), 2)
            pygame.draw.circle(screen, BLACK, (x + 15, y + 6), 2)
        elif i == 0:  # Tail
            pygame.draw.rect(screen, TAIL_GREEN, [x, y, BLOCK_SIZE, BLOCK_SIZE], border_radius=10)
        else:  # Body
            pygame.draw.rect(screen, GREEN, [x, y, BLOCK_SIZE, BLOCK_SIZE], border_radius=8)


# Show text
def message(msg, color, x, y, big=False):
    text = big_font.render(msg, True, color) if big else font.render(msg, True, color)
    screen.blit(text, (x, y))


# Start screen
def start_screen():
    screen.fill(BLACK)
    message("🐍 Snake Game", GREEN, WIDTH // 2 - 120, HEIGHT // 3, big=True)
    message("Press SPACE to Start", WHITE, WIDTH // 2 - 120, HEIGHT // 2)
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return


# Game over screen
def game_over_screen(score):
    screen.fill(BLACK)
    message("GAME OVER", RED, WIDTH // 2 - 120, HEIGHT // 3, big=True)
    message(f"Score: {score}", WHITE, WIDTH // 2 - 60, HEIGHT // 2)
    message("Press C to Play Again or Q to Quit", GREEN, WIDTH // 2 - 180, HEIGHT // 2 + 50)
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit(); sys.exit()
                if event.key == pygame.K_c:
                    return


# Main loop
def gameLoop():
    snake_list = []
    snake_length = 1

    # Snake starting position
    x = WIDTH // 2
    y = HEIGHT // 2
    dx, dy = 0, 0

    # Food position
    foodx = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
    foody = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)

    score = 0
    base_speed = 5   # 🐌 Start slow
    max_speed = 20   # 🚀 Limit speed so it's still playable

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -BLOCK_SIZE; dy = 0
                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = BLOCK_SIZE; dy = 0
                elif event.key == pygame.K_UP and dy == 0:
                    dx = 0; dy = -BLOCK_SIZE
                elif event.key == pygame.K_DOWN and dy == 0:
                    dx = 0; dy = BLOCK_SIZE

        # Move snake
        x += dx
        y += dy

        # Border collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over_screen(score)
            return

        # Update snake
        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > snake_length:
            del snake_list[0]

        # Self collision
        if snake_head in snake_list[:-1]:
            game_over_screen(score)
            return

        # Draw everything
        screen.fill(BLACK)
        pygame.draw.ellipse(screen, RED, [foodx, foody, BLOCK_SIZE, BLOCK_SIZE])  # round food
        draw_snake(snake_list)
        message(f"Score: {score}", WHITE, 10, 10)

        pygame.display.update()

        # Eating food
        if x == foodx and y == foody:
            foodx = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
            foody = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)
            snake_length += 1
            score += 1

        # 📈 Dynamic speed: increase every 5 points
        current_speed = min(base_speed + (score // 5), max_speed)
        clock.tick(current_speed)


# Run game
while True:
    start_screen()
    gameLoop()
