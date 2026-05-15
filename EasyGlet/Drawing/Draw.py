import pyglet
from pyglet import shapes

import os


class DrawImage:

    def __init__(self, ImagePath):

        self.ImagePath = ImagePath

    def load(self):

        # абсолютный путь
        if os.path.exists(self.ImagePath):

            return pyglet.image.load(self.ImagePath)

        # путь рядом с проектом
        base_dir = os.getcwd()

        path = os.path.join(base_dir, self.ImagePath)

        if os.path.exists(path):

            return pyglet.image.load(path)

            
    def create_sprite(self, image, x=0, y=0, scale=1):

        if image is None:
            raise ValueError("Image is None — проверь load() и путь к файлу")

        sprite = pyglet.sprite.Sprite(
            img=image,
            x=x,
            y=y
        )

        sprite.scale = scale
        return sprite
    def draw(self):

        self.ImagePath.draw()

    def mv_x(self, speed, sprite):

        sprite.x += speed

    def mv_y(self, speed, sprite):

        sprite.y += speed

def createRect(x, y, w, h, c):
    square = shapes.Rectangle(x=x, y=y, width=w, height=h, color=c)
    return square

def drawRect(rect):
    rect.draw()