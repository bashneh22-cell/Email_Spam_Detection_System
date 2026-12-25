from pathlib import Path
from email import policy
from email.parser import BytesParser

dataset_folder = Path("dataset")

checked = 0
limit = 10

print("INVESTIGATING EMAILS WITH EMPTY BODIES")
print("======================================")

for folder in dataset_folder.iterdir():
    if not folder.is_dir():
        continue

    for file_path in folder.rglob("*"):
        if not file_path.is_file() or file_path.name == "cmds":
            continue

        try:
            with open(file_path, "rb") as file:
                message = BytesParser(
                    policy=policy.default
                ).parse(file)

            if message.is_multipart():
                parts = list(message.walk())
                body_parts = [
                    part for part in parts
                    if part.get_content_type() == "text/plain"
                    and part.get_content_disposition() != "attachment"
                ]

                body = ""
                for part in body_parts:
                    try:
                        body += str(part.get_content() or "")
                    except Exception:
                        pass
            else:
                if message.get_content_maintype() == "text":
                    body = str(message.get_content() or "")
                else:
                    body = ""

            if not body.strip():
                print(f"\nFile: {file_path.name}")
                print(f"Folder: {folder.name}")
                print(f"Content type: {message.get_content_type()}")
                print(f"Multipart: {message.is_multipart()}")
                print(f"Subject: {message.get('Subject', 'No subject')}")

                checked += 1

                if checked >= limit:
                    break

        except Exception as error:
            print(f"Could not inspect {file_path.name}: {error}")

    if checked >= limit:
        break

print(f"\nTotal empty-body examples examined: {checked}")