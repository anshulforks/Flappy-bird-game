import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 400
HEIGHT = 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird 🐦")

# Colors
WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)

# Game settings
GRAVITY = 0.6
JUMP = -10
PIPE_GAP = 150
PIPE_WIDTH = 60
SPEED = 4
FPS = 60

# Fonts
font = pygame.font.SysFont("Arial", 30)

# Bird
bird = pygame.Rect(50, HEIGHT//2, 30, 30)
bird_velocity = 0

# Pipes (will be list of dicts)
pipes = []
score = 0

def create_pipe():
    height = random.randint(100, 400)
    top_pipe = {"rect": pygame.Rect(WIDTH, 0, PIPE_WIDTH, height), "scored": False}
    bottom_pipe = {"rect": pygame.Rect(WIDTH, height + PIPE_GAP, PIPE_WIDTH, HEIGHT - (height + PIPE_GAP)), "scored": False}
    return top_pipe, bottom_pipe

def draw_pipes():
    for pipe in pipes:
        pygame.draw.rect(SCREEN, GREEN, pipe["rect"])

def check_collision():
    for pipe in pipes:
        if bird.colliderect(pipe["rect"]):
            return True
    if bird.top <= 0 or bird.bottom >= HEIGHT:
        return True
    return False

def show_text(text, size, x, y):
    font = pygame.font.SysFont("Arial", size, bold=True)
    label = font.render(text, True, WHITE)
    SCREEN.blit(label, (x, y))

# Clock
clock = pygame.time.Clock()

# Game loop
def main():
    global bird_velocity, pipes, score, bird
    bird = pygame.Rect(50, HEIGHT//2, 30, 30)
    bird_velocity = 0
    pipes = []
    score = 0
    frame_count = 0

    running = True
    while running:
        clock.tick(FPS)
        SCREEN.fill(BLUE)

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_velocity = JUMP

        # Bird physics
        bird_velocity += GRAVITY
        bird.y += int(bird_velocity)

        # Pipes
        if frame_count % 90 == 0:  # new pipe every ~1.5 sec
            pipes.extend(create_pipe())

        for pipe in pipes:
            pipe["rect"].x -= SPEED

        # Remove off-screen pipes
        pipes = [pipe for pipe in pipes if pipe["rect"].right > 0]

        # ✅ Scoring (fixed with dict)
        for pipe in pipes:
            if pipe["rect"].right < bird.left and not pipe["scored"]:
                score += 0.5  # Each top+bottom counts as 1 point
                pipe["scored"] = True

        # Draw bird
        pygame.draw.ellipse(SCREEN, (255, 255, 0), bird)

        # Draw pipes
        draw_pipes()

        # Show score
        show_text(f"Score: {int(score)}", 30, 10, 10)

        # Collision check
        if check_collision():
            show_text("Game Over!", 40, WIDTH//2 - 100, HEIGHT//2 - 20)
            pygame.display.update()
            pygame.time.wait(2000)
            main()  # restart game

        pygame.display.update()
        frame_count += 1

# Run game
main()
