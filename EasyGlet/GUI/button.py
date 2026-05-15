import pyglet


class RectButton:
    def __init__(
        self,
        x,
        y,
        width,
        height,
        text="Button",
        color=(70, 70, 70),
        hover_color=(120, 120, 120),
        text_color=(255, 255, 255),
    ):

        self.x = x
        self.y = y
        self.width = width
        self.height = height

        self.color = color
        self.hover_color = hover_color

        self.hovered = False

        # прямоугольник
        self.rect = pyglet.shapes.Rectangle(
            x,
            y,
            width,
            height,
            color=color
        )

        # текст
        self.label = pyglet.text.Label(
            text,
            x=x + width // 2,
            y=y + height // 2,
            anchor_x="center",
            anchor_y="center",
            color=(*text_color, 255)
        )

    def draw(self):
        self.rect.draw()
        self.label.draw()

    def hover(self, mouse_x, mouse_y):

        self.hovered = (
            self.x <= mouse_x <= self.x + self.width
            and
            self.y <= mouse_y <= self.y + self.height
        )

        if self.hovered:
            self.rect.color = self.hover_color
        else:
            self.rect.color = self.color

    def clicked(self, mouse_x, mouse_y):

        return (
            self.x <= mouse_x <= self.x + self.width
            and
            self.y <= mouse_y <= self.y + self.height
        )


class ImageButton:
    def __init__(
        self,
        x,
        y,
        image_path,
        hover_scale=1.1
    ):

        self.image = pyglet.image.load(image_path)

        self.sprite = pyglet.sprite.Sprite(
            self.image,
            x=x,
            y=y
        )

        self.hover_scale = hover_scale
        self.normal_scale = 1

        self.width = self.sprite.width
        self.height = self.sprite.height

    def draw(self):
        self.sprite.draw()

    def hover(self, mouse_x, mouse_y):

        hovered = (
            self.sprite.x <= mouse_x <= self.sprite.x + self.width
            and
            self.sprite.y <= mouse_y <= self.sprite.y + self.height
        )

        if hovered:
            self.sprite.scale = self.hover_scale
        else:
            self.sprite.scale = self.normal_scale

    def clicked(self, mouse_x, mouse_y):

        return (
            self.sprite.x <= mouse_x <= self.sprite.x + self.width
            and
            self.sprite.y <= mouse_y <= self.sprite.y + self.height
        )