def get_display_time(seconds_to_display: int) -> str:
    minutes = seconds_to_display // 60
    seconds = seconds_to_display % 60
    formatted_minutes = f"0{minutes}" if minutes < 10 else minutes
    formatted_seconds = f"0{seconds}" if seconds < 10 else seconds

    return f"{formatted_minutes}:{formatted_seconds}"
