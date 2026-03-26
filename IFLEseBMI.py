weight = input("ener the weight in kg: ")
height = input("enter the height in m:")
count = float(weight) / float(height) ** 2
if count < 18.5:
    print("You are underweight. Your BMI is: " + str(count))
elif 18.5 <= count < 24.9:
    print("You have a normal weight. Your BMI is: " + str(count))
else:
    print("You are overweight. Your BMI is: " + str(count))
input("Press Enter to exit")  # To keep the console open after execution