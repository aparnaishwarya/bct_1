from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
from processor import process_csv

class CSVHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.src_path.endswith(".csv"):
            print("New CSV detected:", event.src_path)
            process_csv(event.src_path)

if __name__ == "__main__":
    path = "./data"

    observer = Observer()
    observer.schedule(CSVHandler(), path, recursive=False)
    observer.start()

    print("Watching 'data/' folder...")

    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()