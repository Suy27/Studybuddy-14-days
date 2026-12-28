from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short, clear question testing one concept")
    answer: str = Field(description="A concise one-line answer")


class FlashcardSet(BaseModel):
    topic: str = Field(description="The study topic for these flashcards")
    cards: list[Flashcard] = Field(description="List of generated flashcards")


class QuizQuestion(BaseModel):
    question: str = Field(description="A clear multiple-choice question")
    options: list[str] = Field(
        description="Exactly 5 distinct answer choices (do not prefix with A/B/C/D)",
        min_length=4,
        max_length=4,
    )
    correct_index: int = Field(
        description="Zero-based index of the correct option (0, 1, 2, or 3)",
        ge=0,
        le=3,
    )


class QuizSet(BaseModel):
    topic: str = Field(description="The study topic for this quiz")
    questions: list[QuizQuestion] = Field(
        description="Exactly 5 multiple-choice quiz questions",
        min_length=5,
        max_length=5,
    )