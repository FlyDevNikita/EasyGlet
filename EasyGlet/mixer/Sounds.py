import pyglet

import os

class Sound:

    def play(self, sound):

        base_dir = os.path.dirname(os.path.dirname(__file__))

        path = os.path.join(base_dir, sound)

        sound_file = pyglet.media.load(
            path,
            streaming=False
        )

        sound_file.play()