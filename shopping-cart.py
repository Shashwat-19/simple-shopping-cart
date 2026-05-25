# Shopping Cart Program

foods = []
prices = []
total = 0
while True:
    food = input("Enter the foods (q to quit): ").lower()
    if food != "q":
        foods.append(food)
        price = float(input(f"Enter the price of the {food}: $"))
        prices.append(price)
        total += price
    else:
        break
print("=========== Your Shopping Cart ===========")
print(f"Items that you have selected:")
for items in range(len(foods)):
    print(f" - {foods[items]} ----------------- ${prices[items]}")
print("="*42)
print(f"Your total amount would be ${total}")
print("="*42)