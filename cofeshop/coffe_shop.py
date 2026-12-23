products =[ "coffee" ,"tea" , "cappuccino" , "water" , "orange juice"]
prices = [12 ,10 , 18 , 8 , 15]
quantity =[50 ,30 , 20 , 40 , 25]  
total_price = 0
remaining_quantity = 0
products.append("zaezae")
prices.append(20)
quantity.append(30)
def menu():
    print("Here are the available products:")
    for i in range(len(products)):
        print(f'{products[i]}: {prices[i]}DH ({quantity[i]} availableyes)')
def buy_product():
  total_price = 0
  while True:
    choice = input("what product you are looking for? ")
    if choice in products:
        index = products.index(choice)
        print(f"the product: {choice} \n the price : {prices[index]} DH \n the quantity available : {quantity[index]}")
    else:
        print("sorry, we don't have that product.")
        continue
    amount = int(input("how many do you want to buy? "))
    price = prices[index] 
    if amount > quantity[index]:
        print("sorry, we don't have enough quantity available.")
        continue
    else:
        print(f"remaining quantity: {quantity[index] - amount}")
    quantity[index] -= amount
    print(f"total: {price * amount} DH")
    total_price += price * amount 
    continue_choice = input("something else? (yes/no): ").lower()
    if continue_choice == "yes":
                continue
    elif continue_choice == "no":
        print("thank you for visiting our cafe!")
        break

    else:
        print("sorry, we don't have that product.")
    continue_choice = input("do you want to continue? (yes/no): ").lower()
    if continue_choice == "yes":
        continue
    elif continue_choice == "no":
        print("thank you for visiting our cafe!")
        break
  return total_price
     
def total():
    total_price = buy_product()
    print("thank you for visiting our cafe!")
    print(f"the total price of your order is: {total_price} DH") 
    print("see you next time!")


print("welcome to our shop")

interested= input("are you interested in the menu? yes/no:").lower()
if interested == "yes":
    menu()

else:
    print("next time")

do_you_want_to_buy = input("do you want to buy something? yes/no:").lower()
if do_you_want_to_buy == "yes":

    total()
