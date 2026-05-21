from pynput import keyboard
import time

last_activity = time.time()

silent_mode = False
deep_work_start = None


def on_press(key):
    global last_activity
    global silent_mode
    global deep_work_start

    last_activity = time.time()

    if silent_mode:
        print("\nActivity Resumed\n")
        silent_mode = False

    if deep_work_start is None:
        deep_work_start = time.time()


def save_session(duration):
    with open("sessions.txt", "a") as file:
        file.write(
            f"Deep Work Session: {int(duration)} seconds\n"
        )


def start_tracker():
    global silent_mode
    global deep_work_start

    listener = keyboard.Listener(on_press=on_press)
    listener.start()

    print("=" * 40)
    print("      SILENCE DETECTOR PRO")
    print("=" * 40)

    print("\nTracking Started...")
    print("Stop typing for 10 seconds to trigger silence detection.\n")

    while True:
        current_time = time.time()

        idle_time = current_time - last_activity

        # Silence Detection
        if idle_time > 10:
            if not silent_mode:
                silent_mode = True

                now = time.strftime("%H:%M:%S")

                print(f"\n[{now}] Silence Detected")
                print(f"Idle Time: {int(idle_time)} seconds")

                # Save deep work session
                if deep_work_start:
                    session_duration = current_time - deep_work_start

                    if session_duration > 20:
                        print(
                            f"Deep Work Session Completed: "
                            f"{int(session_duration)} seconds"
                        )

                        save_session(session_duration)

                    deep_work_start = None

        time.sleep(2)