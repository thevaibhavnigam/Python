import os

# Specify the directory path
directory_path = "/"

# List and print all files and folders
for item in os.listdir(directory_path):
    print(item)