import pygame

# Initialize pygame
pygame.init()

# Set up display
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Define colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Player settings
player = pygame.Rect(50, 500, 50, 50)
velocity_y = 0
gravity = 0.5
is_jumping = False
ground_level = 500

# Platform list
platforms = [pygame.Rect(200, 450, 100, 20), pygame.Rect(400, 350, 100, 20)]

# Game loop
running = True
while running:
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():

