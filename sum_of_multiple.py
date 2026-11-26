#!/usr/bin/env python3
# Created By: Fred
# Date: Feb 18 2008
# Displays sum of multiples of 3.


def main():

    # Greetings to the user and tell him what the code does.
    print("Hi Mr User.")
    print("This code displays factor of the number you will enter.")
    number_str = input("Enter a number: ")

    # Check if the number is an integer.
    try:
        number_int = int(number_str)
        print("The factors of {} are ".format(number_int), end="")

        # Counts every number from 1 to the number the user entered.
        for counter in range(1, number_int + 1):
            if number_int % counter == 0:

                # Displays every multiple.
                print("{}".format(counter), end=" ")

    # happens when the variable entered is not a number
    except ValueError:
        print("{} is not a valid number. Please, enter a new one.".format(number_str))
    print("Thanks for using the code")


if __name__ == "__main__":

    main()
