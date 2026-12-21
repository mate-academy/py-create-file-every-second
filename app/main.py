from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None :
    while True:
        now = datetime.now()
        hours, minutes, seconds = now.hour, now.minute, now.second
        file_name = f"app-{hours}_{minutes}_{seconds}.log"
        file_now = open(file_name, "w")
        formatted_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file_now.write(formatted_time)
        print(formatted_time + " " + file_name)
        file_now.close()
        sleep(1)


if __name__ == "__main__":
    main()
