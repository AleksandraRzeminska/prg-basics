products = {
'Laptop': 15,
'Desktop PC': 10,
'Monitor': 25,
'Keyboard': 50,
'Mouse': 60,
'External Hard Drive': 30,
'Printer': 12,
'Router': 20,
'USB Flash Drive': 100,
'Graphics Card': 8
}

for numer, (product, amount) in enumerate(products.items(), start=1):
    print(f"{numer}. {product}, {amount}")

print(list(products))

suma=0

for amount in products.values():   
    suma+=amount
print(f"The total number of products {suma}")
