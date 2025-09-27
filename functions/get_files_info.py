import os
import google.genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            )
        }
    )
)

def get_files_info(working_directory, directory="."):
    wd_path = os.path.abspath(working_directory)
    path = os.path.abspath(os.path.join(wd_path, directory))
    if os.path.commonpath([wd_path, path]) != wd_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.exists(path):
        return f'Error: {directory} does not exist' 
    #if not (working_directory in os.path.abspath(path)) or not (path.startswith(working_directory)):
    if not os.path.isdir(path):
        return f'Error: "{directory}" is not a directory'
    try:    
        dir_string = ""
        for item in os.listdir(path):
            item_path = os.path.join(path, item)
            is_dir = True if os.path.isdir(item_path) else False
            item_size = os.path.getsize(item_path)
            dir_string += f'- {item}: file_size={item_size} bytes, is_dir={is_dir}\n'

        return dir_string
    except Exception as e:
        return f'Error: {e}'