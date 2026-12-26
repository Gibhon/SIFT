from pathlib import Path
import time

def read_log(log_path: Path):
    if log_path.is_file():
        with open(log_path, "r", encoding="utf-8") as log_file:
            for line in log_file:
                yield line
    else:
        raise FileNotFoundError(f"Log File Not Found: {log_path}")


def read_csv(csv_path: Path):
    if csv_path.is_file():
        with open(csv_path, "r", encoding="utf-8") as csv_file:
            for line in csv_file:
                yield line
    else:
        raise FileNotFoundError(f"CSV File Not Found: {csv_path}")
        

def read_jsonl(jsonl_path:Path):
    if jsonl_path.is_file():
        with open(jsonl_path, "r", encoding="utf-8") as jsonl_file:
            for line in jsonl_file:
                yield line
    else:
        raise FileNotFoundError(f"Jsonl File Not Found: {jsonl_path}")




