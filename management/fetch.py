from os import remove

Max = int(input("enter the max number"))

if Max < 100:
    remove("lib")


elif 1000 <= Max <= 5000:
    print("sorry too big")

elif Max > 5000:
    print("too big")

else:
    remove( "fetch.js" )

