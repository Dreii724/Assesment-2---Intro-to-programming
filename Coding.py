# Assessment 2
import time
print ("\n\t Vending Machine, Please wait...")
time.sleep(2.2)
menu = {"A1": {"ItemName": 'Water', "itemPrice": 1.00},
        "A2": {"ItemName": 'Mountain dew', "ItemPrice": 2.40},
        "A3": {"ItemName": '7up', "ItemPrice": 2.36},
        "B1": {"ItemName": 'KitKat',"ItemPrice": 1.95},
        "B2": {"ItemName": 'Lays chips', "ItemPrice": 7.49}, 
        "B3": {"ItemName": 'Vimto',"ItemPrice": 2.00},
        "C1": {"ItemName": 'Oman chips', "ItemPrice": 3.00},
        "C2": {"ItemName": 'bread',"ItemPrice": 1.70},
        "C3": {"ItemName": 'Doritos', "ItemPrice": 8.95}
        }

print ('  ======================================')
print ("  ||Welcome to Dreii's Vending Machine!||")
print ('  ======================================')

def menu_items():

    print("\n\t\t\tHere's our menu")
    print('\n============================================')
    
    for code, details in menu.items():
        
        item_name = details["ItemName"]
        
        item_price = details.get("ItemPrice") or details.get("itemPrice")
        
        print(f"Code: {code} | Item: {item_name:12} | Price: ${item_price:.2f}")

    print('============================================')


balance = 0

def cash_insert():
    global balance
    while True:
        try:
            input_cash = float(input("\nInsert cash (1-100 bills only): "))
        
            if 1 <= input_cash <= 100:
                balance += input_cash
                print(f"\nYour balance is {balance} dhs")
                break
            else:
                print("\nInvalid amount! Please enter cash between 1 and 100.")
        except ValueError:
            print("\nInvalid input. Please enter a number.")

def order():
    global balance
    print ("\nPlease wait..")
    time.sleep(1)
    print ('\n--- Order Process Started ---')
    consumer = input("\nPlease select your item code (Example: A1): ").strip().capitalize()
    if consumer not in menu:
        print ("\nInvalid Item code. Please try again!")
        return
    item_details = menu[consumer]
    item_name = item_details.get("ItemName")
    
    price = item_details.get("ItemPrice") or item_details.get("itemPrice")
    
    while True:
        insert_cash = input(f"\nWould you like to add more to your current balance of {balance} dhs?: ").strip().lower()
        if insert_cash == 'yes':
            cash_insert()
        elif insert_cash == 'no':
            print (f"\nYour current balance is {balance}.")
            print ("\nProceeding towards payment..")
            time.sleep(1)
            
        
        if balance < price:
            print(f"\nSorry, you need {price - balance:.2f} dhs more to buy {item_name}.")
            
        pay = input("\nWould you like to pay? Yes/No: ").strip().capitalize()
        if pay == 'Yes':
            balance = balance - price
            print (f"\mYou're order has successful, here's your {item_name}!")
            print (f"\nYou have {balance} dhs left in your balance.")
    
            cont = input("\nWould you like to continue shopping?: ").strip().capitalize()
            if cont == 'Yes':
                print ("\n\t\t\tLoading Menu...")
                time.sleep(1)
                menu_items()
                order()
                break
            elif cont == 'No':
                print ("Have a great day!")
                break
            else:
                print("\nThat's not a proper input. Please say Yes or No.")
        if pay == 'No':
            print ("\nYour purchase has been cancelled.")
            cont = input("\nWould you like to continue shopping?: ").strip().capitalize()
            if cont == 'Yes':
                order()
                break
            elif cont == 'No':
                print ("\nHave a great day!")
                break
            else:
                print("\nThat's not a proper input. Please say Yes or No.")
menu_items()
cash_insert()
order()