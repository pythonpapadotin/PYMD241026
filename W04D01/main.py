from food import *
from food.fruits import check_if_fruit_contains_vitamin_c


fruit_value = input('Which fruit you want to eat? ' + ",".join(get_all_fruits()) +
                    "\n")

result = check_if_fruit_contains_vitamin_c(fruit_value)

if result is True:
    print('Nice your fruit contains Vitamin C')
else:
    print('Enjoy your fruit!')
