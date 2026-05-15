import pyglet


class Window:

    def __init__(self, w=920, h=120, window_name="EasyGlet"):
        self.w = w
        self.h = h
        self.window_name = window_name

    def set_screen_size(self, w, h, window_name):
        self.w = w
        self.h = h
        self.window_name = str(window_name)

    def Create_window(self):
        window = pyglet.window.Window(
            width=self.w,
            height=self.h,
            caption=self.window_name
        )
        return window

    def app_start(self):
        pyglet.app.run()

       