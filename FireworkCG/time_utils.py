import glfw

last_time = None

def get_delta_time():
    global last_time
    current_time = glfw.get_time()

    if last_time is None:
        last_time = current_time
        return 0.0

    dt = current_time - last_time
    last_time = current_time
    return dt
