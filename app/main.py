from datetime import datetime
from time import sleep


def main() -> None:
    while True:
        now = datetime.now()
        hours = now.hour
        minutes = now.minute
        seconds = now.second
        with open(f"app-{hours}_{minutes}_{seconds}.log", "w") as file:
            timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
            file.write(timestamp)
        sleep(1)
        print(timestamp, f"app-{hours}_{minutes}_{seconds}.log")


if __name__ == "__main__":
    main()
