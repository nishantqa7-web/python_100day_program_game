student_score = [500,11,190,90,88,16,29,19,91,76,96,25,29,76,27,276,300,400]

highest_score = max(student_score)

#print(highest_score)

# now using for loop
max_score=0
for highest in student_score:
    if highest > max_score:
        max_score = highest
print(max_score)


