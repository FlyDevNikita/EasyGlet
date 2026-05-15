import pyglet
from pyglet.window import key


class KeyBoard:

    def __init__(self, window):

        self.keys = key.KeyStateHandler()
        window.push_handlers(self.keys)

    def pressed(self, symbol):

        # если строка
        if isinstance(symbol, str):

            symbol = symbol.upper()

            if hasattr(key, symbol):
                symbol = getattr(key, symbol)

            else:
                return False

        return self.keys[symbol]