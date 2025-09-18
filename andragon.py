import pygame
import math
import random

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dragon Animation")

# Colors
BLACK = (0, 0, 0)

# Segment properties
NUM_SEGMENTS = 15
SEGMENT_LENGTH = 20

# Segment positions
segments = [pygame.Vector2(WIDTH // 2, HEIGHT // 2 + i * SEGMENT_LENGTH) for i in range(NUM_SEGMENTS)]

# Fireball list
fireballs = []

# Clock
clock = pygame.time.Clock()
mouse_pos = pygame.Vector2(WIDTH // 2, HEIGHT // 2)

def update_segments(target_pos, segments_list):
    head_pos = target_pos
    for i in range(len(segments_list)):
        direction = head_pos - segments_list[i]
        if direction.length() > 0:
            direction.scale_to_length(SEGMENT_LENGTH)
            segments_list[i] = head_pos - direction
        head_pos = segments_list[i]

    head_pos = target_pos
    for i in reversed(range(len(segments_list))):
        direction = segments_list[i] - head_pos
        if direction.length() > 0:
            direction.scale_to_length(SEGMENT_LENGTH)
            segments_list[i] = head_pos + direction
        head_pos = segments_list[i]

def apply_tail_wave(segments_list, time):
    for i in range(len(segments_list)):
        offset = math.sin(time + i * 0.5) * 3
        segments_list[i].y += offset

# Main loop
running = True
while running:
    time = pygame.time.get_ticks() * 0.002

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEMOTION:
            mouse_pos.update(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            fireballs.append(pygame.Vector2(mouse_pos))

    update_segments(mouse_pos, segments)
    apply_tail_wave(segments, time)

    screen.fill(BLACK)

    # Draw fireballs
    for fire in fireballs[:]:
        fire.x += 10
        pygame.draw.circle(screen, (255, 100, 0), (int(fire.x), int(fire.y)), 6)
        if fire.x > WIDTH:
            fireballs.remove(fire)

    # Draw tail segments with gradient
    for i in range(len(segments)):
        start = mouse_pos if i == 0 else segments[i - 1]
        end = segments[i]
        color = (255, int(255 * (i / NUM_SEGMENTS)), 0)
        pygame.draw.line(screen, color, start, end, 4)
        pygame.draw.circle(screen, color, (int(end.x), int(end.y)), 4)

    # Draw dragon head
    pygame.draw.circle(screen, (255, 0, 0), (int(mouse_pos.x), int(mouse_pos.y)), 10)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
