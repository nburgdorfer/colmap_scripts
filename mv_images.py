import os
import shutil

path = "/mnt/Drive2/Trees/Sequoia_5/Images/"
img_files = os.listdir(path)
img_files.sort()

for i, img in enumerate(img_files):
    old_path = os.path.join(path, img)
    new_path = os.path.join(path, f"{i:06d}.png")
    shutil.move(old_path, new_path)