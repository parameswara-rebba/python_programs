# Lesson: Checking strings
# Run it from the repo root:  python 1_beginner/02_strings/lessons/06_checking_strings.py

"""Methods that answer questions about a string return True or False."""

print("python".startswith("py"))        # True
print("report.pdf".endswith(".pdf"))    # True
print("12345".isdigit())                # True: only digits
print("abc".isalpha())                  # True: only letters
print("abc123".isalnum())               # True: letters or digits
print("   ".isspace())                  # True: only whitespace
print("HELLO".isupper(), "hello".islower())
print("Hello World".istitle())

print("cat" in "concatenate")           # substring test: True
print("apple" < "banana")               # strings compare alphabetically: True
print("Zebra" < "apple")                # but upper case sorts before lower case: True
print("Apple".lower() == "apple")       # compare without caring about case

# Validate input
code = "AB12"
if len(code) == 4 and code[:2].isalpha() and code[2:].isdigit():
    print(code, "looks valid")
