import os
import json

def add_call_log(staff_member, call_data):
    parent_folder = "logs"
    folder = staff_member.name.lower()
    full_folder_path = os.path.join(parent_folder, folder)
    os.makedirs(full_folder_path, exist_ok=True)
    file_path = os.path.join(full_folder_path, "call_log.json")


    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            try:
                logs = json.load(f)
            except json.JSONDecodeError:
                logs = []
    else:
        logs = []

    logs.append(call_data)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=4)    