from studybuddy.chains import make_flashcards, make_quiz

TOPIC = input("Enter topic (press Enter for 'prompt templates'): ").strip() or "prompt templates"
  # Swap with your topic if you prefer (e.g., "mean, median, and mode")

print(f"=== 5 FLASHCARDS: {TOPIC.upper()} ===")
flashcard_set = make_flashcards(TOPIC, count=5)
for i, card in enumerate(flashcard_set.cards, start=1):
    print(f"\nCard {i}")
    print(f"Q: {card.question}")
    print(f"A: {card.answer}")

print(f"\n=== TERMINAL QUIZ: {TOPIC.upper()} ===")
quiz_set = make_quiz(TOPIC, count=3)

# Explicit code validation for correct_index (as required by Day 5)
for idx, q in enumerate(quiz_set.questions, start=1):
    if not (0 <= q.correct_index <= 3):
        raise ValueError(f"Question {idx} has invalid correct_index: {q.correct_index}")
    if len(q.options) != 4:
        raise ValueError(f"Question {idx} must have exactly 4 options, got {len(q.options)}")

score = 0
for i, q in enumerate(quiz_set.questions, start=1):
    print(f"\nQ{i}: {q.question}")
    for opt_idx, option in enumerate(q.options):
        print(f"  {opt_idx}. {option}")

    while True:
        user_input = input("Your answer (0-3): ").strip()
        if user_input in {"0", "1", "2", "3"}:
            user_choice = int(user_input)
            break
        print("Please enter 0, 1, 2, or 3.")

    if user_choice == q.correct_index:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong. Correct answer was {q.correct_index}: {q.options[q.correct_index]}")

print(f"\nFinal Score: {score}/{len(quiz_set.questions)}")
