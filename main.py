import time
import os
from datetime import datetime


def validate_time(input_time: str):
    try:
        return datetime.strptime(input_time, "%H:%M").strftime("%H:%M")
    except ValueError:
        return None


def get_alarm_time():
    while True:
        user_input = input("Set alarm (HH:MM): ")
        validated = validate_time(user_input)

        if validated:
            return validated

        print("Invalid format. Use HH:MM (24-hour).")


def play_alarm_sound():
    # Terminal beep (works on most systems)
    for _ in range(5):
        print("\a", end="", flush=True)  # ASCII bell
        time.sleep(0.5)

    # Optional fallback (Windows beep)
    if os.name == "nt":
        import winsound

        winsound.Beep(1000, 1000)


def show_countdown(alarm_time):
    print(f"Countdown started for {alarm_time}")

    while True:
        now = datetime.now()

        alarm_dt = datetime.strptime(alarm_time, "%H:%M").replace(
            year=now.year, month=now.month, day=now.day
        )

        diff = (alarm_dt - now).total_seconds()

        if diff <= 0:
            break

        hrs = int(diff // 3600)
        mins = int((diff % 3600) // 60)
        secs = int(diff % 60)

        print(f"\rTime left: {hrs:02d}:{mins:02d}:{secs:02d}", end="")
        time.sleep(1)

    print("\nTime's up!")


def wait_for_alarm(alarm_time):
    while True:
        now = datetime.now().strftime("%H:%M")
        if now == alarm_time:
            return
        time.sleep(1)


def main():
    alarm_time = get_alarm_time()

    show_countdown(alarm_time)
    wait_for_alarm(alarm_time)

    play_alarm_sound()


if __name__ == "__main__":
    main()
