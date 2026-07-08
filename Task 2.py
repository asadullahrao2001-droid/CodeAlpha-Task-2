# Stock Portfolio Tracker (with per-stock profit shown)

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 145,
    "META": 300,
    "NFLX": 400
}

portfolio = {}
total = 0
lines = []

lines.append("Stock Portfolio Summary")
lines.append("------------------------")

print("Stock Portfolio Tracker")
print("Available stocks:", list(stock_prices.keys()))
print("Jab data enter karna khatam ho jaye to 'done' likh dein")
print("")

while True:
    name = input("Stock name: ")
    name = name.strip().upper()

    if name == "DONE":
        break

    if name not in stock_prices:
        print("Ye stock list me nahi hai. Dobara try karein.")
        print("")
        continue

    qty_input = input("Quantity: ")

    if qty_input.isdigit() == False:
        print("Sirf number likhein.")
        print("")
        continue

    qty = int(qty_input)

    if qty <= 0:
        print("Quantity 0 se zyada honi chahiye.")
        print("")
        continue

    price = stock_prices[name]
    profit = qty * price

    total = total + profit

    if name in portfolio:
        portfolio[name] = portfolio[name] + qty
    else:
        portfolio[name] = qty

    print("Stock:", name)
    print("Quantity:", qty)
    print("Profit (Total Value):", profit)
    print("")

    line = name + " | Qty: " + str(qty) + " | Price: " + str(price) + " | Profit: " + str(profit)
    lines.append(line)

lines.append("------------------------")
lines.append("Total Investment (Total Profit): " + str(total))

print("")
for l in lines:
    print(l)

save = input("File me save karna hai? (yes/no): ")
save = save.strip().lower()

if save == "yes" or save == "y":
    file = open("portfolio_summary.txt", "w")
    for l in lines:
        file.write(l + "\n")
    file.close()
    print("Saved: portfolio_summary.txt")