from pathlib import Path
from collections import Counter
from datetime import datetime
import re
import os
from readers import read_log

#SECTION: Helpers

def validate_date(date):
    try:
        datetime.strptime(date, "%b %d")
        return True
    except ValueError:
        return False
    
def validate_time(time):
    try:
        datetime.strptime(time, "%H:%M:%S")
        return True
    except ValueError:
        return False



def validate_log(line):
    if line.strip() == "":
        return "Rejected", "Empty Log Entry"

    metadata, _ , msg = line.partition("]: ")
    metadata_parts = metadata.split()
    
    if len(metadata_parts) != 5:
        return "Rejected", "Invalid Metadata Structure"

    date = " ".join(metadata_parts[:2])
    time, host_name, pid = metadata_parts[2:]

    if not validate_date(date):
        return "Rejected", "Invalid Date"
    
    if not validate_time(time):
        return "Rejected", "Invalid Time"

    if host_name != "LabSZ":
        return "Rejected", "Unknown Server"

    pid_status = re.fullmatch(pattern=r"sshd\[\d+", string= pid)
    if not pid_status:
        return "Rejected", "Invalid PID"

    if not msg.strip():
        return "Rejected", "No Log Message"

    return "Accepted", None
        

#SECTION: Cleaners

def cleaner_log_stream(stream, valid_file_path, reject_file_path, system_fault_records_path):
    data_dict = Counter()

    with open(valid_file_path, "w", encoding="utf-8") as valid_file, open(reject_file_path, "w", encoding = "utf-8") as reject_file, open(system_fault_records_path, "w", encoding="utf-8") as system_fault_records:
        for line in stream:
            data_dict["Total"] += 1
            status, reason =validate_log(line)

            if status == "Accepted":
                data_dict["Accepted"] += 1
                valid_file.write(line)

            elif status == "Rejected":
                data_dict["Rejected"] += 1
                data_dict[reason] += 1
                reject_file.write(f'{data_dict["Total"]}. {line.rstrip():<110} || Reason: {reason}\n')
                
            else:
                data_dict["System fault Count"] += 1
                system_fault_records.write(line)

    os.makedirs("Output", exist_ok=True)
    os.replace(valid_file_path, "Output/valid_logs.log")
    os.replace(reject_file_path, "Output/rejected_logs.log")
    os.replace(system_fault_records_path, "Output/system_faults_logs.log")

        
    return data_dict
    

def clean_csv():
    pass

def clean_json():
    pass




#SECTION: Tests
log_test = Path("/home/sponge/Documents/Projects/Sift/tests/fixtures/simple-test1.log")
log_real = Path("/home/sponge/Documents/Projects/Sift/data/SSH.log")

def test(generator_funct, cleaner):
    data = cleaner(generator_funct, "x.temp", "y.temp", "z.temp")
    return data

print(test(read_log(log_test), cleaner_log_stream))



