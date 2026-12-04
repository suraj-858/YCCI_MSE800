# data = open(r"C:\Users\soora\Downloads\junk.txt", "r")
# for line in data:
#     print(line[0:-1])
# data.close()

# data = open(r"C:\Users\soora\Downloads\junk.txt", "r")
# lines = data.readlines()  #Get a list of all the lines in the files
# for line in lines:          #processes file line by line
#     print(line)             #Print the line without its final \n char
# data.close();

# Code for Data Processing Example

# infile = open(r"F:\YCCI_College\MSE800\Files\mean_temprature.txt","r")

# mean_temps = []
# for line in infile:
#     data = line.split(' ')
#     mean_temp = float(data[3])
#     mean_temps.append(mean_temp)
# print(max(mean_temps))
# infile.close()

# def process_data_line(line):
#     fields = line.strip().split(",")
#     date = fields[1]
#     month = int(date[4:6])
#     day = int(date[6:8])
#     sunshine = float(fields[3])
#     print(month, day, sunshine)

# with open(r"F:\YCCI_College\MSE800\Files\christchurch_sunshine.csv","r", encoding = "utf-8") as file:
#     line = file.readline()
#     while line and line.strip():
#         line = file.readline()
#     file.readline()
#     file.readline()
#     for line in file:
#         if not line.strip():
#             break
#         process_data_line(line)
#         # fields = line.strip().split(",")
#         # date = fields[1]
#         # print(int(date[4:6]), int(date[6:8]), float(fields[3]))

# with open(r"F:\YCCI_College\MSE800\Files\sunshine_output.csv","r","w", encoding = "utf-8") as output:
#     output.write("month,day,sunshine_hours\n")
#     for line in line[first_row:]:
#         if line.strip() =="":
#             break
#         fields = line.strip().split(",")
#         date = fields[1]
#         month = int(date[4:6])
#         day = int(date[6:8])
#         sunshine = float(fields[3])
#         output.write(f"{month},{day},{sunshine:.3f}\n")


#python for loops

# names = ["Ana", "Ben", "Chen"]
# names.append("Mia")
# for name in names:
#     print(f"Hi {name}!")

# Text-file lab

# with open(r"F:\YCCI_College\MSE800\Files\demo_file.txt", "r", encoding="utf-8") as source:
#     lines = source.readlines()
#     #print the first five lines.
#     for first_five_line in lines[:5]:
#         print(first_five_line.rstrip(), end="")

#     #Count lines containing "Fairy", ignoring capitalisation
#     fairy_count = 0

#     for line in lines:
#         if "fairy" in line.lower():
#             fairy_count += 1


# group_a = {"Ana", "Ben"}
# group_b = {"Ben", "Chen"}

# print(group_a.symmetric_difference(group_b))

# Modular namespaces

import math

# print(math.pi)
# print(math.sqrt(23.456))

# from math import pi, sqrt
# print(pi)
# print(sqrt(23.456))

def area(raduis):
    return math.pi * raduis ** 2

def circumference(radius):
    return 2 * math.pi * radius

# if __name__ == '__main__':
#     radius = 2
#     circle_area = area(radius)
#     circle_circumference = circumference(radius)
#     print(f"Area: {circle_area}")
#     print(f"Circumference: {circle_circumference}")






