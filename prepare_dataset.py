import csv
import re
from pathlib import Path
from html import unescape
from email import policy
from email.parser import BytesParser

DATASET_FOLDER = Path("dataset")
OUTPUT_FILE = DATASET_FOLDER / "processed_emails.csv"

def clean_html(html):
    html = re.sub(r"<(script|style).*?>.*?</\1>", " ", html,
                  flags=re.IGNORECASE | re.DOTALL)
    html = re.sub(r"<[^>]+>", " ", html)
    html = unescape(html)
    return re.sub(r"\s+", " ", html).strip()

def extract_email_content(file_path):
    try:
        with open(file_path, "rb") as file:
            message = BytesParser(
                policy=policy.default
            ).parse(file)

        subject = str(message.get("Subject", "") or "").strip()
        plain_parts = []
        html_parts = []

        for part in message.walk():
            if part.is_multipart():
                continue

            if part.get_content_disposition() == "attachment":
                continue

            content_type = part.get_content_type()

            if content_type not in ("text/plain", "text/html"):
                continue

            try:
                content = part.get_content()
                if not isinstance(content, str):
                    continue

                if content_type == "text/plain":
                    plain_parts.append(content)
                else:
                    html_parts.append(clean_html(content))

            except Exception:
                continue

        # Prefer plain text. Use HTML only if plain text is unavailable.
        if plain_parts:
            body = "\n".join(plain_parts).strip()
        else:
            body = "\n".join(html_parts).strip()

        return subject, body

    except Exception:
        return None, None


def main():
    records = []
    skipped = 0

    for folder in DATASET_FOLDER.iterdir():
        if not folder.is_dir():
            continue

        name = folder.name.lower()

        if "ham" in name:
            label = "ham"
        elif "spam" in name:
            label = "spam"
        else:
            continue

        for file_path in folder.rglob("*"):
            if not file_path.is_file() or file_path.name == "cmds":
                continue

            subject, body = extract_email_content(file_path)

            if subject is None or body is None:
                skipped += 1
                continue

            text = f"{subject} {body}".strip()

            if not text:
                skipped += 1
                continue

            records.append({
                "subject": subject,
                "body": body,
                "text": text,
                "label": label
            })

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["subject", "body", "text", "label"]
        )
        writer.writeheader()
        writer.writerows(records)

    print("\nUPDATED DATASET PREPARATION")
    print("---------------------------")
    print(f"Processed emails: {len(records)}")
    print(f"Ham emails: {sum(r['label'] == 'ham' for r in records)}")
    print(f"Spam emails: {sum(r['label'] == 'spam' for r in records)}")
    print(f"Skipped files: {skipped}")
    print(f"Saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()