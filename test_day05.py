from studybuddy.chains import make_flashcards, make_quiz

topic = "Machine Learning"

print("\n========== FLASHCARDS ==========")

flashcards = make_flashcards(topic)

for i, card in enumerate(flashcards.flashcards, 1):
    print(f"\nFlashcard {i}")
    print("Q:", card.question)
    print("A:", card.answer)


print("\n========== QUIZ ==========")

questions = make_quiz(topic)

for i, question in enumerate(questions, 1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index}. {option}")

    print("Correct Index:", question.correct_index)
