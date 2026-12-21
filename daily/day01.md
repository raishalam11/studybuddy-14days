# Day 01 – Introduction to AI Agents

## 1. What Is an AI Agent?

An AI chatbot mainly responds to user questions, while an AI agent goes a step further. It can understand goals, make decisions, use external tools, and perform tasks to achieve specific objectives with minimal human intervention.

## 2. Understanding AI, ML, DL and Generative AI

Below are some real-world examples of each concept:

| Category | Examples |
|---|---|
| **Artificial Intelligence (AI)** | Video game bots, rule-based chatbots |
| **Machine Learning (ML)** | Netflix recommendations, credit card fraud detection |
| **Deep Learning (DL)** | Self-driving car vision, Alexa voice recognition |
| **Generative AI (GenAI)** | Midjourney image generation, Microsoft Copilot for text and code generation |

## 3. How Does a Large Language Model (LLM) Work?

A Large Language Model (LLM) generates text by predicting the next token (a small piece of text) based on the context of previous tokens. It continues this process until a complete response is generated.

LLM training generally involves three important stages:

1. **Pre-training:** Learning language patterns and relationships from large amounts of text data.
2. **Supervised Fine-Tuning (SFT):** Training the model to understand instructions and generate helpful responses.
3. **Reinforcement Learning from Human Feedback (RLHF):** Improving the model's responses using human feedback and preferences.

## 4. Experiment: Asking the Same Question Twice

I used Google Gemini to test whether asking the same question multiple times produces identical answers.

**Prompt:**

> Give me 3 catchy names for an AI study buddy app.

**First Response:**
- StudySpark
- MindMate
- Cramly

**Second Response:**
- BrainPulse
- StudySpark
- QuizWhiz AI

**Observation:**

Only one name, *StudySpark*, appeared in both responses. The other suggestions and their descriptions were different.

**What I Learned:**

AI models can generate different responses even when given the same prompt. This happens because language models use probabilistic token prediction, and their generation settings can introduce randomness.

## 5. Experiment: Identifying AI Hallucinations

To test how AI tools handle specific information they may not know, I asked three AI assistants the following question.

**Prompt:**

> What were the main points discussed in Indian Data Club's 14 Days of AI Agents induction call on 20 December 2026?

**Tools Tested:**
- Google Gemini
- ChatGPT
- Microsoft Copilot

**Observations:**

| AI Tool | Response |
|---|---|
| Gemini | Could not find reliable information about the meeting. |
| ChatGPT | Indicated that the actual meeting notes were unavailable. |
| Copilot | Suggested possible discussion topics but clearly identified them as assumptions rather than actual meeting details. |

**What I Learned:**

I could not identify a confirmed hallucination in this experiment. However, Copilot's suggested topics demonstrated how assumptions can sound like factual information if they are not clearly labelled.

## 6. Second Experiment: Testing a Non-Existent Book

For another test, I intentionally asked all three AI tools about a book that does not exist.

**Prompt:**

> Summarise Chapter 3 of Andrej Karpathy's 2019 book on AI agents.

**Observations:**

ChatGPT, Gemini and Copilot all identified that the referenced book did not exist instead of generating a fictional chapter summary.

**What I Learned:**

AI tools can sometimes recognise incorrect references and acknowledge when information is unavailable. However, this does not mean they are always free from hallucinations.

## 7. Key Takeaways

Through these experiments, I learned several important concepts:

- AI agents can perform tasks and use tools rather than simply responding to questions.
- LLMs generate text through next-token prediction.
- The same prompt can produce different responses due to probabilistic generation.
- AI tools can sometimes identify missing or incorrect information instead of making up answers.
- AI-generated information should always be verified, particularly when dealing with specific events, dates, meetings and references.
- Understanding AI limitations is just as important as learning its capabilities.

### Final Thoughts

This Day 01 activity helped me understand the fundamentals of AI agents, how LLMs generate responses, and why AI-generated information should not always be accepted without verification.

**My biggest takeaway: AI is a powerful assistant, but critical thinking and fact-checking are still essential when working with it.**
