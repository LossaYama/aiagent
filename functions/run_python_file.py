import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(abs_file_path) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if abs_file_path.endswith('.py') is False:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_file_path]
        if args != None:
            command.extend(args)
        CompletedProcess = subprocess.run(command, capture_output=True, cwd=abs_working_dir, timeout=30, text=True)
        
        output_string = ""
        if CompletedProcess.returncode != 0:
            output_string += f"Process exited with code {CompletedProcess.returncode}\n"
        if CompletedProcess.stderr == None and CompletedProcess.stdout == None:
            output_string += "No output produced\n"
        else:
            output_string += f"STDOUT: {CompletedProcess.stdout}STDERR: {CompletedProcess.stderr}\n"
        return output_string

    except Exception as e:
        return f'Error executing Python file: {e}'
    


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the code in a specified python (.py) file relative to the working directory",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to execute python file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional additional arguments to give to the python file to be executed, defaults to None",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)