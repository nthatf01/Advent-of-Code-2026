import csv
import time
import sys
import re

#Start Performance Counter
startTime = time.perf_counter()

def read_csv_file(file_path):
    data_list = []

    try:
        with open(file_path, mode = 'r', encoding = 'utf-8-sig') as csv_file:
            csv_reader = csv.reader(csv_file)

            for row in csv_reader:
                data_list.append(str(row)[2:-2])

        return data_list

    except FileNoteFoundError:
        print(f"Error: File not found at {file_path}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

#csv_file_path = 'AoC26 Day 01 Test.csv'
csv_file_path = 'AoC26 Day 01.csv'
data = read_csv_file(csv_file_path)

id_map = {}
id_list = []
id_product_max = 0
id_product_min = 0


#Read and count IDs into dictionary
for data_id in data:
    #print(data_id)
    if data_id in id_map:
        id_map[data_id] += 1
        #print(f"ID {data_id} already in id_map {id_map[data_id]} times")
    else:
        id_map[data_id] = 1

#Sort id_map, descending
id_map = dict(sorted(id_map.items(), key=lambda x: x[1], reverse=True))
#print(id_map)

#Created list of sorted IDs
id_list = list(id_map)
#print(id_list)

#Get product of top 3 IDs
id_product_max = int(id_list[0]) * int(id_list[1]) * int(id_list[2])
print(f"The product of the three most frequent IDs is {id_product_max}")

#Get product of bottom 3 IDs
id_product_min = int(id_list[len(id_list)-1]) * int(id_list[len(id_list)-2]) * int(id_list[len(id_list)-3])
print(f"The product of the three least frequent IDs is {id_product_min}")

#Print Performance Time
print(f"Time elapsed: {(time.perf_counter() - startTime)}s", file=sys.stderr)
