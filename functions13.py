#Create a constant, use it in the function, general practice is it's defined in CAPS
FILEPATH = "todos.txt"

# Custom functions start at the top of your code, call them from within your code
# Purpose is to not have repetitive code, the with open... was repetitive.
# Since todos.txt is always used, we can make it a default argument for the function by assigning it to filepath
# Docstring is text description describing a function, we can make our own docstrings for our functions using
# triple opening dbl quotes and triple closing dbl quotes """ """
# IT MUST BE THE FIRST LINE AFTER THE DECLARATION.
# NOW YOU CAN USE THE help(get_todos) to get the help description of this function
# Can help when someone else uses your function
def get_todos(filepath=FILEPATH):
    """ Read a text file and return the list of
        to-do items.
    """
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local


# Function has no return as it writes to a file, and we have no return, None is returned if you assign it to a variable.
# Since todos.txt is always used, we can make it a default argument for the function by assigning it to filepath
# HOWEVER, DEFAULT VALUES MUST COME AFTER NON DEFAULT VALUES
def write_todos(todos_arg,filepath=FILEPATH ):
    """ Write the to-do items list in a the text file."""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)

# Added this line to show when cli.py imports functions13
# This line is printed, showing functions13 is executed
# when import functions13 is executed in cli.py

#print("Hello from functions13.py")

print(__name__)  # This is a hidden python variable
# It's value = __main__ when this Section14_Modules.py is executed.
# When cli.py is executed, the value of __name__ is functions13

if __name__ == "__main__":
    print("Hello")
    #print(get_todos())