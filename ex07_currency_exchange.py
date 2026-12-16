# 7. currency exchange
def to_uzs(usd, rate):
    return int(usd * rate)

def to_usd(uzs, rate):
    return round(uzs / rate, 2)

customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
rate = 12650

for name, amount in customers:
    print(f"{name}: {amount} USD = {to_uzs(amount, rate)} so'm")
