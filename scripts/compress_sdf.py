import gzip
import shutil

with open('coconut_library/coconut_filtered.sdf', 'rb') as f_in:
    with gzip.open('coconut_library/coconut_filtered.sdf.gz', 'wb') as f_out:
        shutil.copyfileobj(f_in, f_out)

print("Compression complete")