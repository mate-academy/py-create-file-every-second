from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        now = datetime.now()
        timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
        file_name = f"app-{now.hour}_{now.minute}_{now.second}.log"

        with open(file_name, "w", encoding="utf-8") as f:
            f.write(timestamp)

        with open(file_name, "r", encoding="utf-8") as f:
            content = f.read()

        print(f"{content} {file_name}", flush=True)

        sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
