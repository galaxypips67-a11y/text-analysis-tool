
from random_username.generate import generate_username


# Welcome
def welcomeuser():
    print("\nWelcome to the text analysis tool. I will mine and analyze a body of text from a file you give me.")


# Get a username
def getusername():

    maxattempts = 3
    attempts = 0

    while attempts < maxattempts:

        # Print message prompting user to input their name
        inputprompt = ""

        if attempts == 0:
            inputprompt = "\nTo begin, please enter your username:\n "
        else:
            inputprompt = "\nPlease try again:\n"

        Usernamefrominput = input(inputprompt)

         #Validate Username
         
        if len(Usernamefrominput) < 5 or not Usernamefrominput.isidentifier():

            print("\nYour username must be at least 5 characters long, contain only letters and numbers, and have no spaces.")

            attempts = attempts + 1

        else:
            return Usernamefrominput

    print("\nExhausted all " + str(maxattempts) + " attempts, assigning username instead...")

    return generate_username()[0]


# Greet user
def greetuser(name, instruction):
    print("\nHello, " + name + ", " + instruction)


welcomeuser()
username = getusername()
greetuser(username, "get ready")

