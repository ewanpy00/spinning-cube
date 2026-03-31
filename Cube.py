import pygame
import math

class Cube:
    def __init__(self):
        self.outer_edges = [
            (0,1), (1,2), (2,3), (3,0),
            (4,5), (5,6), (6,7), (7,4),
            (0,4), (1,5), (2,6), (3,7)]

        self.vertices = [
            (-1, -1, -1), #0
            (1, -1, -1), #1
            (1, 1, -1), #2
            (-1, 1, -1), #3
            (-1, -1, 1), #4
            (1, -1, 1), #5 
            (1, 1, 1), #6
            (-1, 1, 1), #7
            (-2, -2, -2), #8
            (2, -2, -2), #9
            (2, 2, -2), #10
            (-2, 2, -2), #11
            (-2, -2, 2), #12
            (2, -2, 2), #13
            (2, 2, 2), #14
            (-2, 2, 2) #15
        ]

        self.edges = [
            (0,1), (1,2), (2,3), (3,0),
            (4,5), (5,6), (6,7), (7,4),
            (0,4), (1,5), (2,6), (3,7),
            (8, 9), (9, 10), (10, 11), (11, 8),
            (12, 13), (13, 14), (14, 15), (15, 12),
            (8, 12), (9, 13), (10, 14), (11, 15),
            (0, 8), (1, 9), (2, 10), (3, 11),
            (12, 4), (13, 5), (14, 6), (15, 7),

        ]

    def rotate_vertices(self, angle):
        rotated = []
        for x, y, z in self.vertices:
            cos_a = math.cos(angle)
            sin_a = math.sin(angle)
            # tan_a = math.tan(angle)

            # y_new = cos_a * y + z * tan
            x_new = cos_a * x + z * sin_a
            z_new = cos_a * z + x * sin_a
            rotated.append((x_new, y, z_new))
        return rotated

    def project_vertices(self, width, height, rotated, scale=150):
        projected = []
        for x,y,z in rotated:
            factor = scale / (z + 5)
            x_proj = x * factor + width // 2
            y_proj = -y * factor + height // 2
            projected.append((int(x_proj), int(y_proj)))
        return projected
    
        

