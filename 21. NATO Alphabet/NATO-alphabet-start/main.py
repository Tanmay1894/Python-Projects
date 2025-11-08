student_dict = {
    "student": ["Angela", "James", "Lily"], 
    "score": [56, 76, 98]
}

#Looping through dictionaries:
for (key, value) in student_dict.items():
    #Access key and value
    pass

import pandas
# student_data_frame = pandas.DataFrame(student_dict)
#
# #Loop through rows of a data frame
# for (index, row) in student_data_frame.iterrows():
#     #Access index and row
#     #Access row.student or row.score
#     pass
data = pandas.read_csv("nato_phonetic_alphabet.csv")

#Loop through rows of a data frame
for (index, rowed) in data.iterrows():
   # print(index)
   # print(row.letter)
   pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
{"A": "Alfa", "B": "Bravo"}
dict = {row.letter:row.code for (index,row) in data.iterrows()}
print(dict)


#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

user ="HELLO"
result = [dict[key] for key in user]
print(result)