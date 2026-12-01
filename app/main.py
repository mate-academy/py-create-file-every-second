from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        time_now = datetime.now()
        time_stamp = time_now.strftime("%Y-%m-%d %H:%M:%S")
        file_name = (
            f"app-{time_now.hour}"
            f"_{time_now.minute}"
            f"_{time_now.second}.log"
        )

        with open(file_name, "w") as file_object:
            file_object.write(time_stamp)
        print(time_stamp, file_name)

        sleep(1)


if __name__ == "__main__":
    main()
