from functions.get_file_content import get_file_content

result1 = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result1)}")
print(f"lorem.txt truncated: {'truncated' in result1}")


print(get_file_content("calculator", "main.py"))

print(get_file_content("calculator", "pkg/calculator.py"))

print(get_file_content("calculator", "/bin/cat"))

print(get_file_content("calculator", "pkg/does_not_exist.py"))