"""
Make a dictionary with keys as subject name (physics, chemistry, etc.)
and values as their marks. Print the highest marks scored


"""

marks = {
    "physics":90,
    "chemistry":78,
    "mathematics":45
}

def highMarks(Dict:dict):
    highest = 0
    for marks in Dict.values():
        if marks > highest:
            highest = marks

    print(highest)

highMarks(marks)
print("==============")
print(marks.keys())

