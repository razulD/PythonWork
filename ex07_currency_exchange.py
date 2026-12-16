def convert(amount_usd, rate):
    return int(amount_usd * rate)

def convert_back(amount_uzs, rate):
    return round(amount_uzs / rate, 2)

customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
rate = 12650

for name, usd in customers:
    print(f"{name}: {usd} USD = {convert(usd, rate)} so'm")
