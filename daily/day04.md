# 🚀 Day 4 – Building Chains and Workflows with LangChain

## 📌 Overview

Today, I learned how to build reusable workflows using **LangChain Chains**. I created two chains to explain topics and generate quick revision notes for my StudyBuddy project.

## 🎯 What I Learned

- Understanding LangChain Chains and workflows.
- Creating prompts using `ChatPromptTemplate`.
- Connecting components using LCEL (`|` operator).
- Using `.invoke()` for single inputs and `.batch()` for multiple inputs.
- Understanding the difference between workflows and AI agents.

## 💻 Implementation

### 1. Explain Chain (`explain_chain`)
Generates topic explanations based on the selected learning level.

### 2. Study Chain (`study_chain`)
- Explains the given topic.
- Generates exactly three revision points from the explanation.

### 3. Batch Processing

Tested the study workflow with three topics:

1. Artificial Intelligence
2. Deep Learning
3. Natural Language Processing

All three topics successfully generated explanations and revision points.

## 🔄 Workflow

```text
Topic + Learning Level
        ↓
   Explain Chain
        ↓
  Topic Explanation
        ↓
    Study Chain
        ↓
  3 Revision Points
```

## 💡 Key Learning: Workflow vs AI Agent

- **Workflow:** Follows predefined steps to complete a task.
- **AI Agent:** Can decide which actions or tools to use based on the task.

## ✅ Outcome

Successfully built and tested two reusable LangChain chains and used batch processing to generate learning materials for multiple topics.

**Project:** StudyBuddy – 14 Days of AI Agents

**Learning by building, one day at a time! 🚀**
