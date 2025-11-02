menu={
    'Pizza': 40,
    'Pasta': 50,
    'Burger': 60,
    'Salad': 70,
    'Coffee': 80, 
}
print("Welcome to khana Khajana")
print ("Pizza:Rs40\nPasata:Rs50\n Burger:Rs60\nSalad:Rs 70\nCoffee:80")
order_total=0
item_1=input("Enter the name of item you want to order=")
if item_1 in menu:
    order_total+=menu[item_1]
    print("your item {item_1} has been added to your order")
else:
 print(f"Ordered item(item_1) is not available yet!")
another_order=input("do you want to add another item?(yes/no)")
if another_order=="yes":
    item_2=input("enter the name of second item=")
    if item_2 in menu:
      order_total += menu[item_2]
    print(f"item(item_2) has been added to order")
else:
    print(f"ordered item (item_2) is not avaiable!")
    print(f"the total amount of items to pay is (order_total)")