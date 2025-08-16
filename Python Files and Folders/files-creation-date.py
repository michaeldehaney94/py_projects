from pathlib import Path
from datetime import datetime


path = Path('files')
stats = path.stat()
# st_ctime will be used to get the timestamp
second_created = stats.st_ctime
date_created = datetime.fromtimestamp(second_created)
date_created_str = date_created.strftime("%Y-%m-%d_%H:%M:%S")

print(stats)
print(second_created)
print(date_created)
print(date_created_str)

# rename all files with timestamp appended
root_dir = Path('files04')
for path in root_dir.glob("**/*"):
    if path.is_file():
        created_date = datetime.fromtimestamp(path.stat().st_ctime)
        created_date_str = created_date.strftime("%Y-%m-%d_%H:%M:%S")
        new_filename = created_date_str + '_' + path.name
        new_filepath = path.with_name(new_filename)
        path.rename(new_filepath)
