from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from llm import llm


class StudyBuddyChat:

    def __init__(self, max_history=4):

        self.max_history = max_history

        self.history = [
            SystemMessage(
                content=(
                    "You are StudyBuddy, a friendly AI learning assistant. "
                    "Explain concepts simply and help students learn."
                )
            )
        ]

    def chat(self, user_input):

        self.history.append(
            HumanMessage(content=user_input)
        )

        response = llm.invoke(self.history)

        # Extract response text
        if isinstance(response.content, list):
            ai_response = "".join(
                block.get("text", "")
                for block in response.content
                if isinstance(block, dict)
            )
        else:
            ai_response = response.content

        self.history.append(
            AIMessage(content=ai_response)
        )

        # Preserve system message and last messages
        self.history = (
            [self.history[0]] +
            self.history[1:][-self.max_history:]
        )

        return ai_response

    def clear_history(self):

        self.history = [self.history[0]]

    def get_history(self):

        return self.history
