from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        data_time = datetime.now()
        hours = data_time.hour
        minutes = data_time.minute
        seconds = data_time.second
        timestamp = data_time.strftime("%Y-%m-%d %H:%M:%S")
        file_name = f"app-{hours}_{minutes}_{seconds}.log"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(timestamp)
        print(f"{timestamp} {file_name}")
        sleep(1)


if __name__ == "__main__":
    main()
