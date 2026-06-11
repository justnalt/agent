import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abspath, directory))
        valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
        if valid_target_dir  is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) is False:
            return f'Error: "{directory}" is not a directory'
        if valid_target_dir is True:
            try:
                dir_cont = os.listdir(target_dir)
                results = []
                for item in dir_cont:
                    item_path = os.path.join(target_dir, item)
                    name = item
                    size = os.path.getsize(item_path)
                    isdir = os.path.isdir(item_path)
                    dir_data = f'- {name}: file_size={size} bytes, is_dir={isdir}'
                    results.append(dir_data)
                return '\n'.join(results)
            except Exception as msgError:
                return f'Error: "{msgError}"'
    except Exception as msgError:
        return f'Error: "{msgError}"'


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)