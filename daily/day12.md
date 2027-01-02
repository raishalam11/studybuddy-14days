
# Day 12: Building StudyBuddy with n8n (No-Code Workflow)

## Overview

For the first 11 days, I developed StudyBuddy using Python. Today, I explored a different approach by building a similar AI workflow using **n8n**, a visual workflow automation platform.

Instead of writing code for every task, n8n allows me to connect different nodes and automate the entire process visually.

The goal was to understand how AI workflows work in a no-code environment and compare this approach with my previous Python implementation.

([[../Studybuddy_n8n_canvas.png]]([https://github.com/raishalam11/studybuddy-14days/blob/main/n8n/Day12_Studybuddy_n8n_canva.png](https://github.com/raishalam11/studybuddy-14days/blob/main/n8n/Day12%20n8n_canva.png))


## Key Concepts Learned

- **Triggers:** Start a workflow. I used a Manual Trigger to execute the workflow whenever I click the Execute button. Other triggers include schedules, webhooks, and chat messages.

- **Nodes:** Individual building blocks that perform specific tasks, such as retrieving information, processing data, and interacting with AI models.

- **JSON Items:** Data moves between nodes in the form of JSON items. Each item contains fields and values that the next node can use.

- **Expressions:** Allow nodes to access information from previous nodes. For example, `{{ $json.title }}` retrieves the title field from the incoming data.

- **Credentials:** API keys are stored securely in n8n's Credentials Manager instead of being directly written into the workflow. My exported JSON file only contains the credential reference, not the actual Groq API key.

- **Root Nodes and Sub-nodes:** The Basic LLM Chain is the main node, while the Groq Chat Model works as a connected sub-node. This structure helps organize AI components within n8n.

## Building the StudyBuddy Workflow

I created a workflow that retrieves a Generative AI summary from Wikipedia and converts it into three simple bullet points using an AI model.

### Workflow Steps

| Step | Node | Function |
|:---:|---|---|
| 1 | Manual Trigger | Starts the workflow manually. |
| 2 | HTTP Request | Fetches the Generative AI summary from Wikipedia. |
| 3 | Edit Fields | Extracts the title and first 800 characters of the summary. |
| 4 | Basic LLM Chain | Generates exactly three simple bullet points. |
| 5 | Groq Chat Model | Provides the AI model for generating the response. |

**Model Used:** `openai/gpt-oss-120b`

I used the same model in my earlier Python-based StudyBuddy implementation.

### Workflow Execution

All nodes executed successfully on the first run. Each connection passed one JSON item to the next node, and I could inspect the input and output of individual nodes.

### Sample AI Output

The workflow generated these three points about Generative AI:

1. Generative AI creates new content such as text, images, videos, audio, and code.
2. It learns patterns from existing data using machine learning techniques.
3. Users provide prompts, and the model generates new content based on those learned patterns.

## Python vs. n8n

Building the same type of workflow in Python required writing imports, defining prompts, connecting the language model, and handling the final output.

In n8n, I achieved a similar result by connecting nodes through a visual interface.

One major advantage I noticed was the ability to inspect data at every stage. Instead of waiting for the final output, I could open individual nodes and understand exactly what data entered and left each step.

Both approaches are useful, but n8n makes workflow visualization and monitoring much easier.

## Setup and Technical Notes

During the installation and execution process, I learned a few additional things:

1. **Local Installation:** My n8n Cloud trial had expired, so I decided to run n8n locally using Node.js.

2. **Starting n8n:** I used the following command in PowerShell:

   ```bash
   npx.cmd n8n
   ```

   After starting the service, I accessed the editor at:

   `http://localhost:5678`

3. **PowerShell Issue:** I used `npx.cmd` because plain `npx` was blocked in my environment, similar to the virtual environment activation issue I faced earlier.

4. **Deprecation Warnings:** n8n displayed some yellow deprecation warnings during startup. They did not affect the workflow execution.

5. **Workflow Export:** I exported the workflow using the **Export JSON** option from the three-dot menu beside the workflow name.

6. **Installation Recommendation:** n8n displayed a notice recommending Docker for long-term use. However, using npx was sufficient for this learning exercise.

7. **Wikipedia Request:** I added a `User-Agent` header to the HTTP Request node to identify my application when requesting Wikipedia data.

## Project File

The exported n8n workflow is available at:

`n8n/day12-intro-workflow.json`

## Key Takeaways

Today's experiment helped me understand how AI workflows can be created without writing traditional application code.

My main learnings were:

- How to connect multiple nodes to automate a process.
- How JSON data flows between different nodes.
- How expressions access information from previous steps.
- How to integrate an AI model into a visual workflow.
- How n8n compares with a Python-based AI implementation.

**Final Thought:** Python gives me control through code, while n8n makes automation easier to visualize and manage. Learning both approaches will help me build more flexible AI-powered applications.

---

**Day 12 Completed! Moving on to Day 13.** 🚀
