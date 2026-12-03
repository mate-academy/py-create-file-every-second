from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        time_now = datetime.now()
        hours = time_now.hour
        minutes = time_now.minute
        seconds = time_now.second
        year = time_now.year
        month = time_now.month
        day = time_now.day
        result = time_now.strftime("%Y-%m-%d %H:%M:%S")
        file_name = f"app-{hours}_{minutes}_{seconds}.log"
        with open(file_name, "w") as file:
            file.write(f"{year}-{month}-{day} {hours}:{minutes}:{seconds}")
            print(result, file.name)
        sleep(1)


if __name__ == "__main__":
    main()
