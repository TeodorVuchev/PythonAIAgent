import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Takes a file path and optional arguments and attempts to to call a Python Script, if it exists at the given file path, with the given arguments and then returns back the scripts stdout and stderr if any",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Python file path to execute from, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "the command line arguments to be provided for the python executable in a list of strings format.",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        full_working_dir_path: str = os.path.abspath(working_directory)
        target_path: str = os.path.normpath(os.path.join(full_working_dir_path, file_path))
        valid_target_dir = os.path.commonpath([full_working_dir_path, target_path]) == full_working_dir_path
        
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith("py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", file_path]
        if args:
            command.extend(args)
        completed_process: subprocess.CompletedProcess[str] = subprocess.run(
            command,capture_output=True, text=True, timeout=30, cwd=full_working_dir_path)
        
        output: str = ""
        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}\n"
        if not completed_process.stderr and not completed_process.stdout:
            output += f"No output produced"
        if completed_process.stdout:
            output += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr:
            output += f"STDERR: {completed_process.stderr}\n"

        return output

    except Exception as e:    
        return f"Error: executing Python file: {e}"

    