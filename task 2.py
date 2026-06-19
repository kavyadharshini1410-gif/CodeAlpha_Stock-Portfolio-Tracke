import csv
STOCK_PRICES = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "AMZN": 185, "MSFT": 420}

print("Available Stocks:", STOCK_PRICES)

portfolio = {}
while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in STOCK_PRICES:
        print("Stock not found!")
        continue
    qty = int(input(f"Enter quantity for {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Calculate and display results
results = [(s, STOCK_PRICES[s], q, STOCK_PRICES[s] * q) for s, q in portfolio.items()]
total = sum(r[3] for r in results)

print("\n--- Portfolio Summary ---")
for symbol, price, qty, value in results:
    print(f"{symbol}: {qty} x ${price} = ${value}")
print(f"Total Investment: ${total}")

# Save option
choice = input("\nSave as (1) TXT  (2) CSV  (3) Skip: ")
if choice == "1":
    with open("portfolio.txt", "w") as f:
        f.write("\n".join(f"{s}: {q} x ${p} = ${v}" for s, p, q, v in results))
        f.write(f"\nTotal: ${total}")
    print("Saved to portfolio.txt")
elif choice == "2":
    with open("portfolio.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Symbol", "Price", "Quantity", "Total Value"])
        w.writerows(results)
        w.writerow(["TOTAL", "", "", total])
    print("Saved to portfolio.csv")
