from datetime import datetime  # DO NOT CHANGE THIS IMPORT
import time


def main() -> None:

    while True:
        now = datetime.now()
        file_name = (f"app-{now.hour}_"
                     f"{now.minute}_"
                     f"{now.second}.log")
        file_content = (f"{now.year}-"
                        f"{now.month}-{now.day} "
                        f"{now.hour}:{now.minute}:"
                        f"{now.second}")
        with open(file_name, "w") as f:
            f.write(file_content)
        print(file_content + " " + file_name)
        time.sleep(1)


if __name__ == "__main__":
    main()
