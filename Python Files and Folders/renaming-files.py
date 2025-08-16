# renaming files based on folder name
from pathlib import Path

root_dir = Path('files02')
file_paths = root_dir.glob("**/*") # cd into directory folder to reduce iteration

for path in file_paths:
    if path.is_file():
        parent_folder = path.parts[-2] # split the filepath into parts like a tuple
        new_filename = parent_folder + '-' + path.name
        print(new_filename)
        new_filepath = path.with_name(new_filename)
        path.rename(new_filepath)