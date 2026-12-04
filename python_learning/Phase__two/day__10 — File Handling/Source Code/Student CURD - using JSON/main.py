from src.crud import (
    create_student,
    read_student,
    read_all_students,
    update_student,
    delete_student,
)


def main():
    # CREATE
    print("=== CREATE ===")
    create_student("101", "Rahim", 20, "Python")
    create_student("102", "Karim", 22, "Django")
    print("2 students added")

    # READ
    print("\n=== READ ONE ===")
    print(read_student("101"))

    print("\n=== READ ALL ===")
    for sid, info in read_all_students().items():
        print(sid, info)

    # UPDATE
    print("\n=== UPDATE ===")
    print(update_student("101", age=21, course="FastAPI"))

    # DELETE
    print("\n=== DELETE ===")
    print(delete_student("102"))

    # READ ALL (after delete)
    print("\n=== FINAL STATE ===")
    print(read_all_students())


if __name__ == "__main__":
    main()