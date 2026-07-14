# Name : Abhinav Mehrotra
# Project : Personal Information Manager
# Description : Stores, processes, and displays personal and user-inputted details.
#----------------------------------------------------------------------------------------------
#   Welcome Message
#----------------------------------------------------------------------------------------------
print("="*50)
print("Welcome to the Personal Information Manager !")
print("="*50)
print()
name="Abhinav Mehrotra"                                         #String        
age = 22                                                        #Integer
city = "Kanpur"                                                 #String
hobby = "Fitness"                                               #String
food = input("Enter your favorite food : ").strip()             #User input favorite food
if food == "":
    food = "Food Not Provided "
colour = input("Enter your favorite colour : ").strip()         #User input favorite colour
if colour == "":
    colour = "Colour Not Provided "

months_age = age*12                                             #Converting age in  months

print("\n" + "-"*40)
print("\t My Personal Profile ")
print("-"*40)

print(f"Name               :{name.upper()}")
print(f"Age                :{age} years")
print(f"Age in Months      :{months_age} ")
print(f"City               :{city.capitalize()}")
print(f"Hobby              :{hobby.capitalize()}")
print(f"Favorite Food      :{food.title()}")
print(f"Favorite Colour    :{colour.title()}")


#-----------------------------------------------------------------------------------------------
#       Goodbye Message
#-----------------------------------------------------------------------------------------------
print("\n Thank you for using Personal Information Manager. \n Goodbye!!!!  Have a nice day !")
