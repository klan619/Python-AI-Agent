import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run python files from, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments to pass to the Python file.",
            )
        },
    ),
)

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_directory_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_path, file_path))
        valid_target_dir = os.path.commonpath([working_directory_path, target_dir]) == working_directory_path

        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
        elif not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        elif not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]
        if args != None:
            command.extend(args)

        completed_process = subprocess.run(
            command,
            cwd=working_directory_path,
            capture_output=True,
            text=True,
            timeout=30
        )

        output = ""
        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}\n"
        if not completed_process.stderr and not completed_process.stdout:
            output += "No output produced"
        else:
            output += f"STDOUT: {completed_process.stdout}\n"
            output += f"STDERR: {completed_process.stderr}\n"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"