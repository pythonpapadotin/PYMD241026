try:
    a = 50
    b = int(input('Give me a number '))
    result = a / b
    with open("shyam.txt", 'r') as fp:
        print(fp.read())
except ZeroDivisionError:
    print('You can not divide a number by 0')
except FileNotFoundError:
    print('File does not exist!')
