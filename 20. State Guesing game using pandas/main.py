# with open("weather_data.csv") as data_file:
# 	data = data_file.readlines()
# 	print(data)

# import csv
# temp=[]
# with open("weather_data.csv") as data_files:
# 	data=csv.reader(data_files)
# 	next(data)
# 	for row in data:
# 		temp.append(int(row[1]))
# print(temp)

import pandas
import statistics


data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
# print(len(data["temp"]))
# print(statistics.mean(data["temp"]))
# print(sum(data["temp"])/len(data["temp"]))
# print(data["temp"].min())
# print(data["temp"].max())

# print(data[data.temp == data.temp.max()])
# monday = data[data.day == "Monday"]
# print((monday.temp*9/5 )+32)

# print(data["Primary Fur Color"].head(50))
gray = data[data["Primary Fur Color"] == "Gray"].shape[0]
black = data[data["Primary Fur Color"] == "Black"].shape[0]
cinnamon = data[data["Primary Fur Color"] == "Cinnamon"].shape[0]
data_dict = {
	"Fur":["Gray","Black","Cinnamon"],
	"Color":[gray,black,cinnamon]
}
data = pandas.DataFrame(data_dict)
data.to_csv("squirrel_data.csv")