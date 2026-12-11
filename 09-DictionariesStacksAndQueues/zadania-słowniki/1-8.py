price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}


for key, value in price_list.items():
    print(key, value)

suma1=0
for value in price_list.values():
    suma1+=value
print(round(suma1,2))

for key in price_list:
    price_list[key] = round((0.9*price_list[key]),2)

for key, value in price_list.items():
    print(key, value)

suma2=0
for value in price_list.values():
    suma2+=value
print(round(suma2,2))

