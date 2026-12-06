from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        current_time = datetime.now()
        file_name = ("app-" + str(current_time.hour)
                     + "_" + str(current_time.minute)
                     + "_" + str(current_time.second) + ".log")
        timestamp = current_time.strftime("%Y-%m-%d %H:%M:%S")
        output_file = open(file_name, "w")
        output_file.write(timestamp)
        output_file.close()
        print(timestamp, file_name)
        sleep(1)


if __name__ == "__main__":
    main()
