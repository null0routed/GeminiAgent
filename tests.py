from calculator.functions.run_python_file import run_python_file 

print(run_python_file("calculator", "main.py"))
print('#'*20)
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print('#'*20)
print(run_python_file("calculator", "tests.py"))
print('#'*20)
print(run_python_file("calculator", "../main.py"))
print('#'*20)
print(run_python_file("calculator", "nonexistent.py"))
print('#'*20)