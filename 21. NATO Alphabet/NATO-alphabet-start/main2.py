import pandas

data = pandas.read_csv("nato_phonetic_alphabet.csv")

#Loop through rows of a data frame
for (index, rowed) in data.iterrows():
   # print(index)
   # print(row.letter)
   pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:

dict = {row.letter:row.code for (index,row) in data.iterrows()}
print(dict)


#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

user = input("Enter a word").upper()
result = [dict[key] for key in user]
print(result)
