# File reading and writing
# Working with different file formats (CSV, JSON)
# Exception handling
# Creating custom exceptions.
# basics of modules and packages

# file open modes:-
# write(w): if file does not exist, it will be created

# append(a): start writing at the end of the file

# , read(r), or

# read from the fruits.txt and copy to target.txt

with open("fruits.txt", "r") as source, open("target.txt", "w") as target:
    for line in source:
        target.write(line.upper())
