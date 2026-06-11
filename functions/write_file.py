import os
from google.genai import types

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abspath, file_path))
        valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
        if valid_target_dir is False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) is True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            try:
                os.makedirs(os.path.dirname(target_dir), exist_ok=True)
                with open(target_dir, "w") as file:
                    file.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            except Exception as msgError:
                return f'Error: "{msgError}"'
    except Exception as msgError:
        return f'Error: "{msgError}"'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writes or overwrites the contents of a specific file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="a path to the file we wana write or overwrite"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="a string containing the contents we wana write or overwrite with"
            ),
        },
        required=["file_path", "content"]
    )
)