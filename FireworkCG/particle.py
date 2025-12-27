# particle.py
import numpy as np

GRAVITY = np.array([0.0, -9.81, 0.0], dtype=np.float32)

class Particle:
    def __init__(self):
        self.position = np.zeros(3, dtype=np.float32)
        self.velocity = np.zeros(3, dtype=np.float32)
        self.color = np.ones(3, dtype=np.float32)
        self.life = 0.0
        self.size = 2.0
        self.active = False

        # Trail history
        self.trail = []
        self.max_trail_length = 10  # longer trail

    def spawn(self, position, velocity, color, life, size=2.0):
        self.position[:] = position
        self.velocity[:] = velocity
        self.color[:] = color
        self.life = life
        self.size = size
        self.active = True
        self.trail = [position.copy()]

    def update(self, dt, use_gravity=True):
        if not self.active:
            return

        # Life update
        self.life -= dt
        if self.life <= 0.0:
            self.active = False
            return

        # Physics
        if use_gravity:
            self.velocity += np.array([0.0, -9.81, 0.0], dtype=np.float32) * dt
        self.position += self.velocity * dt

        # Update trail
        self.trail.append(self.position.copy())
        if len(self.trail) > self.max_trail_length:
            self.trail.pop(0)



