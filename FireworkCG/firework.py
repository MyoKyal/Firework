# firework.py
import numpy as np
import random
from particle import Particle

class Firework:
    def __init__(self, max_particles=50):
        self.launcher = Particle()
        self.exploded = False
        self.explosion_particles = [Particle() for _ in range(max_particles)]

        # Config
        self.start_y = -0.9
        self.explosion_y = 0.5
        self.time_to_explode = 1.5
        self.size_launcher = 8.0
        self.size_particle = 3.0

    def launch(self, color, x_pos=0.0):
        velocity_y = (self.explosion_y - self.start_y) / self.time_to_explode
        self.launcher.spawn(
            position=np.array([x_pos, self.start_y, 0.0], dtype=np.float32),
            velocity=np.array([0.0, velocity_y, 0.0], dtype=np.float32),
            color=color,
            life=self.time_to_explode + 0.5,
            size=self.size_launcher
        )
        self.exploded = False

    def explode(self):
        # Pick one color for the whole explosion
        color = self.launcher.color

        for p in self.explosion_particles:
            angle = random.uniform(0, 2 * np.pi)
            speed = random.uniform(0.3, 0.7)
            velocity = np.array([
                np.cos(angle) * speed,
                np.sin(angle) * speed,
                0.0
            ], dtype=np.float32)

            p.spawn(
                position=np.copy(self.launcher.position),
                velocity=velocity,
                color=color,
                life=random.uniform(1.5, 2.5),
                size=self.size_particle
            )

    def update(self, dt):
        # Launcher without gravity
        if self.launcher.active:
            self.launcher.update(dt, use_gravity=False)
            if not self.exploded and self.launcher.position[1] >= self.explosion_y:
                self.exploded = True
                self.launcher.active = False
                self.explode()

        # Explosion particles with gravity
        for p in self.explosion_particles:
            if p.active:
                p.update(dt, use_gravity=True)
