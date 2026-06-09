stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 350
}

total_value = 0

print("Available Stocks:")
for stock in stocks:
    print(stock)

while True:
    stock_name = input("Enter stock symbol (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        investment = stocks[stock_name] * quantity
        total_value += investment
        print(f"Added {stock_name}: ${investment}")
    else:
        print("Stock not found!")

print(f"\nTotal Portfolio Value: ${total_value}")