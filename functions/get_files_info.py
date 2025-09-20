import os

def get_files_info(working_directory, directory="."):
    abs_working_directory = os.path.abspath(working_directory)
    target_directory = os.path.abspath(os.path.join(working_directory, directory))
    if not target_directory.startswith(abs_working_directory):
        return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    if not os.path.isdir(target_directory):
        return(f'Error: "{directory} is not a directory')
    try:
        files_info=[]
        directory_contents = os.listdir(target_directory)
        for file in directory_contents:
            file_name = file
            filepath = os.path.join(target_directory, file)
            file_size = 0
            file_size = os.path.getsize(filepath)
            file_directory = os.path.isdir(filepath)
            files_info.append(f"- {file_name}: file_size={file_size} bytes, is_dir={file_directory}")
            #print(f'- {file_name}: file_size={file_size} bytes, is_dir={file_directory}')
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"
