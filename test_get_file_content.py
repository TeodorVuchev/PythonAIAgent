from functions.get_file_content import get_file_content

def main():
    test_execution(*get_file_content("calculator", "main.py"))
    test_execution(*get_file_content("calculator", "pkg/calculator.py"))
    test_execution(*get_file_content("calculator", "/bin/cat"))
    test_execution(*get_file_content("calculator", "pkg/does_not_exist.py"))

def test_execution(content:str, error: bool):
    if error:
        print(content)
    else:
        print(content)
        print(f"lorem.txt length: {len(content)}")
        print(f"lorem.txt truncated: {'truncated' in content}")

if __name__ == "__main__":
    main()