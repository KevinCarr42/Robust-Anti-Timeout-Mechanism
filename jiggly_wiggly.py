import pyautogui
import time
from pynput import keyboard
from pynput.mouse import Controller as MouseController


BPM = 128
JIGGLE_PIXELS = 5
INTERVAL = (60 / BPM) / 2

SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()
X_CENTER, Y_CENTER = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
mouse = MouseController()
running = True


def oh_no():
    mouse.position = (X_CENTER, Y_CENTER)


def try_n_move(px):
    try:
        pyautogui.moveRel(px, 0)
    except pyautogui.FailSafeException:
        movin = "wiggling" if int(time.time() % 2) else "jiggling"
        print(f"\t\tOh no! The mouse went off screen! Good thing this failsafe was overridden or we'd have to stop {movin}!")
        oh_no()


def jiggle():
    try_n_move(JIGGLE_PIXELS)


def wiggle():
    try_n_move(-JIGGLE_PIXELS)


def button_mash():
    pyautogui.press('scrolllock')
    pyautogui.press('scrolllock')
    pyautogui.press('shift')


def on_press(key):
    global running
    if key == keyboard.Key.esc:
        print("\n\tWiggling complete.\n")
        running = False
        return False


def main():
    global running
    
    print("\n\tJiggling has commenced.")
    print("\tPress ESC to stop...\n")
    
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    
    next_tick = time.perf_counter()
    
    jiggle_wiggle = True
    mash_the_buttons = 100
    while running:
        jiggle() if jiggle_wiggle else wiggle()
        jiggle_wiggle = not jiggle_wiggle
        
        if mash_the_buttons < 1:
            button_mash()
            mash_the_buttons = 100
        else:
            mash_the_buttons -= 1
        
        next_tick += INTERVAL
        sleep_time = next_tick - time.perf_counter()
        
        if sleep_time > 0:
            time.sleep(sleep_time)


if __name__ == "__main__":
    main()
