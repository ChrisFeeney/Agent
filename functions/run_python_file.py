import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    joined_path = os.path.join(working_directory, file_path)
    full_file_path = os.path.abspath(joined_path)
    if os.path.abspath(working_directory) not in full_file_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_file_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        run_list = [sys.executable, full_file_path]
        if args:
            run_list.extend(args)
        completed_process = subprocess.run(run_list, capture_output = True, timeout=30, text = True, cwd=os.path.abspath(working_directory,))
        output = []
        if completed_process.stdout:
            output.append(f"STDOUT:\n{completed_process.stdout}")
        if completed_process.stderr:
            output.append(f"STDERR:\n{completed_process.stderr}")
        if completed_process.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        return "\n".join(output) if output else "No output provided."
    except Exception as e:
        return f'Error: executing python file: {e}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the python file.",
                ),
                description="Optional arguments to pass to the python file.",
            ),
        },
        required=["file_path"]
    ),
)
