import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from functions.get_files_info import get_files_info


def main():
    # Creates Call Arguments
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Creating List of Request Messages For our ChatBot
    messages: list[dict[str,str]] = [
        {"role":"user", "content": args.user_prompt},
    ]

    #Reading from file the OpenRouter API Key
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("The provided env variable was not found")

    # Establishing Client Connection
    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

    # Asking ChatBot based on Call Argument
    chatbot_request(client, messages, args)




# Logic Around the API call towards our ChatBot
def chatbot_request(client: OpenAI, messages: list[dict[str,str]], args: argparse.Namespace) -> None:
    # Making a request towards any free model
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )

    # Utilizing the response data
    if response.usage is None:
        raise RuntimeError("The Client request has returned no response data, possible API failure")
    if args.verbose:
        print("User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
