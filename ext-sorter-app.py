#!/usr/bin/env python3
import os
from pathlib import Path

main_path = os.getcwd()

files = [f for f in os.listdir(main_path) if os.path.isfile(os.path.join(main_path, f))] # Creates a list of files
print(f"Here are the files found:\n\n{'\n'.join(f'- {file}' for file in files)}")

def generate_summary(filename, file_path):
    print(f"Moved {filename} to {file_path}")

for file in files:
    file_extention = Path(os.path.join(main_path, file)).suffix.lstrip(".")
    if not file_extention: # So it doesn't panic at an empty file extention and stores it in others folder
        target_path = 'other'
        if not os.path.exists(os.path.join(main_path, target_path)): # Checks if the folder exists
            os.makedirs(os.path.join(main_path, target_path)) # Creates a folder called other  
        os.replace(os.path.join(main_path, file), os.path.join(main_path, target_path, file)) # Moves the file to the other folder
    else:
        target_path = file_extention
        if not os.path.exists(os.path.join(main_path, target_path)): # Checks if the folder exists
            os.makedirs(os.path.join(main_path, target_path)) # Creates a folder called other  
        os.replace(os.path.join(main_path, file), os.path.join(main_path, target_path, file)) # Moves the file to the other folder
    generate_summary(file, os.path.join(target_path, file))


