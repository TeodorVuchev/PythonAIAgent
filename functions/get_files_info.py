import os
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    
    try:
        full_working_dir_path: str = os.path.abspath(working_directory)
        target_path: str = os.path.normpath(os.path.join(full_working_dir_path, directory))
        valid_target_dir = os.path.commonpath([full_working_dir_path, target_path]) == full_working_dir_path
    except Exception as e:
        return f"Error: {e}"
    
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.exists(target_path):
        return f'Error: "{directory}" does not exist'
    if os.path.isfile(target_path):
        return f'Error: "{directory}" is not a directory'
    return files_in_directory_info(target_path, directory)

def files_in_directory_info(full_dir: str, relative_dir: str) -> str:
    files_with_info: str = ""

    if relative_dir == ".":
        files_with_info += "Result For current directory:\n"
    else:
        files_with_info += f"Result For {relative_dir} directory:\n"
    
    files_in_dir: list[str] = os.listdir(full_dir)
    for file in files_in_dir:
        full_path: str = os.path.join(full_dir, file)
        file_info: str = f"  - {file}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}\n"
        files_with_info += file_info
    return files_with_info

