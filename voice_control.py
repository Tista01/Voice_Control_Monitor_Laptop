import speech_recognition as sr
import ctypes
import subprocess
import screen_brightness_control as sbc
import pyautogui
import time

# Windows monitor power control
WM_SYSCOMMAND = 0x0112
SC_MONITORPOWER = 0xF170

user32 = ctypes.windll.user32


def monitor_on():
    # -1 = Turn monitor on
    user32.SendMessageW(
        0xFFFF, WM_SYSCOMMAND, SC_MONITORPOWER, -1
    )
    print("Monitor ON")

def monitor_off():
    # 2 = Turn monitor off
    user32.SendMessageW(
        0xFFFF, WM_SYSCOMMAND, SC_MONITORPOWER, 2
    )
    print("Monitor OFF")


def increase_brightness():
    current = sbc.get_brightness()[0]
    new_value = min(current + 10, 100)
    sbc.set_brightness(new_value)
    print("Brightness:", new_value)


def decrease_brightness():
    current = sbc.get_brightness()[0]
    new_value = max(current - 10, 0)
    sbc.set_brightness(new_value)
    print("Brightness:", new_value)


def lock_pc():
    print("Locking computer...")
    user32.LockWorkStation()


def open_notepad():
    subprocess.Popen("notepad.exe")
    print("Opening Notepad")


def volume_up():
    pyautogui.press("volumeup")
    print("Volume increased")


def volume_down():
    pyautogui.press("volumedown")
    print("Volume decreased")


def process_command(command):
    command = command.lower()
    print("Recognized:", command)

    if "turn on monitor" in command:
        monitor_on()

    elif "turn off monitor" in command:
        monitor_off()

    elif "increase brightness" in command:
        increase_brightness()

    elif "decrease brightness" in command:
        decrease_brightness()

    elif "lock computer" in command:
        lock_pc()

    elif "open notepad" in command:
        open_notepad()

    elif "close notepad" in command:
        subprocess.Popen("taskkill /im notepad.exe /f", shell=True)
        print("Closing Notepad")

    elif "increase volume" in command:
        volume_up()

    elif "decrease volume" in command:
        volume_down()

    elif "open calculator" in command:
        subprocess.Popen("calc.exe")
        print("Opening Calculator")

    elif "close calculator" in command:
        subprocess.Popen("taskkill /im calc.exe /f", shell=True)
        print("Closing Calculator")
    

    elif "take screenshot" in command:
        screenshot = pyautogui.screenshot()
        screenshot.save("screenshot.png")
        print("Screenshot taken and saved as screenshot.png")

    elif "open browser" in command:
        subprocess.Popen("start chrome", shell=True)
        print("Opening Chrome browser")

    elif "close browser" in command:
        subprocess.Popen("taskkill /im chrome.exe /f", shell=True)
        print("Closing Chrome browser")

    elif "open calculator" in command:
        subprocess.Popen("calc.exe")
        print("Opening Calculator")

    elif "close calculator" in command:
        subprocess.Popen("taskkill /im calc.exe /f", shell=True)
        print("Closing Calculator")

    elif "open pictures folder" in command:
        subprocess.Popen("explorer.exe shell:PicturesLibrary")
        print("Opening Pictures folder")

    elif "close pictures folder" in command:
        subprocess.Popen("taskkill /im explorer.exe /f", shell=True)
        print("Closing Pictures folder")

    elif "stop program and go to desktop" in command:
        pyautogui.hotkey("win", "d")
        print("Program stopped and desktop opened")
        

    elif "exit" in command or "stop" in command:
        print("Voice control stopped")
        return False

    else:
        print("Command not recognized")

    return True


def main():
    recognizer = sr.Recognizer()

    try:
        microphone = sr.Microphone()
    except Exception as e:
        print("Microphone error:", e)
        return

    print("Voice Recognition PC Control Started")
    print("Speak a command...")

    with microphone as source:
        recognizer.adjust_for_ambient_noise(
            source, duration=1
        )

    running = True

    while running:
        try:
            with microphone as source:
                print("\nListening...")
                audio = recognizer.listen(
                    source, timeout=5, phrase_time_limit=5
                )

            command = recognizer.recognize_google(audio)
            running = process_command(command)

        except sr.WaitTimeoutError:
            print("No voice detected")

        except sr.UnknownValueError:
            print("Sorry, I could not understand")

        except sr.RequestError:
            print("Speech recognition service unavailable")

        except Exception as e:
            print("Error:", e)

        time.sleep(0.5)


if __name__ == "__main__":
    main()
