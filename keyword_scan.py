def scan_file_for_keywords(filename, keywords):
    try:
        with open(filename, "r") as f:
            for line_number, line in enumerate(f, start=1):
                for keyword in keywords:
                    if keyword in line:
                        print(f"Found '{keyword}' on line {line_number}")

    except FileNotFoundError:
        print("File not found")


keywords = ["penetration", "reconnaissance", "vulnerability", "authentication"]

scan_file_for_keywords("test.txt", keywords)