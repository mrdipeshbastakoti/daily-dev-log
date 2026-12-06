questions = [
    ("What does print() do?\nA. Reads input\nB. Shows output\nC. Ends the program", "B"),
    ("Which symbol starts a comment?\nA. #\nB. @\nC. &", "A"),
    ("What is the result of 3 * 4?\nA. 7\nB. 34\nC. 12", "C"),
    ("Which keyword starts a condition?\nA. for\nB. if\nC. while", "B"),
    ("Which function reads what the user types?\nA. input()\nB. len()\nC. int()", "A"),
]

score = 0
print("Python Quiz Game")

for number, (question, correct_answer) in enumerate(questions, start=1):
    print(f"\n{number}. {question}")
    answer = input("Your answer (A, B, or C): ").strip().upper()

    while answer not in ("A", "B", "C"):
        answer = input("Please enter A, B, or C: ").strip().upper()

    if answer == correct_answer:
        print("Correct!")
        score += 1
    else:
        print(f"Incorrect. The correct answer is {correct_answer}.")

print(f"\nFinal score: {score}/{len(questions)}")
