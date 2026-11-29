fp = open('fruits.txt', 'r')

data = fp.readlines()

print(f'data is {data}')
fp.close()  # explicitly closing the file because closing the file is important
# for conserving memory for the program
