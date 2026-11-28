# logger.py
import sys
import datetime

class SilentLogger:
    def __init__(self):
        self.start_time = datetime.datetime.now()

    def log(self, message, level="INFO"):
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [{level}] {message}")
        sys.stdout.flush()

    def info(self, msg):
        self.log(msg, "INFO")

    def success(self, msg):
        self.log(msg, "SUCCESS")

    def error(self, msg):
        self.log(msg, "ERROR")

    def warning(self, msg):
        self.log(msg, "WARNING")
