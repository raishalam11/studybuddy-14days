from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.templates import (
    EXPLAIN_TEMPLATE,
    STUDY_TEMPLATE,
    FLASHCARD_TEMPLATE,
    QUIZ_TEMPLATE
)

from studybuddy.schemas import FlashcardSet, QuizSet
from llm import llm

# Chain 1: Explain Chain
explain_prompt = ChatPromptTemplate.from_template(
    EXPLAIN_TEMPLATE
)

explain_chain = explain_prompt | llm | StrOutputParser()


# Chain 2: Study Chain
study_prompt = ChatPromptTemplate.from_template(
    STUDY_TEMPLATE
)

from langchain_core.runnables import RunnablePassthrough

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | study_prompt
    | llm
    | StrOutputParser()
)

# Chain 3: Flashcard Generation Chain
flashcard_prompt = ChatPromptTemplate.from_template(
    FLASHCARD_TEMPLATE
)

flashcard_chain = (
    flashcard_prompt
    | llm.with_structured_output(FlashcardSet)
)

# Chain 4: Quiz Generation Chain
quiz_prompt = ChatPromptTemplate.from_template(
    QUIZ_TEMPLATE
)

quiz_chain = (
    quiz_prompt
    | llm.with_structured_output(QuizSet)
)


def make_quiz(topic):
    result = quiz_chain.invoke({"topic": topic})

    questions = result.questions

    for question in questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have exactly 4 options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Correct index must be between 0 and 3.")

    if len(questions) != 3:
        raise ValueError("Quiz must contain exactly 3 questions.")

    return questions

def make_flashcards(topic):
    return flashcard_chain.invoke({"topic": topic})


def make_quiz(topic):
    result = quiz_chain.invoke({"topic": topic})
    questions = result.questions

    for question in questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have exactly 4 options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Correct index must be between 0 and 3.")

    if len(questions) != 3:
        raise ValueError("Quiz must contain exactly 3 questions.")

    return questions

# Chain 5: Stuff Summarization

from studybuddy.templates import (
    SUMMARIZE_TEMPLATE,
    MAP_TEMPLATE,
    REDUCE_TEMPLATE
)

stuff_prompt = ChatPromptTemplate.from_template(SUMMARIZE_TEMPLATE)
stuff_chain = stuff_prompt | llm | StrOutputParser()


# Chain 6: Map-Reduce Summarization

map_prompt = ChatPromptTemplate.from_template(MAP_TEMPLATE)
reduce_prompt = ChatPromptTemplate.from_template(REDUCE_TEMPLATE)

map_chain = map_prompt | llm | StrOutputParser()
reduce_chain = reduce_prompt | llm | StrOutputParser()


def summarize_stuff(text):
    return stuff_chain.invoke({"text": text[:12000]})


def summarize_map_reduce(text):
    chunk_size = 5000

    chunks = [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

    summaries = [
        map_chain.invoke({"text": chunk})
        for chunk in chunks
    ]

    combined = "\n\n".join(summaries)

    return reduce_chain.invoke({"text": combined[:12000]})

SUMMARIZE_TEMPLATE = """
Summarize the following document clearly.
Include:
- Main concepts
- Important points
- Key definitions
- Examples where relevant

Document:
{text}
"""

MAP_TEMPLATE = """
Extract the important concepts, facts, definitions and key points
from this section of a document.

Section:
{text}
"""

REDUCE_TEMPLATE = """
Combine the following section summaries into one well-organized,
easy-to-understand summary.

Remove repeated information and preserve all important concepts.

Section summaries:
{text}
"""