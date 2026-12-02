# file path: C:/Project/programming_language/python_learning/Phase__two/day__10 — File Handling/Source Code/file database/

path = "C:/Project/programming_language/python_learning/Phase__two/day__10 — File Handling/Source Code/file database/data.txt"
    

def student_info(data_file):
    with open(path, mode="r", encoding="utf-8") as f:
        content = f.read()
        print(content)

student_info(data_file=path)