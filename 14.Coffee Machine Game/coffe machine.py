import logo

def calculate(choice):
	global water,milk,coffee,money
	print("Please insert coins")
	quaters=float(input("How many Quaters?: "))
	dime=float(input("How many dime : "))
	nickle=float(input("How many nickle?: "))
	pennies=float(input("How many pennies?: "))

	total=quaters*0.25+dime*0.1+nickle*0.05+pennies*0.01
	total=round(total,2)

	if choice == "espresso" and total > 1.50:
		if water >= 50 and coffee >= 18:
			money+=1.50
			water-=50
			milk-=0
			coffee-=18
			return total-1.50
		else:
			print("Not enough resources.Money refunded")

	elif choice == "latte" and total > 2.50:
		if water >= 200 and milk >= 150 and coffee >= 24:
			money+=1.50
			water-=200
			milk-=150
			coffee-=24
			return total-2.50
		else:
			print("Not enough resources.Money refunded")

	elif choice == "cappuccino" and total > 3.00:
		if water >= 250 and milk >= 100 and coffee >= 24:
			money+=1.50
			water-=50
			milk-=0
			coffee-=18
			return total-3.00
		else:
			print("Not enough resources.Money refunded")

print(logo.logo)
water=300
milk=200
coffee=100
money=0
while True:
	choice=input("What would you like?\n"
				 "1. Espresso\n"
				 "2. Latte\n"
				 "3. Cappuccino\n:"
				 " Type 'report' to check resources.\n: ").lower()
	if choice=="report":
		print(f"Water:{water}\nMilk:{milk}\nCoffee:{coffee}\nMoney:{money}")
	else:
		change=calculate(choice)
		print(f"Enjoy your Coffee.\nHere's yours change ${change:2f}.")