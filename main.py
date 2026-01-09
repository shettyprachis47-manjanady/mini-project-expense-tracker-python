#Expense Tracker Project

expensesList=[] #list of expenses in form of dictionary
print("welcome to expense tracker:")

while True:
    print("====MENU====")
    print("1. Add expense")
    print("2. view all expense")
    print("3. view total expense")
    print("4. Exit")

    choice=int(input("enter your choice:"))

#add expense
    if(choice == 1):
        date=input("at what date did you do your expense:")
        category=input("at what did you do expense(food,travel,makeup,books):")
        description=input("more detail:")
        amount=float(input("enter the amount:"))
       
        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        
        expensesList.append(expense)
        print("expenses added successfully")

#view all expenses
    elif(choice==2):
            if(len(expensesList)==0):
                print("no expenses added")
            else:
                print("====this is all your expenses====")
                count=1
                for eachexpense in expensesList:
                    print(f"expense number{count}->{eachexpense["date"]}, {eachexpense["category"]},{eachexpense["description"]},{eachexpense["amount"]}")
                    count=count+1
 
 #view total spent   
    elif(choice==3):
        total=0
        for eachexpense in expensesList:
            total=total+eachexpense["amount"]
        print("total expense=",total)
 
 #exit   
    elif(choice==4):
        print("thank you")
        break
    else:
        print("invalid choice.Try again")        
