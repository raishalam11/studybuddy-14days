# 🚀 Day 3 – Comparing Different LLM Models

## 📌 Overview

Today, I explored and compared three LLM models to understand how model size and providers affect response quality and generation speed.

The goal was to find out which model performs better when answering the same question with different AI personalities.

## 🧪 Models Tested

1. **Groq Large:** `openai/gpt-oss-120b`
2. **Groq Small:** `openai/gpt-oss-20b`
3. **Ollama Local:** `llama3.2 (3.2B)`

## 💬 Prompts & Experiment

I tested each model using three different personalities:

- 👨‍🏫 Patient Teacher
- 📝 Strict Examiner
- 🏏 Cricket Friend

**Common Question:** Explain Artificial Intelligence with an example.

## 📊 Experimental Results

| Model | Patient Teacher | Strict Examiner | Cricket Friend | Avg. Quality | Avg. Time |
|---|---:|---:|---:|---:|---:|
| Groq Large | 5/5 | 5/5 | 4.5/5 | 4.83/5 | 1.89 sec |
| Groq Small | 4.5/5 | 5/5 | 4.5/5 | 4.67/5 | 0.70 sec |
| Ollama Llama 3.2 | 4/5 | 3.5/5 | 4/5 | 3.83/5 | 2.08 sec |

## 🔍 Key Observations

- **Groq Large** achieved the highest average response quality.
- **Groq Small** delivered the fastest responses in this experiment.
- **Ollama** allowed me to run an LLM locally without depending on a cloud API.
- Different system prompts changed the response style and quality.

## ⚙️ Multi-Provider Integration

I also updated `llm.py` to support three LLM providers:

- Google Gemini API
- Groq – GPT-OSS models
- Ollama – Local Llama 3.2 model

The provider can be switched by updating the `LLM_PROVIDER` variable in the `.env` configuration file.

## 💡 My Key Takeaway

There is no single best model for every situation. Response quality, speed, and local execution capabilities all matter when choosing an LLM.

This experiment gave me a better understanding of model selection and will help me choose suitable models for **StudyBuddy**, my AI-powered learning assistant.

**Learning, testing, and building something new every day! 🚀**

## 🔗 Project Repository

[Explore StudyBuddy on GitHub]([YOUR_GITHUB_REPOSITORY_LINK](https://github.com/raishalam11/studybuddy-14days/))

**#14DaysOfAIAgents #IndianDataClub #Codebasics #GenerativeAI #LLM #Groq #Ollama #LangChain #Python #AIEngineering**
