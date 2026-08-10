 
# CodeAlpha Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 180
}

portfolio = []

total_investment = 0

print("=" * 45)
print("       CODEALPHA STOCK PORTFOLIO TRACKER")
print("=" * 45)

print("\nAvailable stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter your stock investments.")
print("Type 'done' when you have finished.\n")

while True:

    stock = input("Enter stock name: ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available.")
        print("Please choose from the available stocks.\n")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.\n")
            continue

    except ValueError:
        print("Please enter a valid number.\n")
        continue

    price = stock_prices[stock]
    investment = price * quantity

    portfolio.append({
        "stock": stock,
        "quantity": quantity,
        "price": price,
        "investment": investment
    })

    total_investment += investment

    print(f"{stock} added successfully.")
    print(f"Investment value: ${investment}\n")


print("\n" + "=" * 45)
print("             PORTFOLIO SUMMARY")
print("=" * 45)

if len(portfolio) == 0:
    print("No stocks were added.")

else:
    for item in portfolio:
        print(
            f"{item['stock']} | "
            f"Quantity: {item['quantity']} | "
            f"Price: ${item['price']} | "
            f"Value: ${item['investment']}"
        )

    print("-" * 45)
    print(f"TOTAL INVESTMENT: ${total_investment}")

print("\nThank you for using the Stock Portfolio Tracker!")

