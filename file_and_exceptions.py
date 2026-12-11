"""Basic Python practice: file handling and exception handling."""

# Writing and reading a file
with open("notes.txt", "w") as f:
    f.write("Maintenance window checks\n")
    f.write("hostname, date, uptime, df -h, free -m\n")

with open("notes.txt") as f:
    print(f.read())

# Exception handling: safe division
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"

print(safe_divide(10, 2))
print(safe_divide(10, 0))

# Handling a missing file gracefully
try:
    with open("does_not_exist.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found, nothing to read")
