import os

def get_files_info(working_directory, directory="."):
    try:
        path = os.path.join(working_directory, directory)
        if not os.path.exists(path):
            return f'Error: {directory} does not exist' 
        if not (working_directory in os.path.abspath(path)) or not (path.startswith(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(path):
            return f'Error: "{directory}" is not a directory'
        
        dir_string = ""
        for item in os.listdir(path):
            item_path = os.path.join(path, item)
            is_dir = True if os.path.isdir(item_path) else False
            item_size = os.path.getsize(item_path)
            dir_string += f'- {item}: file_size={item_size} bytes, is_dir={is_dir}\n'

        return dir_string
    except Exception as e:
        return f'Error: {e}'