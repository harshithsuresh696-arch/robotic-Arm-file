import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Joint angles
base = 0
shoulder = 0
elbow = 0
wrist_pitch = 0
wrist_roll = 0
grip = 0

def draw_cube():
    glBegin(GL_QUADS)
    # Front
    glNormal3f(0,0,1)
    glVertex3f(-0.5,-0.5,0.5)
    glVertex3f(0.5,-0.5,0.5)
    glVertex3f(0.5,0.5,0.5)
    glVertex3f(-0.5,0.5,0.5)
    # Back
    glNormal3f(0,0,-1)
    glVertex3f(-0.5,-0.5,-0.5)
    glVertex3f(0.5,-0.5,-0.5)
    glVertex3f(0.5,0.5,-0.5)
    glVertex3f(-0.5,0.5,-0.5)
    # Left
    glNormal3f(-1,0,0)
    glVertex3f(-0.5,-0.5,-0.5)
    glVertex3f(-0.5,-0.5,0.5)
    glVertex3f(-0.5,0.5,0.5)
    glVertex3f(-0.5,0.5,-0.5)
    # Right
    glNormal3f(1,0,0)
    glVertex3f(0.5,-0.5,-0.5)
    glVertex3f(0.5,-0.5,0.5)
    glVertex3f(0.5,0.5,0.5)
    glVertex3f(0.5,0.5,-0.5)
    # Top
    glNormal3f(0,1,0)
    glVertex3f(-0.5,0.5,-0.5)
    glVertex3f(0.5,0.5,-0.5)
    glVertex3f(0.5,0.5,0.5)
    glVertex3f(-0.5,0.5,0.5)
    # Bottom
    glNormal3f(0,-1,0)
    glVertex3f(-0.5,-0.5,-0.5)
    glVertex3f(0.5,-0.5,-0.5)
    glVertex3f(0.5,-0.5,0.5)
    glVertex3f(-0.5,-0.5,0.5)
    glEnd()

def robotic_arm():
    global base, shoulder, elbow, wrist_pitch, wrist_roll, grip

    glPushMatrix()
    # BASE
    glRotatef(base,0,1,0)
    glColor3f(0.3,0.3,0.3)
    glPushMatrix()
    glScalef(2,0.5,2)
    draw_cube()
    glPopMatrix()

    # SHOULDER
    glPushMatrix()
    glTranslatef(0,0.5,0)
    glRotatef(shoulder,1,0,0)
    glColor3f(0.0,0.7,1.0)
    glPushMatrix()
    glScalef(0.5,2,0.5)
    draw_cube()
    glPopMatrix()

    # ELBOW
    glPushMatrix()
    glTranslatef(0,2,0)
    glRotatef(elbow,1,0,0)
    glColor3f(0.4,1.0,0.3)
    glPushMatrix()
    glScalef(0.5,1.5,0.5)
    draw_cube()
    glPopMatrix()

    # WRIST PITCH
    glPushMatrix()
    glTranslatef(0,1.5,0)
    glRotatef(wrist_pitch,1,0,0)
    glColor3f(1.0,0.7,0.2)
    glPushMatrix()
    glScalef(0.4,0.5,0.4)
    draw_cube()
    glPopMatrix()

    # WRIST ROLL
    glPushMatrix()
    glTranslatef(0,0.25,0)
    glRotatef(wrist_roll,0,0,1)

    # GRIPPER LEFT
    glPushMatrix()
    glTranslatef(-0.15,0.2,0)
    glRotatef(grip,0,0,1)
    glColor3f(1.0,0.2,0.5)
    glScalef(0.1,0.4,0.1)
    draw_cube()
    glPopMatrix()

    # GRIPPER RIGHT
    glPushMatrix()
    glTranslatef(0.15,0.2,0)
    glRotatef(-grip,0,0,1)
    glColor3f(1.0,0.2,0.5)
    glScalef(0.1,0.4,0.1)
    draw_cube()
    glPopMatrix()

    glPopMatrix() # wrist roll
    glPopMatrix() # wrist pitch
    glPopMatrix() # elbow
    glPopMatrix() # shoulder
    glPopMatrix() # base

def init_lighting():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    light_pos = [5,5,5,1]
    glLightfv(GL_LIGHT0, GL_POSITION, light_pos)
    glEnable(GL_COLOR_MATERIAL)

def main():
    global base, shoulder, elbow, wrist_pitch, wrist_roll, grip
    pygame.init()
    pygame.display.set_mode((800,600), DOUBLEBUF|OPENGL)
    gluPerspective(45,800/600,0.1,50)
    glTranslatef(0,-1,-15)
    glEnable(GL_DEPTH_TEST)
    glClearColor(0.85,0.85,0.85,1)
    init_lighting()
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                return

        keys = pygame.key.get_pressed()
        # Base
        if keys[pygame.K_a]: base += 1
        if keys[pygame.K_d]: base -= 1
        # Shoulder
        if keys[pygame.K_w]: shoulder += 1
        if keys[pygame.K_s]: shoulder -= 1
        # Elbow
        if keys[pygame.K_q]: elbow += 1
        if keys[pygame.K_e]: elbow -= 1
        # Wrist pitch
        if keys[pygame.K_r]: wrist_pitch += 1
        if keys[pygame.K_f]: wrist_pitch -= 1
        # Wrist roll
        if keys[pygame.K_t]: wrist_roll += 1
        if keys[pygame.K_g]: wrist_roll -= 1
        # Gripper
        if keys[pygame.K_o]: grip += 1
        if keys[pygame.K_p]: grip -= 1

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        robotic_arm()
        pygame.display.flip()
        clock.tick(60)

main()