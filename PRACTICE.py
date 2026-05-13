def calc_xau(lot, entry, exit_price, trade_type):

    if trade_type == 'buy':
        return (exit_price - entry) * lot * 100

    elif trade_type == 'short':
        return (entry - exit_price) * lot * 100

    else:
        return "ERROR"


def main(lot, entry, exit_price, trade_type, pair):

    if pair == 'xauusd':
        return calc_xau(lot, entry, exit_price, trade_type)

    else:
        return "error"


# Inputs
pair = input("Enter currency pair: ").lower()

lot = float(input("Enter lot: "))

entry = float(input("Entry price: "))

exit_price = float(input("Exit price: "))

trade_type = input("Enter trade type: ").lower()


# Function call
result = main(lot, entry, exit_price, trade_type, pair)


# Output
print("Hello, pnl is:", result)