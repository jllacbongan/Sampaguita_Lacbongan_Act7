scores = []
def get_score():
    while True:
        score = int(input("Enter score: "))
        if score >= 0 and score <= 10:
            return score
        else:
            print("Invalid score! Enter a score from 0 to 10.")

for i in range(5):
    print(f"Enter Score {i + 1}: ", end="")
    score = get_score()
    scores.append(score)
original_scores = scores.copy()
print("\nOriginal Scores:", scores)
print("Backup successfully created.")

while True:
    print("\n===== JACKSTONES TOURNAMENT MENU =====")
    print("1. Display Scores")
    print("2. Add Score")
    print("3. Insert Score")
    print("4. Remove Score")
    print("5. Remove Last Score")
    print("6. Search Score")
    print("7. Generate Statistics")
    print("8. Sort Scores")
    print("9. Reverse Scores")
    print("10. Clear Scores")
    print("11. Restore Original Scores")
    print("12. Exit")
    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        print("Current Scores:", scores)
    elif choice == 2:
        print("Enter score to add:")
        score = get_score()
        scores.append(score)
        print("Updated Scores:", scores)
    elif choice == 3:
        print("Enter score to insert:")
        score = get_score()
        index = int(input("Enter index: "))
        if index >= 0 and index <= len(scores):
            scores.insert(index, score)
            print("Updated Scores:", scores)
        else:
            print("Invalid index!")
    elif choice == 4:
        score = int(input("Enter score to remove: "))
        if score in scores:
            scores.remove(score)
            print("Score successfully removed.")
            print("Updated Scores:", scores)
        else:
          print("Score not found.")
    elif choice == 5:
        if len(scores) > 0:
            removed = scores.pop()
            print("Last Score Removed:", removed)
            print("Updated Scores:", scores)
        else:
            print("The score list is empty.")
    elif choice == 6:
        score = int(input("Enter score to search: "))
        if score in scores:
            print("Number of Occurrences:", scores.count(score))
            print("First Index:", scores.index(score))
        else:
            print("Score not found.")
    elif choice == 7:
        if len(scores) > 0:
            print("\n===== SCORE STATISTICS =====")
            print("Scores:", scores)
            print("Number of Scores:", len(scores))
            print("Total Score:", sum(scores))
            average = sum (scores) / len (scores)
            print(f"Average Score: {average:.2f}")
            print("Highest Score:", max(scores))
            print("Lowest Score:", min(scores))
        else:
            print("No scores available for statistics.")
    elif choice == 8:
        print("[A] Ascending")
        print("[D] Descending")
        order = input("Enter sorting order: ").upper()
        if order == "A":
            scores.sort()
            print("Sorted Scores:", scores)
        elif order == "D":
            scores.sort(reverse=True)
            print("Sorted Scores:", scores)
        else:
            print("Invalid sorting order!")
    elif choice == 9:
        scores.reverse()
        print("Reversed Scores:", scores)
    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print("Current Scores:", scores)
    elif choice == 11:
        scores = original_scores.copy()
        print("Original scores successfully restored.")
        print("Current Scores:", scores)
    elif choice == 12:
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice! Please select from 1 to 12.")