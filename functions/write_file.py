import os

def write_file(working_directory, file_path, content):
    joined_path = os.path.join(working_directory, file_path)
    full_file_path = os.path.abspath(joined_path)
    if os.path.abspath(working_directory) not in full_file_path:
        return f'Error: Cannot write to "{full_file_path}" as it is outside the permitted working directory'
    if not os.path.exists(full_file_path):
        try:
            os.makedirs(os.path.dirname(full_file_path), exists_ok=True)
        except Exception as e:
            return f"Error: creating directory: {e}"
    if os.path.exists(full_file_path) and os.path.isdir(full_file_path):
        return f'Error: "{File_path}" is a directory, not a file'
    try:
        with open(full_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error writting to file "{file_path}": {e}'
