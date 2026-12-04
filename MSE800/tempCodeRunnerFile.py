def process_data_line(line):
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