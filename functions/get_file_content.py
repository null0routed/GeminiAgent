import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the contents of a file to a maximum of 10000 characters, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to retrieve the file contents from, relative to the working directory. If no file is provided it raises an error.",
            )
        }
    )
)

def get_file_content(working_directory, file_path):
    wd_path = os.path.abspath(working_directory)
    path = os.path.abspath(os.path.join(wd_path, file_path))
    if os.path.commonpath([wd_path, path]) != wd_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(path, 'r') as file:
            file_content = file.read(MAX_CHARS + 1)
            if len(file_content) > MAX_CHARS:
                return file_content[:MAX_CHARS] + f'[...File "{file_path}" truncated at 10000 characters]'
            return file_content
    except Exception as e: 
        return f'Error: {e}'