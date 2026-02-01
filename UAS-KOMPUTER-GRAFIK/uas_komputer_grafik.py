import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ======================
# INISIALISASI
# ======================
pygame.init()
display = (1000, 600)
pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
pygame.display.set_caption("Kubus 3D & Persegi 2D")

gluPerspective(45, display[0]/display[1], 0.1, 50.0)
glTranslatef(0.0, 0.0, -10)

# ======================
# VARIABEL TRANSFORMASI
# ======================
# Kubus 3D
cube_pos = [-3, 0, 0]
cube_rot = [0, 0, 0]
cube_scale = 1.0

# Persegi 2D
square_pos = [3, 0]
square_rot = 0
square_scale = 1.0
shear_x = 0
reflect_x = 1

# ======================
# FUNGSI GAMBAR KUBUS
# ======================
def draw_cube():
    vertices = [
        (-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),
        (-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)
    ]

    edges = [
        (0,1),(1,2),(2,3),(3,0),
        (4,5),(5,6),(6,7),(7,4),
        (0,4),(1,5),(2,6),(3,7)
    ]

    glBegin(GL_LINES)
    glColor3f(0.8, 0.8, 0.8)
    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

# ======================
# FUNGSI GAMBAR PERSEGI
# ======================
def draw_square():
    glBegin(GL_QUADS)
    glColor3f(0.2, 1.0, 0.2)
    glVertex2f(-1, -1)
    glVertex2f(1, -1)
    glVertex2f(1, 1)
    glVertex2f(-1, 1)
    glEnd()

# ======================
# MAIN LOOP
# ======================
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # ======================
    # KONTROL KUBUS 3D
    # ======================
    if keys[K_w]: cube_pos[1] += 0.1
    if keys[K_s]: cube_pos[1] -= 0.1
    if keys[K_a]: cube_pos[0] -= 0.1
    if keys[K_d]: cube_pos[0] += 0.1
    if keys[K_q]: cube_pos[2] += 0.1
    if keys[K_e]: cube_pos[2] -= 0.1

    if keys[K_i]: cube_rot[0] += 2
    if keys[K_k]: cube_rot[0] -= 2
    if keys[K_j]: cube_rot[1] += 2
    if keys[K_l]: cube_rot[1] -= 2

    if keys[K_u]: cube_scale += 0.02
    if keys[K_o]: cube_scale -= 0.02

    # ======================
    # KONTROL PERSEGI 2D
    # ======================
    if keys[K_UP]: square_pos[1] += 0.1
    if keys[K_DOWN]: square_pos[1] -= 0.1
    if keys[K_LEFT]: square_pos[0] -= 0.1
    if keys[K_RIGHT]: square_pos[0] += 0.1

    if keys[K_r]: square_rot += 2
    if keys[K_t]: square_rot -= 2

    if keys[K_z]: square_scale += 0.02
    if keys[K_x]: square_scale -= 0.02

    if keys[K_h]: shear_x += 0.02
    if keys[K_y]: shear_x -= 0.02

    if keys[K_f]: reflect_x *= -1

    # ======================
    # RENDER
    # ======================
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glEnable(GL_DEPTH_TEST)

    # Kubus
    glPushMatrix()
    glTranslatef(*cube_pos)
    glScalef(cube_scale, cube_scale, cube_scale)
    glRotatef(cube_rot[0], 1, 0, 0)
    glRotatef(cube_rot[1], 0, 1, 0)
    draw_cube()
    glPopMatrix()

    # Persegi 2D
    glPushMatrix()
    glDisable(GL_DEPTH_TEST)
    glTranslatef(square_pos[0], square_pos[1], 0)
    glRotatef(square_rot, 0, 0, 1)
    glScalef(square_scale * reflect_x, square_scale, 1)
    glMultMatrixf([
        1, shear_x, 0, 0,
        0, 1,       0, 0,
        0, 0,       1, 0,
        0, 0,       0, 1
    ])
    draw_square()
    glPopMatrix()

    pygame.display.flip()

pygame.quit()
