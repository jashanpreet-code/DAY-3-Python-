count = 0
size = input("enter the size of pizza by m(medium), l(large), xl(xtra large) , s(small): ")
if size == "s":
    count = 100
elif size == "m":
    count = 200
elif size == "l":
    count = 300
elif size == "xl":
    count = 400
else:
    print("invalid size")
addon= input("do you want extra peporini yes(y) or no(n): ")
if addon == "y":
    if size == "s":
        count += 20
    if size == "m":
        count += 30
    if size == "l":
        count += 40
    if size == "xl":
        count += 50
elif addon == "n":
    count += 0
else:
    print("invalid addon choice")
print("the total price of pizza is: " + str(count))
    