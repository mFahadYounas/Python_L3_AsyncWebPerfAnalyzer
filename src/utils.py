import csv
import os


def load_links_csv(filename: str):
    link_list: list[str] = []
    try:
        with open(filename, "r") as csv_file:
            csv_reader = csv.reader(csv_file)
            next(csv_reader)
            for row in csv_reader:
                link_list.append(row[1])
    except FileNotFoundError:
        print("File not found!")
    return link_list


def link_batch_gen(link_list: list[str], max_batch_size: int):
    len_link_list = len(link_list)
    i = 0
    while i < len_link_list:
        yield link_list[i : i + max_batch_size]
        i += max_batch_size


def create_storage(folder_name: str, storage_file_name: str):
    if not os.path.exists(f"{folder_name}"):
        os.mkdir(folder_name)
    with open(f"{folder_name}/{storage_file_name}.txt", "w") as f:
        f.write("")


def save_text_content(content: str, file_name: str):
    try:
        with open(file_name, "a") as tf:
            tf.write(content)
    except FileNotFoundError:
        print("Storage file not found!")
