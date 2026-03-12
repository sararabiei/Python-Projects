#bmi calculator + result giver
weight = int(input("what is your weight in kg? "))
height = float(input("what is your hight in m? "))
bmi = round(weight / height ** 2, 2)
print(f"your bmi is: {bmi}")
if bmi < 18.5:
    print("result: underweight")
elif bmi < 25:
    print("result: normal weight")
elif bmi < 30:
    print("result: overweight")
elif bmi < 35:
    print("result: obese")