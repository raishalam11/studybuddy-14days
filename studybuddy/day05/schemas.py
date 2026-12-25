from pydantic import BaseModel, Field
from typing import List


class Flashcard(BaseModel):
    question: str = Field(description="Question for the flashcard")
    answer: str = Field(description="Answer to the flashcard")


class FlashcardSet(BaseModel):
    flashcards: List[Flashcard] = Field(
        description="A collection of exactly five flashcards"
    )


class QuizQuestion(BaseModel):
    question: str = Field(description="The quiz question")

    options: List[str] = Field(
        description="Exactly four answer options"
    )

    correct_index: int = Field(
        description="Index of the correct option, between 0 and 3"
    )
class QuizSet(BaseModel):
    questions: List[QuizQuestion] = Field(
        description="A collection of exactly three quiz questions"
    )
