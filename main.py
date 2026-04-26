#---------------------------------------------------
# -- Databases => SQlite => Create Skills App Part 1
#---------------------------------------------------

# Input Big Message
input_message = """
What Do You Want To Do?
"s" => Show All Skills 
"a" => Add New Skill
"d" => Delete A Skill
"u" => Update Skill Progress
"q" => Quit The App
Choose Option :
"""

# Input Option Choose
user_input = input(input_message).strip().lower()

# Command List
commands_list = ["s", "a", "d", "u", "q"]

# Define The Methods
def show_skills():
    print("show_skills")

def add_skill():
    print("add_skill")

def delete_skill():
    print("delete_skill")

def update_skill():
    print("Update_skill Progress")

# Check If Command Exists
if user_input in commands_list:

  print(f"Command Found {user_input}")

  if user_input == "s":
   
   show_skills()

  elif user_input == "a":
   
   add_skill()

  elif user_input == "d":

    delete_skill()
  
  elif user_input == "u":
   
   update_skill()

  else:
   print("App Is Closed.")

else:
  print(f"Sorry This Command \"{user_input}\" Is Not Found") 