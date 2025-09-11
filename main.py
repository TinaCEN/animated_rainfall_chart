
# Generative Art: Tidal Spiral Visualization
import pygame
import numpy as np
import sys

# Settings
WIDTH, HEIGHT = 800, 800
FPS = 60
SPIRAL_POINTS = 500

# Generate synthetic tidal data (replace with real data as needed)
t = np.linspace(0, 2 * np.pi * 10, SPIRAL_POINTS)
tidal_data = 100 + 80 * np.sin(t * 0.2) + 40 * np.sin(t * 0.05)

# Spiral parameters
center = (WIDTH // 2, HEIGHT // 2)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

frame = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((10, 10, 30))
    # Draw spiral
    for i in range(SPIRAL_POINTS):
        angle = i * 0.15 + frame * 0.01
        radius = tidal_data[(frame + i) % SPIRAL_POINTS]
        x = int(center[0] + radius * np.cos(angle))
        y = int(center[1] + radius * np.sin(angle))
        color = (50 + int(205 * i / SPIRAL_POINTS), 100, 200)
        pygame.draw.circle(screen, color, (x, y), 3)
    pygame.display.flip()
    frame = (frame + 1) % SPIRAL_POINTS
    clock.tick(FPS)
pygame.quit()
sys.exit()
