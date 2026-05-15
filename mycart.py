item = []
price = []
total = 0

while True:
    cart = input("What is your shopping? ")

    if cart == "q":
        break

    try:
        prices = float(input("What is the price? "))
        price.append(prices)
        item.append(cart)

    except ValueError:
        print("Please enter a valid number!")

print("\n---- YOUR CART ----")

for cart in item:
    print(cart)

for p in price:
    total += p

print(f"Total: ${total}")