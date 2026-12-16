
questions = [
    {
        "question": "Which is the largest planet in our solar system?",
        "options": ["Earth", "Jupiter", "Saturn", "Neptune"],
        "answer": "Jupiter"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Mercury", "Jupiter"],
        "answer": "Mars"
    },
    {
        "question": "What is the closest star to Earth?",
        "options": ["Sirius", "Proxima Centauri", "The Sun", "Polaris"],
        "answer": "The Sun"
    },
    {
        "question": "Which planet has the most prominent ring system?",
        "options": ["Uranus", "Jupiter", "Saturn", "Neptune"],
        "answer": "Saturn"
    },
    {
        "question": "What is the name of our galaxy?",
        "options": ["Andromeda", "Milky Way", "Whirlpool", "Sombrero"],
        "answer": "Milky Way"
    }
]

letter = ["A", "B", "C", "D"]

while True:
    score = 0

    for question in questions:
        print(question["question"])

        for index, option in enumerate(question["options"]):
            print(f"{letter[index]}. {option}")

        while True:
            user_answer = input("Enter your answer (A, B, C, or D): ").strip().upper()

            if user_answer in letter:
                break

            print("Invalid input. Please enter A, B, C, or D.")

        selected_index = letter.index(user_answer)
        selected_answer = question["options"][selected_index]

        if selected_answer == question["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect. The correct answer is:", question["answer"])

    print("--- Quiz Completed ---")
    print(f"Your Score is {score}/{len(questions)}")
    print(f"Your Percentage is {(score / len(questions)) * 100:.2f}%")
    if score == 5:
        print("Excellent! You got all the answers correct!")
    elif score >= 3:
        print("Good job! You got more than half correct!")
    else:
        print("Keep practicing!")

    play_again = input("Do you want to play again? (Y/N): ").strip().upper()

    if play_again != "Y":
        print("Thanks for playing!")
        break
