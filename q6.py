"""
Write a Python program to check if a dictionary is empty or not

"""
empty = dict()
not_empty = {"a":1}



def isEmpty(Dict:dict):
    count = 0
    for key in Dict.keys():
        count = count + 1
    
    if count == 0:
        print(f"{Dict} is empty")
    else:
        print(f"{Dict} is not empty")


isEmpty(empty)
isEmpty(not_empty)