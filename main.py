import os
from dotenv import load_dotenv
from openai import OpenAI



def main():
    #Reading from file the OpenRouter API Key
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("The provided env variable was not found")

    # Client Connection
    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

    # Making a request towards any free model
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
            }
        ],
    )

    # Utilizing the response data
    if response.usage is None:
        raise RuntimeError("The Client request has returned no response data, possible API failure")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
