import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Takes a file path to read from and returns back the content of it up to 10000 characters as long as the file path provided is a file and not a directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read from, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> tuple[str,bool]:
    
    try:
        full_working_dir_path: str = os.path.abspath(working_directory)
        target_path: str = os.path.normpath(os.path.join(full_working_dir_path, file_path))
        valid_target_dir = os.path.commonpath([full_working_dir_path, target_path]) == full_working_dir_path

        if not valid_target_dir:
            return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory',True)
        if not os.path.exists(target_path):
            return (f'Error: "{target_path}" does not exist',True)
        if not os.path.isfile(target_path):
            return (f'Error: File not found or is not a regular file: "{file_path}"',True)
        
        return (file_content(target_path, file_path),False)

    except Exception as e:
        return (f"Error: {e}", True)

def file_content(full_dir: str, file_path: str) -> str:
    file = open(full_dir)
    contents = file.read(MAX_CHARS)
    if file.read(1) == "":
        contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    
    return contents
