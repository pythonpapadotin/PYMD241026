# This is a module

import enum


class Fruit(enum.Enum):
    APPLE = 'apple'
    MANGO = 'mango'
    KIWI = 'kiwi'
    BANANA = 'banana'
    PINEAPPLE = 'pineapple'
    CUSTARD_APPLE = 'custard apple'
    DRAGON_FRUIT = 'dragon fruit'
    PEACH = 'peach'
    PEAR = 'pear'
    GRAPES = 'grapes'
    AVOCADO = 'avocado'
    ORANGE = 'orange'




vitamin_c_fruits = [Fruit.ORANGE.value, Fruit.GRAPES.value,
                    Fruit.KIWI.value, Fruit.PINEAPPLE.value]


def get_all_fruits():
    fruits_list = []
    for fruit in Fruit:
        fruits_list.append(fruit.value)
    return fruits_list


def check_if_fruit_contains_vitamin_c(fruit_value):
    return fruit_value in vitamin_c_fruits
