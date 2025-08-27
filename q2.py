"""
Make a dictionary with keys as subject name (physics, chemistry, etc.)
and values as their marks. Print the name of the subject with highest marks
scored.

"""
marks = {
    "physics":90,
    "chemistry":78,
    "mathematics":45
}
# xyz["gender"][0] = "mard"
highest = 0
for m in marks.keys():
    if marks[m] > highest:
        highest = marks[m]
        subject = m

print(f"The highest marks are {highest}")
print(f"The highest marks are in {subject}")