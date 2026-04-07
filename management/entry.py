from enum import Enum
from os import remove
import json

from pymongo.common import validate_timeout_or_zero


#from tkinter import Entry


class Entry(Enum):
    A = "A"
    B = "B"
    C = "C"


entry_input = input("enter your entry:(A,B,C):").strip().upper()
name_input = input("enter your name")
registration_input = int(input("enter your registration"))


try:
    entry = Entry(entry_input)
    #print(f"your entry is {entry}")


except ValueError as e:
    print(e)
    exit(2)





if entry == Entry.A:
    print("you are young and ready to learn")

elif entry == Entry.B:
    print("you are a high school be sharp and continue to learn")

elif entry == Entry.C:
    print("you are a tertiary be sharp and continue be much greater")

else:
    print("you are not part of anything")
    #remove("www.google.com")



if 0 <= registration_input <= 1000:
    print("you are our first student")
    student = {
        "name" : name_input,
        "registration" : registration_input,
        "entry" : entry.value
    }
    with open ("student.json","w") as file:
        json.dump(student,file)

elif 1001 <= registration_input <= 2000:
    print("you are our second student")
    student = {
        "name" : name_input,
        "registration" : registration_input,
        "entry" : entry.value
    }
    with open("student2.json","w") as file:
        json.dump(student,file)

elif 2001 <= registration_input <= 3000:
    print("you are our third student")
    student = {
        "name" : name_input,
        "registration" : registration_input,
        "entry" : entry.value
    }
    with open ("student3.json","w") as file:
        json.dump(student,file)

else:
    print("you are not part of anything")
    #remove("www.instagram.com")





