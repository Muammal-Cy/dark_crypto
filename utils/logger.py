"""
Logger Module
Logging operations and errors
"""

import datetime
import os

class Logger:
    @staticmethod
    def log(message, log_file="activity.log"):
        """Write a log message with timestamp"""
        try:
            os.makedirs(os.path.dirname(log_file), exist_ok=True)
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(log_file, "a", encoding='utf-8') as f:
                f.write(f"[{timestamp}] {message}\n")
            print(f"[LOG] {message}")
        except Exception as e:
            print(f"[!] Error writing log: {e}")
    
    @staticmethod
    def error(message, log_file="error.log"):
        """Write an error message to separate log"""
        try:
            os.makedirs(os.path.dirname(log_file), exist_ok=True)
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(log_file, "a", encoding='utf-8') as f:
                f.write(f"[{timestamp}] ERROR: {message}\n")
            print(f"[!] ERROR: {message}")
        except Exception as e:
            print(f"[!] Error writing error log: {e}")
