import json
import pathlib


def save(data, folder_name, file_name):
    pathlib.Path(folder_name).mkdir(parents=True, exist_ok=True)
    path = pathlib.Path(folder_name) / file_name
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load(folder_name, file_name):
    path = pathlib.Path(folder_name) / file_name
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
