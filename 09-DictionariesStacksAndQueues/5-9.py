import csv

# 1. Wczytanie województw z pliku province.csv
provinces = {}   # słownik: {'D': 'Dolnośląskie', 'K': 'Małopolskie', ...}
car_counts = {}  # słownik: {'Dolnośląskie': 0, 'Małopolskie': 0, ...}

with open('province.csv', mode='r', encoding='utf-8') as csv_file:
    reader = csv.reader(csv_file)
    next(reader)  # pominięcie wiersza nagłówkowego (np. Letter,Name)
    
    for row in reader:
        if row:  # zabezpieczenie przed pustymi liniami
            letter = row[0].strip().upper()
            province_name = row[1].strip()
            
            provinces[letter] = province_name
            car_counts[province_name] = 0

# 2. Odczytanie tablic rejestracyjnych z pliku vehicle.txt i zliczenie pojazdów
with open('vehicle.txt', mode='r', encoding='utf-8') as txt_file:
    for line in txt_file:
        plate = line.strip().upper()
        if plate:
            first_letter = plate[0]  # pierwsza litera tablicy rejestracyjnej
            
            if first_letter in provinces:
                province_name = provinces[first_letter]
                car_counts[province_name] += 1

# 3. Wyświetlenie wyników dla każdego województwa
for province, count in car_counts.items():
    print(f"{province}: {count}")