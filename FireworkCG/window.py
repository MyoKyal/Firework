# window.py
import glfw
from OpenGL.GL import *

WIDTH, HEIGHT = 1000, 800
TITLE = "Firework Particle System"

def create_window():
    if not glfw.init():
        raise Exception("GLFW initialization failed")

    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_COMPAT_PROFILE)

    window = glfw.create_window(WIDTH, HEIGHT, TITLE, None, None)
    if not window:
        glfw.terminate()
        raise Exception("GLFW window creation failed")

    glfw.make_context_current(window)
    glViewport(0, 0, WIDTH, HEIGHT)

    glEnable(GL_PROGRAM_POINT_SIZE)
    glClearColor(0.0, 0.0, 0.05, 1.0)  # night sky

    return window
