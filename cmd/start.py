from timer import Timer


def start():
    activity = get_activity()
    activity_timer = Timer(5)

    activity_timer.start()

    while activity_timer.is_running():
        print_timer(activity_timer)
        activity_timer.run()

    print(
        "\033[K🔔 Time's up!\nTake a 5-minute break? Selecting no will end and save the session (y/n):")


def get_activity():
    print("What are you working on?")
    try:
        activity = input()
        if activity == "":
            print("Add an activity to continue..")
            get_activity()
    except KeyboardInterrupt:
        print("Pomodoro CLI was closed, bye!")
        exit()

    return activity


def print_timer(timer: Timer):
    print(f"Time remaining - {timer.get_display_time()}\r", end="", flush=True)
