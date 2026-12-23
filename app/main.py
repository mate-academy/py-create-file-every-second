from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        timestamp = datetime.now()

        file_name = (
            f"app-{timestamp.hour}_"
            f"{timestamp.minute}_"
            f"{timestamp.second}.log"
        )

        timestamp_text = timestamp.strftime("%Y-%m-%d %H:%M:%S")

        with open(file_name, "w") as file:
            file.write(timestamp_text)

        print(f"{timestamp_text} {file_name}")

        sleep(1)


if __name__ == "__main__":
    main()
