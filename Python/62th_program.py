# Given a sequence of integers that end with a 00.Print the sequence in reverse order.Don't use lists or other data structures.Use the force
# of recursion instead:


def reverse_sequence():
    num = int(input("Enter 00:"))

    if(num != 0):
        reverse_sequence()

    print(num)
reverse_sequence()