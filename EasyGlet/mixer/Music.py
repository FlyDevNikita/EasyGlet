import pyglet

class music:

    def play(self, music):
        Music = pyglet.media.load(music, streaming=True)
        Music.play()

       
        return Music
        
    def stop(self, music):
        music.stop()

