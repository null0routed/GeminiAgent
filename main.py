import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.get_file_content import schema_get_file_content
from functions.call_function import call_function

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read the content of a file
- Write to a file
- Run a Python file

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
If the path is the root of the directory, you can use a single dot (.). If you are asked to perform any action on a file, and it does not have a package or path associate with it, assume the file
is in the current directory.
"""

def main():

    if (len(sys.argv) <= 1):
        print("Error! Please provide an AI prompt!")
        sys.exit(1)

    user_prompt = sys.argv[1]

    verbose = False
    if (len(sys.argv) > 2) and (sys.argv[2] == "--verbose"):
        verbose = True

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_run_python_file,
            schema_write_file,
            schema_get_file_content
        ]
    )

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    resp = client.models.generate_content(model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt,
                tools=[available_functions]))
    
    if resp.text:
        print(resp.text)
    
    function_call_part = resp.function_calls
    if function_call_part is not None:
        for func in function_call_part:
            func_resp = call_function(func, verbose=verbose)
            if not func_resp.parts[0].function_response.response:
                raise Exception(f'Error: function {func.name} returned no result')
            if func_resp.parts[0].function_response.response and verbose:
                print(f'-> {func_resp.parts[0].function_response.response}')

    if (verbose):
        print("="*20)
        print(f"User prompt: {user_prompt}")
        prompt_tokens = resp.usage_metadata.prompt_token_count
        response_tokens = resp.usage_metadata.candidates_token_count
        print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}")
        print("="*20)

if __name__ == "__main__":
    main()
