from datetime import datetime
from time import sleep


def main() -> None:
    while True:
        file_name = (f"app-{datetime.now().hour}_"
                     f"{datetime.now().minute}_{datetime.now().second}.log")
        with open(file_name, "w") as f:
            actual_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(actual_date)
        print(f"{actual_date} {file_name}")
        sleep(1)


if __name__ == "__main__":
    main()
