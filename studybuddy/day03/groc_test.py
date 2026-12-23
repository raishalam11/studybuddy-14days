import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

models = {
    "Groq Large": "openai/gpt-oss-120b",
    "Groq Small": "openai/gpt-oss-20b"
}

prompts = {
    "Patient Teacher": "You are a patient teacher. Explain concepts in very simple words.",
    "Strict Examiner": "You are a strict examiner. Give a short, precise, exam-oriented answer.",
    "Cricket Friend": "You are a cricket lover. Explain every concept using cricket examples."
}

question = "Explain Artificial Intelligence with an example."

for model_name, model_id in models.items():
    print(f"\n{'='*50}")
    print(f"MODEL: {model_name} ({model_id})")
    print('='*50)

    for prompt_name, system_prompt in prompts.items():
        print(f"\n--- {prompt_name} ---")

        start = time.time()

        try:
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": question}
                ],
                temperature=0.7,
                max_completion_tokens=1000
            )

            elapsed = time.time() - start

            answer = response.choices[0].message.content

            print(answer)
            print(f"\nResponse time: {elapsed:.2f} seconds")

        except Exception as e:
            print(f"Error: {e}")