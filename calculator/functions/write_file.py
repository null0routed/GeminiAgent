import os

def write_file(working_directory, file_path, content):
    try:
        path = os.path.join(working_directory, file_path)
        if not (working_directory in os.path.abspath(path)) or not (path.startswith(working_directory)):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        with open(path, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e: 
        return f'Error: {e}'