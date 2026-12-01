import pyautogui


def move_mouse(x, y):
    screen_width, screen_height = pyautogui.size()

    screen_x = int(x * screen_width)
    screen_y = int(y * screen_height)

    pyautogui.moveTo(screen_x, screen_y)