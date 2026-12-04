from src.storage import load_data, save_data


def create_student(student_id, name, age, course):
    """Notun student add kore. ID already thakle error dey."""
    data = load_data()
    if student_id in data:
        raise ValueError(f"Student ID {student_id} already exists")
    data[student_id] = {
        "name": name,
        "age": age,
        "course": course
    }
    save_data(data)
    return data[student_id]


def read_student(student_id):
    """Ekjon student er info dey. Na thakle None."""
    data = load_data()
    return data.get(student_id)


def read_all_students():
    """Sob student er list dey."""
    data = load_data()
    return data


def update_student(student_id, **updates):
    """Student er field update kore. Na thakle error."""
    data = load_data()
    if student_id not in data:
        raise KeyError(f"Student ID {student_id} not found")
    data[student_id].update(updates)
    save_data(data)
    return data[student_id]


def delete_student(student_id):
    """Student delete kore. Na thakle error."""
    data = load_data()
    if student_id not in data:
        raise KeyError(f"Student ID {student_id} not found")
    deleted = data.pop(student_id)
    save_data(data)
    return deleted