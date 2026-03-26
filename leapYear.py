year = input("enter the Year:")
if int(year) > 0:
    print("this is a valid year " + year)
    if int(year) %4 == 0:
        if int(year) %100 == 0:
            if int(year) %400 == 0:
                print("this is a leap year " + year)
            else:
                print("this is not a leap year " + year)
else:
    print("this is not a leap year" +year)