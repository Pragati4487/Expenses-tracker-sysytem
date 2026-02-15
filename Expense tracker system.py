#Data

expenses={
 "Food":2000,
 "Travel":3000,
 "Shopping":2500
}
 
 #show All expenses
 
def show_expenses():
    print("All expenses:")
    for category, amount in expenses .items():
        print(category,":",amount)
    
 		
 #Calculate Total
 
def calc_total():
 	total=0
 	for amount in expenses.values():
 		total=total+amount
 	print("total amount:",total)
 		
 #Add expenses
 
def add_expenses():
    category = input("Enter category to add: ")
    amount = int(input("Enter amount: "))
    expenses[category] = amount   
    print("Added successfully")   
    
 		
 #highest expenses
 
def highest_expenses():
	max_amount=0
	top_category=""
	for category, amount in expenses.items():
		if(amount>max_amount):
			max_amount=amount
			top_category=category
	print("Highest category:",max_amount)
	
#search expense
 
def search_expenses():
	new_category=input("Enter category to search:")
	founde=False
	for category, amount in expenses.items():
		if(new_category==category):
			print(category,":",amount)
			found=True
	if found==False:
		print("category not found")
		
		
#Remove category

def remove_category():
	new_category=input("Enter category to remove:")
	found=False
	for category in list (expenses.keys()):
		if(new_category==category):
			del expenses[category]
			print("Remove successfully!")
			found=True
	if found==False:
		print("category not found")
		
#update expense

def update_expenses():
	new_category=input("Enter category to update:")
	found=False
	for category in list(expenses.keys()):
		if(new_category==category):
			new_amount=int(input("Enter new amount:"))
			expenses[category]=new_amount
			print("Update successfully!")
			found=True
	if found==False:
		print("category not found")
		
#Menu loop

while True:
	print("----------Expense Tracker Menu------")
	print("1.show all expenses")
	print("2.calculate total expense")
	print("3.Add expense")
	print("4.Find highest expense")
	print("5.search expense")
	print("6.remove expense")
	print("7.update exoense")
	print("8.Exit")
	
	choice=input("Enter your choice:")
	
	if(choice=="1"):
		show_expenses()
	elif(choice=="2"):
		calc_total()
	elif(choice=="3"):
		add_expenses()
	elif(choice=="4"):
		highest_expenses()
	elif(choice=="5"):
		search_expenses()
	elif(choice=="6"):
		remove_category()
	elif(choice=="7"):
		update_expenses()
	elif(choice=="8"):
		print("Existing program.....")
		break
	else:
		print("invalid choice!")
	
	
	