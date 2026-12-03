import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys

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
    api_key = os.environ.get("AISERVICE_API_KEY")
    if api_key is None:
        raise RuntimeError("The provided env variable was not found")

    # Establishing Client Connection
    client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=api_key)

    for i in range(10):
        # Asking ChatBot based on Call Argument
        if chatbot_request(client, messages, args):
            return

    print("The maximum iteration loops for the Agent have been reached without a final solution. Exiting Program.")
    sys.exit(1)



# Logic Around the API call towards our ChatBot
def chatbot_request(client: OpenAI, messages: list[dict[str,str]], args: argparse.Namespace) -> bool:
    # Making a request towards any free model
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=available_functions,
    )

    if response.usage is None:
        raise RuntimeError("The Client request has returned no response data, possible API failure")

    message = response.choices[0].message
    messages.append(message)

    if message.tool_calls:
        for tool_call in message.tool_calls:

            result_message = call_function(tool_call, args.verbose)
            messages.append(result_message)
            if not result_message['content']:
                raise Exception("Agent response was empty, something went wrong!")
            if args.verbose:
                print(f"-> {result_message['content']}")
        return False
    else:
        print(message.content)
        return True
if __name__ == "__main__":
    main()
