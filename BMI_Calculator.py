print("Welcome to the Body Mass Index (BMI) Calculator!")

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in m: "))

bmi = round(weight / (height * height), 1)

if bmi < 18.5:
    print("You're BMI is " + str(bmi) + ". You are underweight.")
elif 18.5 <= bmi < 24.9:
    print("You're BMI is " + str(bmi) + ". You have a normal weight.")
elif 25 <= bmi < 29.9:
    print("You're BMI is " + str(bmi) + ". You are overweight.")
elif bmi >= 30:
    print("You're BMI is " + str(bmi) + ". You are obese.")
else:    
    print("Invalid input.")