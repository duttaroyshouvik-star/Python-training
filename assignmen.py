# Step 1: Create an empty list to store scores
scores = []

# Step 2: Append the scores: 85, 90, 78, 92, 88
scores.append(85)
scores.append(90)
scores.append(78)
scores.append(92)
scores.append(88)
print("Item of list", scores)

# Step 3: Insert the score 80 at index 2
scores.insert(5, 80)
print("After inserting at index 5 : ", scores)

# Step 4: Remove the score 92 from the list
scores.remove(92)
print("After removing item : ", scores)

# Step 5: Sort the scores in ascending order
scores.sort()

# Step 6: Reverse the list
scores.reverse()

# Step 7: Find and print the maximum and minimum score
max_score = max(scores)
min_score = min(scores)
print("Maximum score: ", max_score)
print(f"Minimum score: {min_score}")

# Step 8: Check if 90 is in the list
if 90 in scores:
    print("90 is in the list.")
else:
    print("90 is not in the list.")

# Step 9: Print the total number of scores
print(f"Total number of scores: {len(scores)}")

# Step 10: Slice and print the first three scores
print("First three scores:", scores[:3])

# Optional: Print the final list for reference
print("Final scores list:", scores)

#Find last element of the list
print("Last element :", scores[-1])

#Replace the score with new score in index 2
scores[2]=95
print("Replace the score with new score in index 2 :", scores)

copy_list = scores
print("Copy the list :", copy_list)

score = 91
if score > 60:
    if score > 70:
        if score > 80:
            if score > 90:
                grade = 'A'
            else:
                grade = 'B'
        else:
            grade = 'C'
    else:
        grade = 'D'
else:
    grade = 'F'

# Print the result
print(f"The grade is: {grade}")
