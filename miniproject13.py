menu = {
    "pizza" :140,
    "sandwich" : 120,
    "burger" : 50,
    "dhosa" : 120,
    "gujrati dish" : 130,
    "punjabi dish" : 150
}


print("WELCOME TO PYTHON-CAFE")
print("pizza : RS 140\nsandwich : RS 120\nburger : RS 50\ndhosa : RS 120\ngujrati dish : RS 130\npunjabi dish : RS 150")
    
order_amount = 0
name = input("enter your name:")
item1 = input("enter the name of item you want to order:")

if item1 in menu:
    order_amount+=menu[item1]
    print(f"your item {item1} has been added to your order")
else:
    print(f"your item {item1} is not available in our cafe")

        
another_order = input("do you want to add another item in your order? (yes/no)")

if another_order=="yes":
    item2 = input("enter the name of item you want to order:")
    if item2 in menu:
        order_amount+=menu[item2]
        print(f"your item {item2} has been added to your order")
    # else:
    #     print(f"your item {item2} is not available in our cafe")    
        another_order = input("do you want to add another item in your order? (yes/no)")
        if another_order=="yes":
            item3 = input("enter the name of item you want to order:")
            if item3 in menu:
                order_amount+=menu[item3]
                print(f"your item {item3} has been added to your order")
            else:
                print(f"your item {item2} is not available in our cafe")
    else:
        print("your item {item2} is not available in our cafe")
print(f"\nyour order is {item1}")  
print(f"THANK YOU {name.capitalize()} ,your order is confirm")
print(f"{name.capitalize()} you have to pay RS {order_amount}")
print(f"THANK YOU {name.capitalize()}, FOR BEING OUR CAFE GUEST ")

    
 
# another_order = input("do you want to add another item in your order? (yes/no)")

# if another_order=="yes":
#     item3 = input("enter the name of item you want to order:")
#     if item3 in menu:
#         order_amount+=menu[item3]
#         print(f"your item {item3} has been added to your order")
# else:
#     print(f"your item {item3} is not available in our cafe")

 
# print(f"your order is {item1},{item2} & {item3}")  

# print(f" THANK YOU {name} ,your order is finally confirm")

# print(f"{name} you have to pay RS {order_amount}")

# print(f"THANK YOU {name}, FOR BEING OUR CAFE GUEST ")



        


