from openai import OpenAI
import json

client = OpenAI()


def extract_intent(text):

    system_prompt = """
You are a smart assistant that converts user speech into structured JSON.

Return ONLY valid JSON.

Schema:
{
  "intent": "create_reminder | create_todo | create_meeting",
  "task": "short task description",
  "time": "time mentioned or null"
}

Rules:
- If user mentions time, extract it
- If no time, set null
- Keep task short
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ]
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        return {
            "intent": "create_todo",
            "task": text,
            "time": None
        }