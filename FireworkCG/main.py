# main.py
import glfw
import numpy as np
import random
from OpenGL.GL import *

from window import create_window
from input import key_callback, is_key_pressed
from time_utils import get_delta_time
from firework import Firework

# Predefined colors for explosions
COLORS = [
    np.array([1.0, 0.0, 0.0]),  # red
    np.array([0.0, 1.0, 0.0]),  # green
    np.array([1.0, 1.0, 0.0]),  # yellow
    np.array([0.0, 0.0, 1.0]),  # blue
    np.array([0.5, 0.0, 0.5])   # purple
]

def main():
    window = create_window()
    glfw.set_key_callback(window, key_callback)

    fireworks = []  # list to store multiple fireworks
    last_spawn = 0
    spawn_interval = 2.0  # automatic spawn interval in seconds

    last_space = 0
    space_cooldown = 0.3  # limit manual spawn rate


    while not glfw.window_should_close(window):
        dt = get_delta_time()
        glClear(GL_COLOR_BUFFER_BIT)

        # Input: ESC to close
        if is_key_pressed(glfw.KEY_ESCAPE):
            glfw.set_window_should_close(window, True)

        current_time = glfw.get_time()

        # Automatic spawn: 2-5 fireworks at once
        if current_time - last_spawn >= spawn_interval:
            num_fw = random.randint(1, 7)
            for _ in range(num_fw):
                x_pos = np.random.uniform(-0.9, 0.9)
                fw = Firework()
                color = COLORS[random.randint(0, len(COLORS)-1)]
                fw.launch(color=color, x_pos=x_pos)
                fireworks.append(fw)
            last_spawn = current_time

        # Manual spawn with SPACE
        if is_key_pressed(glfw.KEY_SPACE):
            current_time = glfw.get_time()
            if current_time - last_space >= space_cooldown:
                # spawn 2 to 5 fireworks at once
                num_fw = random.randint(10, 20)
                for _ in range(num_fw):
                    x_pos = np.random.uniform(-0.9, 0.9)
                    fw = Firework()
                    color = COLORS[random.randint(0, len(COLORS) - 1)]
                    fw.launch(color=color, x_pos=x_pos)
                    fireworks.append(fw)
                last_space = current_time

        # Update all fireworks
        for fw in fireworks:
            fw.update(dt)

        # Render all fireworks
        for fw in fireworks:
            # Launcher
            if fw.launcher.active:
                p = fw.launcher
                glPointSize(p.size)
                glBegin(GL_POINTS)
                glColor3f(*p.color)
                glVertex3f(*p.position)
                glEnd()

                # optional launcher trail
                for i, pos in enumerate(p.trail):
                    glPointSize(p.size * (i + 1) / len(p.trail))
                    glBegin(GL_POINTS)
                    fade_factor = (i + 1) / len(p.trail)
                    glColor3f(p.color[0] * fade_factor, p.color[1] * fade_factor, p.color[2] * fade_factor)
                    glVertex3f(*pos)
                    glEnd()

            # Explosion particles
            for p in fw.explosion_particles:
                if p.active:
                    for i, pos in enumerate(p.trail):
                        glPointSize(p.size * (i + 1) / len(p.trail))
                        glBegin(GL_POINTS)
                        fade_factor = (i + 1) / len(p.trail)
                        glColor3f(p.color[0] * fade_factor, p.color[1] * fade_factor, p.color[2] * fade_factor)
                        glVertex3f(*pos)
                        glEnd()

        # Remove finished fireworks
        fireworks = [
            fw for fw in fireworks
            if fw.launcher.active or any(p.active for p in fw.explosion_particles)
        ]

        # Swap buffers and poll events
        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()
