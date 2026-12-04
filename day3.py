import csv
import time
import sys
import re
from collections import Counter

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

def get_trees(area_map):
    row_num = 0
    col_num = 0

    for row in area_map:
        for char in row:
            #print(f"Row: {row}; Char: {char} at ({col_num}, {row_num})")
            if char == "#":
                tree_list.append((col_num, row_num))
                tree_set.add((col_num, row_num))
            col_num += 1
        row_num += 1
        col_num = 0

def count_squares():
    side_length = 0
    num_squares = 0
    #print(tree_list)
    for i, (x, y) in enumerate(tree_list):
        #print(f"i: {i}")
        for j in range(i + 1, len(tree_list)):
            next_x, next_y = tree_list[j]
            if y == next_y:
                side_length = next_x - x
                #print(f"i: {i}, x: {x}, y: {y}, j: {j}, next_x: {next_x}, next_y: {next_y}, side_length: {side_length}")
                if (x, y + side_length) in tree_set and (x + side_length, y + side_length) in tree_set:
                    #print("SQUARE")
                    num_squares += 1
            else:
                break
    print(f"Number of squares is {num_squares}")

def count_squares_rotated():
    side_length = 0
    offset = 0
    num_squares = 0
    for i, (x, y) in enumerate(tree_list):
        #print(i)
        for j in range(i + 1, len(tree_list)):
            next_x, next_y = tree_list[j]
            side_length = next_x - x
            offset = next_y - y
            #print(f"i: {i}, x: {x}, y: {y}, j: {j}, next_x: {next_x}, next_y: {next_y}, side_length: {side_length}, offset: {offset}")
            if (x - offset, y + side_length) in tree_set and (x + side_length - offset, y + side_length + offset) in tree_set and side_length > 0:
                #print("SQUARE")
                num_squares +=1

    print(f"Number of rotated squares is {num_squares}")

#csv_file_path = 'AoC26 Day 03 Test.csv'
csv_file_path = 'AoC26 Day 03.csv'
data = read_csv_file(csv_file_path)

tree_list = []
tree_set = set()

get_trees(data)
#print(tree_list)
#print(tree_set)
count_squares()
count_squares_rotated()


#Print Performance Time
print(f"Time elapsed: {(time.perf_counter() - startTime)}s", file=sys.stderr)
