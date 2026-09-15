import random
from datetime import date

questions = [
    {
        "q": "Which keyword defines a function?",
        "options": ["def", "function", "fun"],
        "answer": "a",
    },
    {
        "q": "Which symbol starts a comment in Python?",
        "options": ["//", "#", "--"],
        "answer": "b",
    },
    {
        "q": "What does len() return for a list?",
        "options": ["The last item", "The number of items", "The sum of items"],
        "answer": "b",
    },
    {
        "q": "Which module gives random numbers?",
        "options": ["math", "datetime", "random"],
        "answer": "c",
    },
    {
        "q": "What data type is True?",
        "options": ["int", "bool", "str"],
        "answer": "b",
    },
]


def ask_question(item, number):
    print(f"\nQuestion {number}: {item['q']}")
    for i in range(len(item["options"])):
        letter = chr(97 + i)
        print(f" {letter}) {item['options'][i]}")

    answer = input("Your answer: ").strip().lower()

    if answer == item["answer"]:
        print("Correct!")
        return True
    else:
        print("Wrong.")
        return False


def run_quiz():
    random.shuffle(questions)

    today = date.today().strftime("%d %B %Y")
    print(f"PYTHON QUIZ - {today}")
    print(f"{len(questions)} questions. Type the letter of your answer.")

    score = 0
    wrong_questions = []

    for index, item in enumerate(questions, start=1):
        correct = ask_question(item, index)
        if correct:
            score += 1
        else:
            wrong_questions.append(item["q"])

    percentage = round(score / len(questions) * 100, 1)

    print("\n--- RESULT ---")
    print(f"Score : {score} out of {len(questions)}")
    print(f"Percentage : {percentage}%")

    if percentage == 100:
        print("Perfect score - excellent!")
    elif percentage >= 80:
        print("Well done - a strong pass.")
    elif percentage >= 50:
        print("Not bad - keep practising.")
    else:
        print("Needs more revision.")

    # Bonus: list the questions they got wrong
    if wrong_questions:
        print("\nQuestions to revise:")
        for q in wrong_questions:
            print(f" - {q}")


run_quiz()
