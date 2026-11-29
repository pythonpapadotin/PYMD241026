
# with open('fruits.txt', 'r') as fp:
#     content = fp.read()
#     print("The content of the files are:-\n" + content)


# print('Code Done Executing')


with open('fruits.txt', 'r') as fp:
    for line in fp:
        print("Line # " + line)
