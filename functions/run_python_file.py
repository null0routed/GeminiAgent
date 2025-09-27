import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the Python file to run.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Optional arguments to pass to the Python script.",
            )
        }
    )
)

def run_python_file(working_directory, file_path, args=[]):
    wd_path = os.path.abspath(working_directory)
    path = os.path.abspath(os.path.join(wd_path, file_path))
    if os.path.commonpath([wd_path, path]) != wd_path:
        return f'Error: Cannot run "{file_path}" as it is outside the permitted working directory'
    if not (os.path.exists(path)):
        return f'Error: File "{file_path}" not found.'
    if path[-3:] != '.py':
        return f'Error: "{file_path}" is not a Python file.'
    try:
        result = subprocess.run(["python3", file_path, *args], cwd=working_directory, capture_output=True, timeout=30) 

        ret = ""
        ret += f"STDOUT: {result.stdout.decode('utf-8')}\n"
        ret += f"STDERR: {result.stderr.decode('utf-8')}\n"

        if result.returncode != 0:
            ret += f"Error: Process exited with code {result.returncode}"
        
        if ret == "":
            return "No output produced"
        return ret
    except Exception as e:
        return f"Error: executing Python file: {e}"