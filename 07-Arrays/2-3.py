# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
#suma kolumn
total_food=0
for week in monthly_expenses:
    total_food+=week[0]

total_transport=0
for week in monthly_expenses:
    total_transport+=week[1]

total_utilities=0
for week in monthly_expenses:
    total_utilities+=week[2]

#suma wierszy
week1=0
for value in monthly_expenses[0]:
    week1+=value

week2=0
for value in monthly_expenses[1]:
    week2+=value

week3=0
for value in monthly_expenses[2]:
    week3+=value

week4=0
for value in monthly_expenses[3]:
    week4+=value

#suma wszystkiego:
toatl_weeks=0
for week in monthly_expenses:
    for value in week:
        toatl_weeks+=value

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:',total_food)
print('Transport:',total_transport)
print('Utilities:',total_utilities)
print('Week 1:',week1)
print('Week 2:',week2)
print('Week 3:',week3)
print('Week 4:',week4)
print('---------------')
print('TOTAL:',toatl_weeks)
