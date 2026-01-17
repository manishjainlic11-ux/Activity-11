cost_price=float(input("Enter the cost price: "))
selling_price=float(input("Enter the selling price: "))
if (cost_price<selling_price):
    amount=selling_price-cost_price
    print("The profit earned is: ",amount)
elif (cost_price==selling_price):
    print("you didnt get a profit or a loss!!!")
else:
        loss=cost_price-selling_price
        print("The loss is: ",loss)

