from Window.Window import Window
from Input.keyboard import KeyBoard
import Drawing.Draw as draw

game = Window()
game.set_screen_size(800, 600, "EasyGlet")
window = game.Create_window()

keyboard = KeyBoard(window)

player = draw.createRect(100, 100, 30, 30, (0, 255, 0))

@window.event
def on_draw():
    window.clear()        
    player.x -= 5

    if keyboard.pressed("D"):
        player.x += 5

    draw.drawRect(player)

game.app_start()