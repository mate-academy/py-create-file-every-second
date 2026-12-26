import time
from datetime import datetime  # DO NOT CHANGE THIS IMPORT


def main() -> None:
    while True:
        now = datetime.now()
        filename = (
            f"{now.year}-{now.month}-{now.day} "
            f"{now.hour}:{now.minute}:{now.second}.txt"
        )
        timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
        with open(filename, "w", encoding="utf-8") as file:
            file.write(timestamp)
        print(f"{timestamp} {filename}")
        time.sleep(1)


if __name__ == "__main__":
    main()
