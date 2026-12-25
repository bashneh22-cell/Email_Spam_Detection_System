from pathlib import Path

dataset_folder = Path("dataset")

for folder in sorted(dataset_folder.iterdir()):
    if folder.is_dir():
        email_files = [
            file for file in folder.rglob("*")
            if file.is_file() and file.name not in {"cmds"}
        ]

        print(f"\nFolder: {folder.name}")
        print(f"Number of files: {len(email_files)}")

        if email_files:
            print(f"Sample file: {email_files[0].name}")

print("\nDataset inspection completed!")