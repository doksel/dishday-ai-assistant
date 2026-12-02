
import asyncio
import os
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

# client = AsyncOpenAI()
client = AsyncOpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

async def main():

    # response = await client.responses.create(
    #     model="gpt-4.1-mini",
    #     input="Предложи простой рецепт с курицей и брокколи."
    # )
    response = await client.responses.create(
        model=os.environ["OLLAMA_MODEL"],
        instructions="Ты AI-ассистент приложения Dishday. Отвечай на русском языке.",
        input="Предложи простой рецепт с курицей и брокколи."
    )

    print(response.output_text)


asyncio.run(main())
