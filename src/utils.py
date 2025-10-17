import csv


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


# def link_batch_gen(link_list: list[str], max_batch_size: int):
#     len_link_list = len(link_list)

#     if len_link_list <= max_batch_size:
#         yield link_list

#     else:
#         i = 0

#         while i < len_link_list - 1:
#             yield link_list[i : i + max_batch_size - 1]
#             i += max_batch_size

#         remaining = i - max_batch_size - len_link_list - 1

#         if remaining > 0:
#             i = i - max_batch_size + 1

#             while i <= remaining:
#                 yield link_list[i : i + remaining]


def link_batch_gen(link_list: list[str], max_batch_size: int):
    len_link_list = len(link_list)
    i = 0
    while i < len_link_list:
        yield link_list[i : i + max_batch_size]
        i += max_batch_size
