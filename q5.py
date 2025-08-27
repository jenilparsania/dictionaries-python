"""
Write a Python program to generate and print a dictionary that
contains a number (between 1 and n) in the form (x, x*x).
Sample Dictionary ( n = 5) :
Expected Output : {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

"""
# I would have to create a empty dict 
empty =  dict()
n = 5
for i in range(1,n+1):
    empty[i] = i*i

print(empty)


