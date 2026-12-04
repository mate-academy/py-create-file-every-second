from datetime import datetime  # DO NOT CHANGE THIS IMPORT
from time import sleep


def main() -> None:
    while True:
        now = datetime.now()
        timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
        filename = now.strftime("app-%H_%M_%S.log")

        print(timestamp, filename)
        file_writing = open(filename, "w")
        file_writing.write(str(timestamp))
        file_writing.close()
        sleep(1)


if __name__ == "__main__":
    main()
