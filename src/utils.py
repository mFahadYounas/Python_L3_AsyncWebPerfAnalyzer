import csv


def load_links_csv(filename: str):
    link_list: list[str] = []
    try:
        with open(filename, "r") as csv_file:
            csv_reader = csv.reader(csv_file)
            next(csv_reader)
            for line in csv_reader:
                link_list.append(line[1])
    except FileNotFoundError:
        print("File not found!")
    return link_list
