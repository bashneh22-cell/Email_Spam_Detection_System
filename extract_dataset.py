import tarfile
from pathlib import Path

# Locate the dataset folder
dataset_folder = Path("dataset")

# Find all downloaded .tar.bz2 archives
archives = list(dataset_folder.glob("*.tar.bz2"))

if not archives:
    print("No dataset archives found!")
else:
    for archive in archives:
        folder_name = archive.name.replace(".tar.bz2", "")
        destination = dataset_folder / folder_name

        destination.mkdir(exist_ok=True)

        print(f"Extracting: {archive.name}")

        with tarfile.open(archive, "r:bz2") as tar:
            tar.extractall(destination, filter="data")

        print(f"Completed: {folder_name}")

    print("\nAll dataset archives have been extracted!")