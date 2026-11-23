import os
import re

media_dir = 'assets/media'
files = os.listdir(media_dir)
print(f"Total media files in {media_dir}: {len(files)}")
for f in sorted(files):
    sz = os.path.getsize(os.path.join(media_dir, f))
    print(f"  {f}: {sz} bytes")
