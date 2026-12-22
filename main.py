##################### Extra Hard Starting Project ######################
import random
import os
import smtplib

import pandas
import datetime as dt

MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")
if not MY_EMAIL or not MY_PASSWORD:
    raise RuntimeError("Missing email and password")

# 1. Update the birthdays.csv
data = pandas.read_csv("birthdays.csv")
today = dt.datetime.now()
today_tuple = (today.month, today.day)



birthday_dict = {(data_row['month'],data_row['day']): data_row for (index, data_row) in data.iterrows()}

if today_tuple in birthday_dict:
    birthday_person = birthday_dict[today_tuple]
    file_path = f'letter_templates/letter_{random.randint(1,3)}.txt'
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace('[NAME]', birthday_person['name'])

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=15) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL, to_addrs=birthday_person['email'],
                            msg=f"Subject:Birthday Quotes\n\n{contents}")






#
