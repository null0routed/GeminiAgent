import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.get_file_content import schema_get_file_content
from functions.call_function import call_function, available_functions

system_prompt = """
You are a helpful AI coding agent. The user will ask you questions that are most likely related to files you have access to using function calls below. Before asking the user to explain further, try 
using tools you can access to better inform you decision making. For example, if the user asks about 'the calculator', try to list the files in the directory and associate 'the calculator' to a file. Then list 
the contents of the file.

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


    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    i = 0
    while True:
        i += 1
        if i > 20:
            print(f"Maximum iterations (20) reached.")
            sys.exit(1)
        
        try:
            final_resp = generate_content(client, messages, verbose)
            if final_resp:
                print("Final response:")
                print(final_resp)
                break;
        except Exception as e:
            print(f"Error in generate_content: {e}")

def generate_content(client, messages, verbose):
    resp = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, tools=[available_functions]
        )
    )

    if (verbose):
        print("="*20)
        #print(f"User prompt: {user_prompt}")
        prompt_tokens = resp.usage_metadata.prompt_token_count
        response_tokens = resp.usage_metadata.candidates_token_count
        print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}")
        print("="*20)
    
    if resp.candidates:
        for candidate in resp.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)
    
    if not resp.function_calls:
        return resp.text
    
    function_responses = []
    for function_call_part in resp.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("empty function call result")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")

    messages.append(types.Content(role="user", parts=function_responses))

if __name__ == "__main__":
    main()
