import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided data to a file constrained to the working directory, trucating all current content. Creates the file if it does not exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to open and write the specified contents to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The file contents to write to the specified file."
            )
        },
        required=["file_path", "content"],
    ),
)

def write_file(working_directory, file_path, content):
    wd_path = os.path.abspath(working_directory)
    path = os.path.abspath(os.path.join(wd_path, file_path))
    if os.path.commonpath([wd_path, path]) != wd_path:
        return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
    try:
        with open(path, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e: 
        return f'Error: {e}'