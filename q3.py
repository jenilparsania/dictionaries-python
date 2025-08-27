"""
Make a dictionary with keys as subject name (physics, chemistry, etc.)
and values as their marks. Print the name of the subject which has marks
more than passing marks (above 33)

"""
marks = {

    "physics":90,
    "chemistry":78,
    "mathematics":31,
    "hindi":89,
    "social science":30

}

def passed(Dict:dict):
    for subject in Dict.keys():
        if Dict[subject] > 33:
            print(subject)


passed(marks)

print(marks.items())
for subject,mark in marks.items():
    if mark >=33:
        print(f"passed in : {subject}")