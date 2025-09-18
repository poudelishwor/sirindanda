import pygame
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Segmented Follower")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Segment properties
NUM_SEGMENTS = 15
SEGMENT_LENGTH = 20

# Store segment positions
# Each segment is represented by its 'end' point.
# The 'start' point of a segment is the 'end' point of the previous segment.
segments = []
for i in range(NUM_SEGMENTS):
    segments.append(pygame.Vector2(WIDTH // 2, HEIGHT // 2 + i * SEGMENT_LENGTH))

def update_segments(target_pos, segments_list):
    # The first segment's head follows the target
    head_pos = target_pos

    for i in range(len(segments_list)):
        current_segment_end = segments_list[i]
        
        # Calculate vector from current segment end to head_pos
        direction = head_pos - current_segment_end
        distance = direction.length()

        if distance > 0:
            # Move the current segment end towards the head_pos
            # maintaining the segment length
            direction.normalize_ip()
            current_segment_end = head_pos - direction * SEGMENT_LENGTH
            segments_list[i] = current_segment_end
            
        # The next segment's head is the current segment's end
        head_pos = current_segment_end

    # Reverse the list to update from head to tail properly
    # This approach is a bit simpler for a direct follow without full IK
    # A more robust IK solution would work from tail to head.
    # For a simple "snake" follow, this works.
    
    # Re-calculate in reverse for a more natural follow
    head_pos = target_pos
    for i in range(len(segments_list) - 1, -1, -1):
        current_segment_end = segments_list[i]
        
        # Calculate vector from target/previous segment to current segment end
        direction = current_segment_end - head_pos
        distance = direction.length()

        if distance > 0:
            direction.normalize_ip()
            # New position of the current segment end
            # is SEGMENT_LENGTH away from head_pos in the direction of current_segment_end
            segments_list[i] = head_pos + direction * SEGMENT_LENGTH
            
        head_pos = segments_list[i]

# Game loop
running = True
clock = pygame.time.Clock()
mouse_pos = pygame.Vector2(WIDTH // 2, HEIGHT // 2)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEMOTION:
            mouse_pos.x, mouse_pos.y = event.pos

    # Update segments
    update_segments(mouse_pos, segments)

    # Drawing
    screen.fill(BLACK)

    # Draw the segments
    for i in range(len(segments)):
        if i == 0:
            # First segment starts at the mouse position
            start_point = mouse_pos
        else:
            # Subsequent segments start at the end of the previous one
            start_point = segments[i-1]
            
        end_point = segments[i]
        
        pygame.draw.line(screen, WHITE, start_point, end_point, 2)
        pygame.draw.circle(screen, WHITE, (int(end_point.x), int(end_point.y)), 3) # Node

    pygame.display.flip()
    clock.tick(60)

pygame.quit()