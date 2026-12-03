import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Takes a file path and a content string, locates the file in question within the working directory and writes the content string to the file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to write to, relative to the working directory (default is the working directory itself)",
                },
                "content":{
                     "type": "string",
                     "description": "The content to be written inside the designated file by file_path"
                }
            },
            "required": ["file_path","content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        full_working_dir_path: str = os.path.abspath(working_directory)
        target_path: str = os.path.normpath(os.path.join(full_working_dir_path, file_path))
        valid_target_dir = os.path.commonpath([full_working_dir_path, target_path]) == full_working_dir_path
    except Exception as e:
            return f"Error: {e}"
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_path):
        return f'Error: Cannot write to "{target_path}" as it is a directory'

    os.makedirs(os.path.dirname(target_path), exist_ok=True)

    with open(target_path, "w") as f:
        f.write(content)
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
