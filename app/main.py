from datetime import datetime
from time import sleep


def main() -> None:
    while True:
        dates = datetime.now()
        file_name = f"app-{dates.hour}_{dates.minute}_{dates.second}.log"
        timestamp = dates.strftime("%Y-%m-%d %H:%M:%S")

        with open(
                f"app-{dates.hour}_"
                f"{dates.minute}_{dates.second}."
                f"log", "w", encoding="utf-8") as file:
            file.write(timestamp)

        print(f"{timestamp} {file_name}")
        sleep(1)


if __name__ == "__main__":
    main()
