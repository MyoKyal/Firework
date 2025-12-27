# input.py
import glfw

keys = {}

def key_callback(window, key, scancode, action, mods):
    if action == glfw.PRESS:
        keys[key] = True
    elif action == glfw.RELEASE:
        keys[key] = False

def is_key_pressed(key):
    return keys.get(key, False)
