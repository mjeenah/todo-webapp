#To deploy a web app, it needs to be in it's own project.
# Copied Section_19_WebApp.py code, function13.py and todos.txt to this project.
# Terminal:  pip freeze > requirements.txt create a requirements.txt
# requirements.txt is a file used by the host server to let it know what 3rd party packages your app
# needs to run
#VCS menu, enable version control -> git

#Note that each user that runs the webapp, a new session is created by the server
#as your application grows in popularity, you will have to address cpu and ram.

import streamlit as st #import this library to create web apps
import functions13 #our backend function to read and write to the todos.txt file.

#get the todos in a list
todos = functions13.get_todos()

#define a function
def add_todo():
    todo = st.session_state["new_todo"] + "\n" #get the value of the todo entered in the input box add a new line
    # print(todo)
    todos.append(todo) #add the item to our todos list
    functions13.write_todos(todos) #write the todos list to the todos.txt file




#Note the order of title, subheader, write and checkbox etc matters, if you change the order, it'll change on the webpage
st.title("My Todo App")

#The above two lines creates a web app
# You cannot run it in pycharm main window, you can run it from the terminal
# streamlit run web.py, you'll see your local host and network listed and the app will open in a browser.
# Stop the app by pressing Ctrl + c in the terminal

st.subheader("This is my todo app") #adds a sub heading, no need to rerun, just refresh the browser page.
st.write("This app is to increase your productivity") # write is used for simple text
# st.checkbox("Complete Strut and Swaybar install") #add a checkbox
# st.checkbox("Trace oil leak")
# st.checkbox("Spray Calipers")

for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo) #loop thru each todo and assign it a key to reference it
    if checkbox: #check if the checkbox is selected True
        todos.pop(index) #Remove the todo for which the index was checked
        functions13.write_todos(todos) #write the deleted list back to the todos.txt
        del st.session_state[todo] #remove the todo from session state
        st.rerun()

#label above the inputbox, placholder is like a tooltip
st.text_input(label = "Enter a todo", placeholder="Add a new todo", on_change=add_todo, key="new_todo")
# on_change is a call back function, key is the name to identify this box

#st.session_state #uncomment this line to see it in action on the webpage

#st.session_state --> will show you the value associated with key new_todo on the webpage itself, like below
#{
# "new_todo" : "Buy Groceries"
#}