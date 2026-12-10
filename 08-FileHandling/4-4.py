

file_name = 'it_company.csv'

with open(file_name, 'r', encoding='utf-8') as file:
    count = 0
    for line in file:
        print(line, end='')
        count += 1
        
        if count % 5 == 0:
            input("\nPress Enter key...")
