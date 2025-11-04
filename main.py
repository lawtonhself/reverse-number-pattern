# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 20: Print Reverse Number Pattern
"""
Expected Output:
1 1 1 1 1
2 2 2 2
3 3 3
4 4
5
"""

# takes in user input for the number of rows for the pyramid
n = input("Choose a number:")
# creates new variable n2 which is n casted as an int
n2 = int(n)


def pyramid(num):
    """
    takes in user input and creates an upside down pyramid
    """
    for x in range(num):
        for y in range(num-x, 0, -1):
            print(x+1, end=" ")
        print("")


pyramid(n2)
