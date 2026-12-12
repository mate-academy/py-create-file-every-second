from datetime import datetime
from time import sleep


def main() -> None:
    while True:
        time_now = datetime.now()
        date_and_today = (
            f"{time_now.year}-"
            f"{time_now.month}-"
            f"{time_now.day} "
            f"{time_now.hour}:"
            f"{time_now.minute}:"
            f"{time_now.second}"
        )

        file_name = (
            f"app-{time_now.hour}_{time_now.minute}_"
            f"{time_now.second}.log"
        )

        with open(file_name, "w") as file:
            file.write(f"{date_and_today}")

        print(date_and_today, file_name)
        sleep(1)


if __name__ == "__main__":
    main()
