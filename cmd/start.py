from classes.timer import Timer
from utils.time import get_display_time
from classes.activity import Activity


def start():
    activity_name = get_activity_name()
    total_duration_seconds = run_activity_loop()

    activity = Activity(activity_name, total_duration_seconds)

    print(f"{activity.name} activity ended with a duration of {get_display_time(total_duration_seconds)}")

    # TODO: Save activity to a JSON file
    activity.save_to_file()


def run_activity_loop() -> int:
    total_duration_seconds = 0
    current_activity_duration = int(0.1 * 60)
    total_duration_seconds += current_activity_duration

    activity_timer = Timer(current_activity_duration)
    activity_timer.start()

    # TODO: add pause and stop controls
    while activity_timer.is_running():
        print_timer(activity_timer)
        activity_timer.run()

    will_pause = get_yes_no_answer(
        "\033[K🔔 Time's up!\nTake a 5-minute break?")

    if will_pause:
        current_pause_duration = int(0.05 * 60)
        total_duration_seconds += current_pause_duration

        pause_timer = Timer(current_pause_duration)
        pause_timer.start()

        while pause_timer.is_running():
            print_timer(pause_timer)
            pause_timer.run()

    will_continue = get_yes_no_answer(
        "Do you want to continue this activity session?")

    if will_continue:
        total_duration_seconds += run_activity_loop()

    return total_duration_seconds


def get_activity_name() -> str:
    print("What are you working on?")
    try:
        activity = input()
        if activity == "":
            print("Add an activity to continue..")
            get_activity_name()
    except KeyboardInterrupt:
        print("Pomodoro CLI was closed, bye!")
        exit()

    return activity


def get_yes_no_answer(prompt: str) -> bool:
    print(f"{prompt} (y/n):")
    try:
        answer = input()

        match answer.lower():
            case 'y':
                return True
            case 'n':
                return False
            case _:
                print("Choose y or n..")
                return get_yes_no_answer(prompt)
    except KeyboardInterrupt:
        print("Pomodoro CLI was closed, bye!")
        exit()


def print_timer(timer: Timer):
    print(
        f"Time remaining - {get_display_time(timer.remaining_time)}\r", end="", flush=True)
