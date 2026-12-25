from database import get_connection

connection = get_connection()

records = connection.execute(
    "SELECT * FROM detection_history ORDER BY id DESC"
).fetchall()

print("\n===== EMAIL DETECTION HISTORY =====\n")

for record in records:
    print("ID:", record["id"])
    print("Email:", record["email_text"][:100])
    print("Result:", record["prediction"])
    print("Date:", record["created_at"])
    print("-" * 40)

print("Total records:", len(records))

connection.close()