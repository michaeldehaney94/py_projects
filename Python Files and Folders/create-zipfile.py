from pathlib import Path
import zipfile


# create a zip file
root_dir = Path('files')
archive_path = root_dir / Path('archive.zip') # create the filepath for storing zipfile

with zipfile.ZipFile(archive_path, 'w') as zf:
    for path in root_dir.rglob("*.txt"):
        zf.write(path)
        # path.unlink() # deletes the files after they are archived