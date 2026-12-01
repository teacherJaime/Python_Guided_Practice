#Bill split calculator
#User inputs the bill amount and tip percentage.
bill = float(input("Insert the amount of the bill: "))
tip_percentage = float(input("Insert the tip percentage: "))
#Tip amount and total are calculated.
tip = (tip_percentage / 100) * bill
total = bill + tip
print(f"The total amount to be paid is: ${total:.2f}")
#User inputs the number of people splitting the bill and the amount each person should pay is calculated.
print(f"How many people are splitting the bill?")
people = int(input())
if people == 1:
    print("You are paying the full amount.")
else:
    split = total / people
    print(f"Each person should pay: ${split:.2f}")