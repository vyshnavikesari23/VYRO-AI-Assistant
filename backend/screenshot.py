import pyautogui

def take_screenshot():

    screenshot = pyautogui.screenshot()

    screenshot.save("screenshot.png")

    return "Screenshot saved as screenshot.png"