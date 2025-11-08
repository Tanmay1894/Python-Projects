from art import logo
print(logo)
print("Welcome to bidding Wars!!!!\n This is a 'First Price Sealed Bid Auction'")
bids = {}
stop = False
while not stop:
	name = input("What is your name :\n")
	amount = int(input("Enter your bidding amount($) :\n"))
	bids[name]=amount
	bidders = input("Are there any other bidders? Yes or No\n").lower()
	if bidders == "yes":
		print("\n" *100)
	else:
		stop=True
# temp=next(iter(bids)) or
# for x in bids:
# 	if bids[temp]<bids[x]:
# 		temp=x
# print(f"Congratulation {temp}!!!!!\n {temp} has won the auction with the highest amount of {bids[temp]}$")
temp=0
temp_name=""
for x in bids:
	if temp<bids[x]:
		temp=bids[x]
		temp_name=x
print("\n"*100)
print(f"Congratulation {temp_name}!!!!!\n {temp_name} has won the auction with the highest amount of {temp}$")