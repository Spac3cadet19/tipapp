print("Welcome to my tip calculator")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15"))
people = int(input("How many people are there to split the bill ?"))
bill_with_tip = tip / 100 * bill + bill
print(bill_with_tip)
tip_percent = tip / 100
total_tip_amount = bill + tip_percent
total_bill = bill + total_tip_amount
bill_per_person = total_bill / people
final_amount = round(bill_per_person , 2)
print(f"The bill per person is: ${final_amount}")