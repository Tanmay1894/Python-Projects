from art import logo
def add(n1,n2):
	return n1+n2
def subtract(n1,n2):
	return n1-n2
def multiply(n1,n2):
	return n1*n2
def divide(n1,n2):
	return n1/n2
print(logo)
operation={"+":add,"-":subtract,"*":multiply,"/":divide}

def calculator():
	num1=int(input("Enter the first number for calculation:\n"))
	use_same_number=True
	while use_same_number:
		oper=input("Which operation do you ant to perform?\n+\n-\n*\n/\nType here: ")
		num2=int(input("Enter the second number for calculation:\n"))

		for x in operation:
			if x==oper:
				result=operation[x](num1,num2)
				print(f"Result : {result}")

		choice=input(f"Type 'y' to continue calculating with {result} or type 'n' to start new calculation:\n").lower()
		if choice=="y":
			num1=result
		else:
			print("\n"*50)
			use_same_number=False
			calculator()
calculator()