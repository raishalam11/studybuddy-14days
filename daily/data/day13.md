
# Day 13: StudyBuddy v0.3 – Building My First AI Agent with n8n

## Overview

Yesterday, I built a fixed AI workflow using n8n, where each step followed a predefined sequence. Today, I took the next step by turning StudyBuddy into an **AI Agent**.

Unlike a traditional workflow, an AI Agent can understand a user's question, decide which tool is needed, use that tool, and generate an appropriate response.

I equipped StudyBuddy with three important components:

- **Chat Model:** Acts as the brain of the agent.
- **Memory:** Stores previous conversation details.
- **Tools:** Provides access to external information and calculations.

This was my first experience building an AI Agent using n8n, and it helped me understand how agents make decisions and interact with different tools.

![StudyBuddy AI Agent remembering the conversation](../n8n/n8n_AI_Agent.png)

## Key Concepts Learned

- **Basic LLM Chain vs. AI Agent:** A chain follows a predefined sequence of steps. An AI Agent can decide which steps or tools are required based on the user's question.

- **Chat Model (Brain):** The language model understands questions, makes decisions, and generates responses. I used Groq's `openai/gpt-oss-120b`, the same model used in my Python-based StudyBuddy project.

- **Simple Memory:** Stores recent conversation history so the agent can remember previous messages and maintain context. I configured it to remember the last 5 messages.

- **Tools (Actions):** Allow the agent to perform specific tasks. I connected Wikipedia for retrieving information and Calculator for mathematical operations.

- **System Message:** Defines the agent's role, behavior, instructions, and rules for using available tools. Clear instructions help the agent choose the appropriate tool.

- **Execution Logs:** The Executions tab allows me to inspect how the agent processes a request, loads memory, calls the language model, uses tools, and generates the final response.

## Building the StudyBuddy AI Agent

I created a new n8n workflow where StudyBuddy works as an interactive AI study assistant.

### Workflow Components

| Component | Node | Purpose |
|---|---|---|
| 1 | Chat Trigger | Starts the agent whenever I send a message. |
| 2 | AI Agent | Understands the question and decides how to respond. |
| 3 | Groq Chat Model | Provides the language model for the agent. |
| 4 | Simple Memory | Remembers the last 5 messages in the conversation. |
| 5 | Wikipedia | Retrieves background information, facts, names, and dates. |
| 6 | Calculator | Performs mathematical calculations. |

### StudyBuddy System Message

I configured the following system instructions to define how my AI Agent should behave:

```text
You are StudyBuddy, a friendly AI study assistant for a beginner learning generative AI.

Rules:
1. Use the Wikipedia tool whenever you need background facts, names or dates. Don't guess them.
2. Always use the Calculator tool for any arithmetic instead of working it out yourself.
3. Keep explanations clear, beginner-friendly and under 150 words, in simple words.
4. Remember what the learner tells you (like the topic they're studying) and use it in later answers.
5. End every explanation with one short check-your-understanding question.
```

These instructions help StudyBuddy provide simple explanations, use the correct tools, and remember the learner's study topic.

## Testing the AI Agent

I tested StudyBuddy with four different questions to check its ability to understand instructions, select tools, perform calculations, and remember previous conversations.

| Test | My Question | What I Tested | Result |
|---|---|---|---|
| 1 | Hi! Today I'm studying generative AI, especially transformers. | Understanding and remembering my study topic. | Explained transformers, including tokens, self-attention, parallel processing, and positional encoding. |
| 2 | Who introduced the Transformer paper and when? | Wikipedia tool integration. | Retrieved information about the paper *Attention Is All You Need*, published in 2017 by Vaswani and co-authors. |
| 3 | If an attention matrix is 512 by 512, how many cells is that? | Calculator tool integration. | Calculated the result as 262,144 cells. |
| 4 | What topic did I say I'm studying today? | Conversation memory. | Remembered that I was studying the Transformer architecture. |

### Observations from Testing

All four test conversations worked as expected.

- **Test 1:** StudyBuddy understood my learning topic and provided a beginner-friendly explanation.
- **Test 2:** It used Wikipedia to retrieve information about the Transformer research paper.
- **Test 3:** It used the Calculator tool to perform the mathematical calculation.
- **Test 4:** It retrieved my previously shared study topic from conversation memory without calling an external tool.

One interesting observation came from the execution logs for Test 4. The agent used Simple Memory and the Groq Chat Model without accessing Wikipedia or Calculator.

This showed that the agent could use previous conversation context when no external tool was required.

I also checked that every response ended with a short question to test my understanding, as instructed in the System Message.

## Fixed Workflow vs. AI Agent

One of the most important lessons from today was understanding when to use a traditional workflow and when to use an AI Agent.

| Fixed Workflow | AI Agent |
|---|---|
| Follows predefined steps. | Decides which steps are needed. |
| Executes tasks in a fixed sequence. | Selects tools based on the user's question. |
| Best for predictable processes. | Best for tasks requiring flexible decisions. |
| The developer defines the execution path. | The agent determines the next action within its instructions and available tools. |

**My takeaway:**

If I already know the steps required to complete a task, I prefer a fixed workflow.

If the required steps depend on the user's question, an AI Agent is a better approach.

## Technical Notes

A few additional things I learned while building and testing the agent:

1. **Separate Workflow:** I created a new workflow for Day 13 instead of modifying the Day 12 workflow. Both workflows are available separately in the n8n Overview section.

2. **Local n8n Setup:** I continued using my local n8n installation through PowerShell:

   ```bash
   npx.cmd n8n
   ```

   I accessed the n8n editor at:

   `http://localhost:5678`

3. **Stopping n8n:** Since n8n was running locally through PowerShell, closing the terminal stopped the running instance.

4. **API Credentials:** My Groq API key remains stored in n8n's Credentials Manager. The exported workflow contains the credential reference rather than the actual API key.

5. **Execution Monitoring:** I used the Executions tab to inspect how the agent handled different questions and which tools it selected.

## Project File

The exported n8n workflow is available at:

`n8n/day13-studybuddy-agent.json`

## Key Takeaways

Today, I moved beyond basic AI workflows and built my first AI Agent using n8n.

My main learnings were:

- Understanding the difference between an LLM Chain and an AI Agent.
- Connecting a language model with external tools.
- Using memory to maintain conversation context.
- Writing system instructions to control agent behavior.
- Observing how an agent selects tools based on user questions.
- Using execution logs to understand the agent's decision-making process.

**Final Thought:** A traditional workflow follows instructions, while an AI Agent can decide how to approach a task using its available tools and instructions. This makes AI Agents useful for building more flexible and interactive applications.

---

**Day 13 Completed! One more step forward in my AI learning journey.** 🚀
