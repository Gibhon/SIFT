from pathlib import Path

def read_log(log_path: Path):
    if not log_path.is_file():
        with open(log_path, "r", encoding="utf-8") as data:
            for line in data:
                yield line
    else:
        raise FileNotFoundError(f"Log File Not Found: {log_path}")


def read_csv(csv_path: Path):
    pass

# ! Json are Tricky
def read_json(json_path:Path):
    pass


