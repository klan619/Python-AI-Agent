import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_directory_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_path, directory))
        valid_target_dir = os.path.commonpath([working_directory_path, target_dir]) == working_directory_path

        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        elif not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        directory_content = []
        for name in os.listdir(path=target_dir):
            full_path = os.path.join(target_dir, name)
            size = os.path.getsize(full_path)
            directory_content.append(f"     - {name}: file_size={size}, is_dir={os.path.isdir(full_path)}")
        return "\n".join(directory_content)
        
    except Exception as e:
        return f"Error: {e}"
