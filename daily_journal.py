from datetime import date
import os

path = "daily_journal.txt"
todays_date = date.today().strftime("%d/%m/%Y")


def initialize():
    # Check if file exists, if not create with header
    # Fixes unwanted new lines, now they make sense.
    file_status = os.path.exists(path)
    if not file_status:
        with open(path, "w") as journal:
            journal.write("~~~ Daily Journal Text File ~~~")


def read_mode():
    # Opening file in read mode
    print("Here is your file Content:\n")
    try:
        with open(path) as journal:
            content = journal.read()
            print(content)
    except FileNotFoundError:
        print("No journal file found yet. Write something first!")


def write_mode():
    # Taking Inputs
    print("Please enter following details: ")
    achievements = input("Achievements: ")
    mindset = input("Mindset: ")
    learning = input("Key Learnings: ")
    # Appending data to file
    with open(path, 'a') as journal:
        journal.write(f"\n\n----#---- {todays_date} ----#----")
        journal.write(
            f"\nAchievements: {achievements}\nMindset: {mindset}\nKey Learnings: {learning}")
        journal.write("\n-- ---- ---- ---- ---- ---- --")
    print("Data added Successfully")


def mode_input():
    try:
        return int(input("\nEnter: '1'-Write Mode | '2' -Read Mode | '3' -Close\n-> "))
    except ValueError:
        print("\nYou are supposed to enter one of the number mentioned above!")
        return None


def mode_selection():
    while True:
        mode_inp = mode_input()
        if mode_inp == 1:
            print("You are in Write Mode")
            write_mode()
        elif mode_inp == 2:
            print("You are in Read Mode")
            read_mode()
        elif mode_inp == 3:
            print("Closed..")
            break
        else:
            print("Invalid input, try again..")


def footer():
    print("\n\t\tStay consistent!")
    print("\t\t      -ART\n")


def main():
    print("\n\t~~~ Welcome to Daily Journal ~~~")
    initialize()
    mode_selection()
    footer()


if __name__ == "__main__":
    main()
