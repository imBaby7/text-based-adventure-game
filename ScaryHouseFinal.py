import os
os.system('Clear')
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def pause(seconds):
        time.sleep(seconds)


def intro():
    clear_screen()
    print("""
    *********************************************
            🏡 ESCAPE THE HAUNTED HOUSE 🏡
    *********************************************
          """)
    
    
    
    print("""
    You find yourself in front of an old creepy house, looking for something you left.
    You haven't been to the house in years, and seeing it now gives you chills.
    Still, you decide to go inside.
    Once you enter, you see a skeleton in the left corner beside the entry door.
    You must find what you're looking for.
    \nYou walk further and see two doors:
    A red door with creepy sounds coming from inside.
    A black door that is completely dark inside.
    """)
    choice = input("Do you go into the 'red' or 'black' door? ").lower()
    
    if choice == 'red':
        creepy_room()
    elif choice == 'black':
        dark_room()
    else:
        print("Invalid choice. Try again.\n")
        intro()


def creepy_room():
    clear_screen()
    print("""
    *********************************************
        😈 YOU HAVE ENTERED THE CREEPY ROOM 😈
    *********************************************
          """)
    
    
    
    print("""
    You enter the room with the creepy sounds coming from it...
    but it turns out the sounds were just an old record player stuck on a loop,
    whispering a broken melody through cracked speakers.
    Dust floats in your flashlight beam as the tune stutters, then stops.

    After you enter, you see a staircase leading down,
    and a small wooden door right beside it.
    """)
    choice2 = input("Do you go down the 'staircase' or through the 'door'? ").lower()
    
    if choice2 == 'staircase':
        basement()
    elif choice2 == 'door':
        game_over("You open the door... and something pulls you in! The last thing you hear is your own scream.")
    else:
        print("Invalid choice. Try again.\n")
        creepy_room()


def dark_room():
    clear_screen()
    print("""
    *********************************************
        ⬛️ YOU HAVE ENTERED THE DARK ROOM ⬛️
    *********************************************
          """)
    
    
    print("""
    You step into the black room and everything goes pitch dark.
    You can't see a thing, but you hear faint whispering behind you...
    You keep walking forward for what feels like forever,
    until you finally see a dim light under a door and a rusty lever on the wall.
    """)
    choice3 = input("Do you pull the 'lever' or go to the 'light'? ").lower()
    
    if choice3 == 'lever':
        basement()
    elif choice3 == 'light':
        game_over("💀You walk toward the dim light... but it flickers out, and hands grab you from the dark.")
    else:
        print("Invalid choice. Try again.\n")
        dark_room()


def basement():
    clear_screen()
    print("""
    *********************************************
        🏴‍☠️ YOU HAVE ENTERED THE BASEMENT 🏴‍☠️
    *********************************************
          """)
    
    
    print("""
    You walk down the staircase into the basement.
    The air is cold and damp, and you feel like you're being watched.
    There's a cracked mirror on one side and an old closet door on the other.
    """)
    choice4 = input("Do you look into the 'mirror' or open the 'closet' door? ").lower()
    
    if choice4 == 'mirror':
        game_over("You stare into the mirror... and your reflection smiles back before dragging you inside.👺")
    elif choice4 == 'closet':
        win()
    else:
        print("Invalid choice. Try again.\n")
        basement()


def game_over(reason):
    print ("\nGAME OVER: " + reason)
    play_again()

def win():
    print("""
    You open the closet door and inside, you find what you were looking for:
    an old box with your name carved into it.
    As you pick it up, the house begins to fade away, and you step into the light.

    🎉🎉🎉Congratulations🎉🎉🎉 — you made it out alive!
    """)
    play_again()


def play_again():
    choice = input("Would you like to play again? (yes/no) ").lower()
    if choice == 'yes':
        intro()
    elif choice == 'no':
        print("Thanks for playing! Goodbye.")
    else:
        print("Invalid choice. Try again.\n")
        play_again()


# Start the game
intro()

