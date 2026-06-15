import re

# Read file
with open("input.txt", "r") as file:
    text = file.read()

# Find emails
emails = re.findall(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    text
)
emails = list(set(emails))
# Display emails
print("Emails Found:")
for email in emails:
    print(email)

# Save emails
with open("output.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("\nEmails saved to output.txt")
