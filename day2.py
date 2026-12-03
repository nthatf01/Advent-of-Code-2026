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

def distance_traveled(passed_instructions):
    current_pos = "r"
    distance_traveled = 0

    for instruction_pos in passed_instructions:
        distance_traveled += distances[current_pos, instruction_pos]
        current_pos = instruction_pos

    return distance_traveled


#csv_file_path = 'AoC26 Day 02 Test.csv'
csv_file_path = 'AoC26 Day 02.csv'
data = read_csv_file(csv_file_path)

robot_instructions = data[0]

positions = ["r", "o", "y", "g", "b", "v"]
distances = {}
position_counts = Counter(robot_instructions)
sorted_instructions = ""

#Fill distances tuple
for i, start_pos in enumerate(positions):
    for j, end_pos in enumerate(positions):
        distances[start_pos, end_pos] = (j - i) % 6 or 6

#Create the sorted instructions for Part 2
sorted_instructions = (
    "r" * position_counts["r"] +
    "v" * position_counts["v"] +
    "b" * position_counts["b"] +
    "g" * position_counts["g"] +
    "y" * position_counts["y"] +
    "o" * position_counts["o"] )

print(f"The robot will travel a distance of {distance_traveled(robot_instructions)}")
print(f"The robot will travel a distance of {distance_traveled(sorted_instructions)} once sorted")

#Print Performance Time
print(f"Time elapsed: {(time.perf_counter() - startTime)}s", file=sys.stderr)
