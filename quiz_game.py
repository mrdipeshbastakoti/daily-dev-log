questions = [
    ("Which planet is known as the Red Planet?", ["Earth", "Mars", "Venus", "Jupiter"], "B"),
    ("What is the capital of Nepal?", ["Pokhara", "Delhi", "Kathmandu", "Seoul"], "C"),
    ("What does CPU stand for?", ["Central Processing Unit", "Computer Power Unit", "Central Program Utility", "Control Processing User"], "A"),
    ("What is 12 * 8?", ["84", "88", "92", "96"], "D"),
    ("Which ocean is the largest?", ["Atlantic", "Pacific", "Indian", "Arctic"], "B"),
    ("Which Python keyword defines a function?", ["func", "function", "def", "define"], "C"),
    ("How many bits are in one byte?", ["8", "4", "16", "32"], "A"),
    ("Which gas do plants absorb during photosynthesis?", ["Oxygen", "Nitrogen", "Hydrogen", "Carbon dioxide"], "D")
]


def play_quiz(name):
    score = 0
    mistakes = []
    letters = "ABCD"

    for number, (question, options, correct) in enumerate(questions, 1):
        print("\n" + "-" * 40)
        print(f"Question {number}/{len(questions)}")
        print(question)

        for letter, option in zip(letters, options):
            print(f"  {letter}. {option}")

        answer = input("Your answer: ").strip().upper()
        while answer not in ("A", "B", "C", "D"):
            answer = input("Please enter A, B, C or D: ").strip().upper()

        if answer == correct:
            score += 1
            print("Correct! +1 point")
        else:
            correct_text = options[letters.index(correct)]
            print(f"Incorrect. Answer: {correct_text}")
            mistakes.append((question, correct_text))

    percentage = score / len(questions) * 100
    print("\n" + "=" * 40)
    print(f"RESULTS | {name}")
    print(f"Score: {score}/{len(questions)} ({percentage:.0f}%)")
    print("Progress: [" + "#" * score + "-" * (len(questions) - score) + "]")

    if percentage == 100:
        print("Perfect score!")
    elif percentage >= 75:
        print("Great job!")
    elif percentage >= 50:
        print("Good effort. Keep practicing!")
    else:
        print("Keep learning and try again!")

    if mistakes:
        print("\nReview your mistakes:")
        for question, answer in mistakes:
            print(f"- {question}\n  Answer: {answer}")

    return score


def main():
    print("=" * 40)
    print("           QUIZ CHALLENGE")
    print("=" * 40)
    name = input("Enter your name: ").strip() or "Player"
    best_score = 0

    while True:
        score = play_quiz(name)
        best_score = max(best_score, score)
        print(f"Session best: {best_score}/{len(questions)}")
        again = input("\nPlay again? (y/n): ").strip().lower()

        while again not in ("y", "n"):
            again = input("Enter y or n: ").strip().lower()

        if again == "n":
            print(f"Thanks for playing, {name}!")
            break


if __name__ == "__main__":
    main()
