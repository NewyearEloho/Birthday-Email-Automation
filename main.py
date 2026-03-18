import os
from dotenv import load_dotenv
load_dotenv()

import random
import smtplib
import datetime as dt
import pandas as pd

Email = os.getenv("MY_EMAIL")
password = os.getenv("MY_PASSWORD")



today = dt.datetime.now()
today_tuple =(today.month,today.day)
data =pd.read_csv("Birthdays.csv")
birthday_dict ={(data_row["month"], data_row["day"]): data_row for (index,data_row) in data.iterrows()}


if today_tuple in birthday_dict:
    letter_path = "letter_templates"
    all_letters = os.listdir(letter_path)
    chosen_letter = random.choice(all_letters)
    birthday_person = birthday_dict[today_tuple]
    name = birthday_person["name"]

    with open(f"{letter_path}/{chosen_letter}") as file:
        contents = file.read()
        personalized_letter = contents.replace("[NAME]",f"{name}")
        print(personalized_letter)
# 4. Send the letter generated in step 3 to that person's email address.
        with smtplib.SMTP("smtp.gmail.com",587) as connection:
            connection.starttls()
            connection.login(user= Email, password=password)
            connection.sendmail(from_addr=Email, to_addrs= birthday_person["email"],msg=f"Subject:HAPPY SUNDAY\n\n {personalized_letter}")

else:
     print("none")

