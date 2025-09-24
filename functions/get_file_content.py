import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    joined_path = os.path.join(working_directory, file_path)
    full_file_path = os.path.abspath(joined_path)
    if os.path.abspath(working_directory) not in full_file_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(full_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if os.path.getsize(full_file_path) > MAX_CHARS:
                file_conetent_string += (f'[...File "{file_path}" truncated at {MAX_CHARS} characters]')
            return file_content_string
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
