import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json

def main():
    # Creates Call Arguments
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Creating List of Request Messages For our ChatBot
    messages: list[dict[str,str]] = [
        {"role":"system", "content": system_prompt},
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
        tools=available_functions,
    )

    if response.usage is None:
        raise RuntimeError("The Client request has returned no response data, possible API failure")

    message = response.choices[0].message
    if message.tool_calls:
        for tool_call in message.tool_calls:
            call_function(tool_call, args.verbose)
            function_args = json.loads(tool_call.function.arguments or "{}")
            print(f"Calling function: {tool_call.function.name}({function_args})")
    else:
        print(message.content)

if __name__ == "__main__":
    main()
