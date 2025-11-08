import smtplib
import random
import datetime as dt

my_email = "johnmanker1780@gmail.com"
my_password = "lwsovckqcsqcaqit"

now = dt.datetime.now()
day_of_week = now.weekday()
if day_of_week == 3:

	with open("quotes.txt","r") as file:
		quotes = file.readlines()
		quote = random.choice(quotes)
		with smtplib.SMTP("smtp.gmail.com") as connection:
			connection.starttls()
			connection.login(user=my_email,password=my_password)
			connection.sendmail(
				from_addr=my_email,
				to_addrs="122tanmay4021@sjcem.edu.in",
				msg=f"Subject:Quote\n\n{quote}."
			)