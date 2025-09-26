import os

def get_file_content(working_directory, file_path):
    try:
        path = os.path.join(working_directory, file_path)
        if not (working_directory in os.path.abspath(path)) or not (path.startswith(working_directory)):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(path) or not os.path.isfile(path): 
            return f'Error: File not found or is not a regular file: "{file_path}'

        file_max_len = os.environ.get("AIAGENT_MAX_CHARS", 10000) 
        with open(path, 'r') as file:
            file_content = file.read(file_max_len + 1)
            if len(file_content) > file_max_len:
                return file_content[:file_max_len] + f'[...File "{path}" truncated at 10000 characters]'
            return file_content
    except Exception as e: 
        return f'Error: {e}'