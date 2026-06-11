import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
        try:
            abspath = os.path.abspath(working_directory)
            target_dir = os.path.normpath(os.path.join(abspath, file_path))
            valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
            if valid_target_dir is False:
                    return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            if os.path.isfile(target_dir) is False:
                    return f'Error: File not found or is not a regular file: "{file_path}"'
            else:
                    try:
                        with open(target_dir, mode='r') as file:
                                file_string = file.read(MAX_CHARS)
                                if file.read(1):
                                        file_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                                        return file_string
                                return file_string
                    except Exception as msgError:
                           return f'Error: "{msgError}"'
        except Exception as msgError:
                return f'Error: "{msgError}"'


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="gets the contents of a file and returns them as a string, if something goes wrong in the proces resturns an error string instead",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="a path to the file for the function to fetch its contents",
            ),
        },
        required=["file_path"]
    ),
)