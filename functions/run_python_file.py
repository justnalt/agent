import os
import subprocess
from google.genai import types

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abspath, file_path))
        valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
        if valid_target_dir is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_dir) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_dir.endswith(".py") is False:
            return f'Error: "{file_path}" is not a Python file'
        else:
            try:
                command = ["python", target_dir]
                if args is not None:
                    command.extend(args)
                process_run = subprocess.run(command, capture_output=True, text=True, timeout=30)
                result_string = ''
                if process_run.returncode != 0:
                    result_string += '"Process exited with code X" \n'
                if len(process_run.stdout) is None and len(process_run.stderr) is None:
                    result_string += '"No output produced" \n'
                else:
                    result_string += f'STDOUT:{process_run.stdout}\n'
                    result_string += f'STDERR:{process_run.stderr}'
                return result_string
            except Exception as msgError:
                print("reaches error")
                return f'Error: executing Python file: {msgError}'
    except Exception as msgError:
        return f'Error: {msgError}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="executes a specified python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="a path to the file the function has to execute"
            ), 
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="a list of strings containing diferent specific arguments used by the function in the file to run with" 
            ), 
        },
        required=["file_path"]
    )
)
