list = [1,2,3,4,5,6]

new_list=[2*n for n in list]
print(new_list)

weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}

weather_f = {day:(temp*9/5)+32 for (day,temp) in weather_c}

print(weather_f)