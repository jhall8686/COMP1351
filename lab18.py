name_data = {}
with open("yob2021.txt", "r") as file:
    for line in file:
        info_for_name = line.rstrip().split(",")
        name = info_for_name[0]
        frequency = info_for_name[2]
        if name in name_data:
            name_data[name]+=int(frequency)
        else:
            name_data[name]=int(frequency)
count = 0
name = ""
freq = 0
for item in name_data.items():
    if item[0][0] == 'G' and item[1] > 7500:
        count += 1
        name = item[0]
        freq = item[1]




