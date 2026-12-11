countries = [
{"name":"Poland", "population":38000000},
{"name":"Germany", "population":138000000},
{"name":"Spain", "population":40000000},
{"name":"UK", "population":68000000},
{"name":"Norway", "population":22000000}
]

print('Country   Population')

for item in countries:
    print(f'{item["name"]}: {item["population"]}')

