name1 = input("enther your name (his): ")
name2 = input("enter the name (her)")

name = (name1 + name2).lower()
t = name.count("t")
r = name.count("r")
u = name.count("u")
e = name.count("e")
digit1 = t + r + u + e

l = name.count("l")
o = name.count("o")
v = name.count("v")
e = name.count("e")
digit2 = l + o + v + e

score = int(int(digit1) + int(digit2))
print(f"Your love score is: {score}")


# name1 = input("enter your name (his): ")
# name2 = input("enter the name (her): ")

# name = (name1 + name2).lower()

# # Count TRUE letters
# true_count = name.count("t") + name.count("r") + name.count("u") + name.count("e")

# # Count LOVE letters
# love_count = name.count("l") + name.count("o") + name.count("v") + name.count("e")

# # Calculate percentage
# total_score = true_count + love_count
# percentage = (total_score / (len(name))) * 50  # Divide by 2 to keep score under 100%
# final_score = min(round(percentage), 100)

# print(f"Your love score is: {final_score}%")

