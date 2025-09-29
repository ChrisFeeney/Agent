from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def test_cases1():
    result = get_files_info("calculator", ".")
    print(result)
    result = get_files_info("calculator", "pkg")
    print(result)
    result = get_files_info("calculator", "/bin")
    print(result)
    result = get_files_info("calculator", "../")
    print(result)

def test_cases2():
    #result = get_file_content("calculator", "lorem.txt")
    print("main.py")
    result = get_file_content("calculator", "main.py")
    print(len(result))
    print(result)

    print("////calculator.py")
    result = get_file_content("calculator", "pkg/calculator.py")
    print(len(result))
    print(result)
    print('/////bin/cat')
    result = get_file_content("calculator", "/bin/cat")
    print(len(result))
    print(result)
    print("////does_not_exist.py")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(len(result))
    print(result)

def test_cases3():
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(result)

    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(result)

    result = write_file("calculator", "/tmp/tmp.txt", "this should not be allowed")
    print(result)

def test_cases4():
    result = run_python_file("calculator", "main.py")
    print(f'Test 1: \n{result}')
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f'Test 2: \n{result}')
    result = run_python_file("calculator", "tests.py")
    print(f'Test 3: \n{result}')
    result = run_python_file("calculator", "../main.py")
    print(f'Test 4: \n{result}')
    result = run_python_file("calculator", "nonexistent.py")
    print(f'Test 5: \n{result}')




if __name__ == "__main__":
    #test_cases1()
    #test_cases2()
    #test_cases3()
    test_cases4()
