from datetime import datetime
import time


def main() -> None:
    try:
        while True:
            datetime_now = datetime.now()
            hour = datetime_now.strftime("%H")
            minute = datetime_now.strftime("%M")
            second = datetime_now.strftime("%S")
            log_name = f"app-{hour}_{minute}_{second}.log"
            log_content = datetime_now.strftime("%Y-%m-%d %H:%M:%S")
            log_file = open(log_name, "a")
            log_file.write(log_content)
            log_file.close()
            print(datetime_now, log_name)
            time.sleep(1)
    except KeyboardInterrupt:
        raise


if __name__ == "__main__":
    main()
