from time import sleep


class Timer:
    def __init__(self, duration: int = 300):  # seconds
        self.duration = duration
        self.remaining_time = duration
        self.paused = True

    def start(self) -> None:
        self.paused = False
        print("Starting timer..")

    def pause(self) -> None:
        self.paused = True
        print("Pausing timer..")

    def stop(self) -> None:
        self.remaining_time = 0
        print("Stopping timer..")

    def reset(self) -> None:
        self.remaining_time = self.duration
        self.paused = True

    def run(self) -> None:
        if not self.paused and self.remaining_time > 0:
            sleep(1)
            self.remaining_time -= 1

    def is_running(self) -> bool:
        return self.remaining_time != 0

    def get_display_time(self) -> str:
        minutes = self.remaining_time // 60
        seconds = self.remaining_time % 60
        formatted_minutes = f"0{minutes}" if minutes < 10 else minutes
        formatted_seconds = f"0{seconds}" if seconds < 10 else seconds

        return f"{formatted_minutes}:{formatted_seconds}"
