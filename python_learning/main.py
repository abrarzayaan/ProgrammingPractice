"""
def greet_function(name: str) -> str:
    name: str = name 
    return f"Good Morning, {name} sir, hope ur day going great...!!!"

def main():
    print(greet_function("abrar"))

if __name__ == '__main__':
    main()
"""

"""
__code__(02): Global Variables in Python
num_variable = 10

def display():
    global num_variable
    num_variable = 20
    print(f"inside display functon the result of num_variable is : {num_variable}")


display()
print(f"in global scope the result of num_variable is : {num_variable}")
"""

"""
__code__(03): nested fuction in Python
def outer_function():
    outer_value = 10
    print(f"this is an outer function with value is {outer_value}")

    def inner_function():
        inner_value = 20
        print(f"this is an inner function with value is {inner_value}")
    inner_function()

outer_function()
"""

"""
__code__(04): UnboundLocalError
num_variable: int = 10

def display():
    global num_variable # solution 
    num_variable = num_variable + 5
    print(f"inside display function the result of num_variable: {num_variable}")

display()
"""

def display(name, city="Dhaka"):
    print(f"hello my name is {name} and im from {city}")

display(name="abrar")
display("moordriyed", "USA")
