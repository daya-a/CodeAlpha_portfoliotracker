# Predefined stock prices
stock_prices = {
    "das&co": 180,
    "tesla": 250,
    "xx": 140,
    "dio": 320,
    "google": 130
}

portfolio = {}
total_investment = 0

print("Welcome to the Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").strip().lower()
    if stock == 'done':
        break
    if stock not in stock_prices:
        print("Stock not found. Try again.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        investment = stock_prices[stock] * quantity
        portfolio[stock] = portfolio.get(stock, 0) + quantity
        total_investment += investment
        print(f"Added: {quantity} shares of {stock} worth ${investment}")
    except ValueError:
        print("Invalid quantity. Please enter a number.")

# Display result
print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    print(f"{stock}: {qty} shares × ${price} = ${value}")
print(f"\nTotal Investment Value: ${total_investment}")

# Optional: Save to file
save = input("\nWould you like to save the summary to a file? (yes/no): ").lower()
if save == 'yes':
    filename = input("Enter file name (with .txt or .csv): ")
    with open(filename, "w") as file:
        file.write("Stock,Quantity,Price,Value\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(f"{stock},{qty},{price},{value}\n")
        file.write(f"\nTotal Investment,,,{total_investment}\n")
    print(f"Portfolio saved to {filename}")
