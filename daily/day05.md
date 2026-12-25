# 🚀 Day 5 – Generating Structured Outputs with LangChain

## 📌 Overview

Today, I explored how to generate structured and reliable AI responses using **LangChain and Pydantic**.

As part of my StudyBuddy project, I built two features: **Flashcard Generation** and **Quiz Generation** to make learning more interactive and organized.

## 🎯 What I Learned

- Understanding structured outputs in LLMs.
- Creating data models using Pydantic.
- Using `with_structured_output()` in LangChain.
- Validating AI-generated data.
- Generating consistent flashcards and MCQs.

## 💻 Implementation

### 1. Flashcard Generation

Built a chain that generates exactly **5 flashcards** for a given topic.

Each flashcard includes:
- Question
- Answer

Used Pydantic models: `Flashcard` and `FlashcardSet`.

### 2. Quiz Generation

Built a chain that generates exactly **3 multiple-choice questions (MCQs)**.

Each question includes:
- One question
- Four answer options
- Correct answer index

Used Pydantic models: `QuizQuestion` and `QuizSet`.

### 3. Data Validation

Added validation rules to ensure:

- Exactly 5 flashcards are generated.
- Exactly 3 quiz questions are generated.
- Every question has 4 answer options.
- Correct answer index stays between `0` and `3`.

## 🛠️ Technologies Used

- Python
- LangChain
- Google Gemini API
- Pydantic

## 💡 Key Takeaways

- Structured output makes AI responses easier to use in applications.
- Pydantic helps define and validate expected data formats.
- LangChain can generate structured responses using `with_structured_output()`.
- Validation helps maintain consistency in AI-generated learning materials.

## ✅ Outcome

Successfully built and tested flashcard and quiz generation features for **StudyBuddy**.

These features make AI-generated learning content more organized, consistent, and easier to process programmatically.

---

**Challenge:** 14 Days of AI Agents  
**Day:** 05  
**Learning Community:** Indian Data Club & Codebasics

**Learning by building, one day at a time! 🚀**
