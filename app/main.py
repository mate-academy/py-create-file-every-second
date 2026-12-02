from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        now = datetime.now()
        timestamp = now.isoformat(sep=" ", timespec="seconds")
        filename = f"app-{now.hour}_{now.minute}_{now.second}.log"

        with open(filename, "w", encoding="utf-8") as log_file:
            log_file.write(timestamp)

        print(f"{timestamp} {filename}", flush=True)
        sleep(1)


if __name__ == "__main__":
    main()
