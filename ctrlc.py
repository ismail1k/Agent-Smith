import multiprocessing
import time


def wait(name):
    try:
        time.sleep(30)
    except KeyboardInterrupt:
        print(name, "received Ctrl+C")


if __name__ == "__main__":
    process = multiprocessing.Process(target=wait, args=("worker",))
    process.start()
    wait("parent")
    process.join()