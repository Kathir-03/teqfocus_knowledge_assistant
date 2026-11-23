
from pathlib import Path
from services.parsers.txt_parser import parse_txt

# Test 1: Valid TXT file
file_path = Path("storage/uploads/csa.txt")

try:
    content = parse_txt(file_path)

    print("TEST 1: PASSED")
    print("Extracted Content:")
    print(content)

except Exception as error:
    print("TEST 1: FAILED")
    print(error)


# Test 2: Missing file
missing_path = Path("storage/uploads/missing.txt")

try:
    parse_txt(missing_path)
    print("TEST 2: FAILED - Expected an error")

except FileNotFoundError:
    print("TEST 2: PASSED - Missing file handled")


# Test 3: Empty file
empty_path = Path("storage/uploads/empty.txt")
empty_path.write_text("", encoding="utf-8")

try:
    content = parse_txt(empty_path)

    if content == "":
        print("TEST 3: PASSED - Empty file handled")
    else:
        print("TEST 3: FAILED")

except Exception as error:
    print("TEST 3: FAILED")
    print(error)
