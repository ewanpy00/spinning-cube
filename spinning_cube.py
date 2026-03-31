from Cube import Cube
import pygame

HEIGHT = 800
WIDTH = 800
OFFSET = 50

def get_screen_coords(x, y, min_max):
    min_x, max_x, min_y, max_y = min_max
    
    range_x = (max_x - min_x) if max_x != min_x else 1
    range_y = (max_y - min_y) if max_y != min_y else 1
    
    scale_x = (WIDTH - 2 * OFFSET) / range_x
    scale_y = (HEIGHT - 2 * OFFSET) / range_y
    
    screen_x = OFFSET + (x - min_x) * scale_x
    screen_y = OFFSET + (y - min_y) * scale_y
    return int(screen_x), int(screen_y)

def spin():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Spinning Cube")
    clock = pygame.time.Clock()

    min_max = 0, 6, 0, 6
    angle = 0
    cube = Cube()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return  # если в функции spin
        
        screen.fill((0, 0, 0))

        rotated = cube.rotate_vertices(angle)
        projected = cube.project_vertices(WIDTH, HEIGHT, rotated)
        for edge in cube.edges:
            pygame.draw.line(screen, (255, 255, 255), projected[edge[0]], projected[edge[1]])

        angle += 0.01
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    spin()