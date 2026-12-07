price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

print(price_list)

suma=0
for value in price_list.values():
    suma+=value
print(f"total value of the products before the discount: {round(suma,2)}")

for price in price_list:
    price_list[price] = round(0.9*price_list[price],2)

print(price_list)

suma2=0
for value in price_list.values():
    suma2+=value
print(f"total value of the products after the discount: {round(suma2,2)}")

print(sum(price_list.values()))