import os

from openai import AsyncOpenAI


class AIService:
    def __init__(self):
        self.client = AsyncOpenAI(
            base_url="http://localhost:11434/v1",
            api_key="ollama"
        )

        self.model = os.environ["OLLAMA_MODEL"]

    async def ask(self, question: str) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "Отвечай кратко, без рассуждений. Максимум 50 слов."
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.7,
            max_tokens=150,
            extra_body={
                "think": False
            }
        )

        return response.choices[0].message.content or ""