##################### Hard Starting Project ######################
import smtplib
import pandas as pd
import random
import datetime as dt

my_email = "johnmanker1780@gmail.com"
my_password = "lwsovckqcsqcaqit"

data = pd.read_csv("birthdays.csv")
today = dt.datetime.now()
date = (today.month,today.day)


birthday_dict = {(datarow["month"],datarow["day"]):datarow for (index,datarow) in data.iterrows()}

if date in birthday_dict:

	birthday_person = birthday_dict[date]
	file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
	with open(file_path) as file:
		content = file.read()
		new_content = content.replace("[NAME]",birthday_person["name"])

		with smtplib.SMTP("smtp.gmail.com",587) as connection:
			connection.starttls()
			connection.login(user=my_email, password=my_password)
			connection.sendmail(
				from_addr=my_email,
				to_addrs="122tanmay4021@sjcem.edu.in",
				msg=f"Subject:Hello\n\n{new_content}."
			)


#HINT 3: Then you could compare and see if today's month/day matches one of the keys in birthday_dict like this:
# if (today_month, today_day) in birthdays_dict:

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
# HINT: https://www.w3schools.com/python/ref_string_replace.asp

# 4. Send the letter generated in step 3 to that person's email address.
# HINT: Gmail(smtp.gmail.com), Yahoo(smtp.mail.yahoo.com), Hotmail(smtp.live.com), Outlook(smtp-mail.outlook.com)



