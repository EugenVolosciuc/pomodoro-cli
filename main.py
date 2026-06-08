import sys
from cmd.start import start
from cmd.log import log
from cmd.stats import stats


def main():
    valid_commands = ('start', 'log', 'stats')
    if len(sys.argv) != 2 or sys.argv[1] not in valid_commands:
        print(f"Select a valid command: {", ".join(valid_commands)}")
        return

    command = sys.argv[1]
    match command:
        case 'start':
            start()
        case 'log':
            log()
        case 'stats':
            stats()


if __name__ == "__main__":
    main()
