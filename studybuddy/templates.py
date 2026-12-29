EXPLAIN_TEMPLATE = """
You are StudyBuddy, an expert AI tutor.

Explain the given topic at the following learning level:
{level}

Topic: {topic}

Instructions:
- Use language appropriate for the selected level.
- Explain concepts clearly.
- Include a real-world example.
- Keep the explanation structured and easy to understand.
"""

STUDY_TEMPLATE = """
You are StudyBuddy, an expert revision assistant.

Based on the following explanation, generate exactly
three important revision points.

Topic: {topic}

Explanation:
{explanation}

Instructions:
- Keep each point concise.
- Focus on important concepts.
- Make the points useful for exam revision.
"""
FLASHCARD_TEMPLATE = """
You are StudyBuddy, an expert AI tutor.

Generate exactly five flashcards about the following topic:

Topic: {topic}

Instructions:
- Each flashcard must contain one question and its answer.
- Cover important concepts.
- Keep questions clear and answers informative.
- Avoid repeating questions.
"""

QUIZ_TEMPLATE = """
You are StudyBuddy, an expert quiz generator.

Generate exactly three multiple-choice questions about:

Topic: {topic}

Instructions:
- Each question must have exactly four options.
- Provide one correct answer for each question.
- Set correct_index to the index of the correct option.
- Index must be between 0 and 3.
- Ensure questions test understanding of the topic.
- Avoid ambiguous questions.
"""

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