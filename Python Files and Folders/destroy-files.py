from pathlib import Path

# delete the content from files
root_dir = Path('files04')

for path in root_dir.glob("*.txt"):
    with open(path, 'wb') as file:
        file.write(b'')
    path.unlink() # delete the files after erasing content