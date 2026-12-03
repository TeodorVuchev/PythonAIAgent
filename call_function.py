from functions.get_files_info import schema_get_files_info, get_files_info
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_files import schema_write_file, write_file
import json
from openai.types.chat import ChatCompletionMessageToolCallUnion
from collections.abc import Callable

# Creating the list of available functions
available_functions = [
    schema_get_files_info,
    schema_run_python_file,
    schema_write_file,
    schema_get_file_content,
]

def call_function(tool_call: ChatCompletionMessageToolCallUnion, verbose: bool = False) -> dict:
    function_name: str = tool_call.function.name
    function_args = json.load(tool_call.function.arguments or "{}")
    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")
    function_map: dict[str, Callable[..., str]] ={
        "get_file_content": get_file_content,
        
    }
