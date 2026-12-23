#Program to check if two sets have any element in common:

set1 = {1,2,3,4,5,6}
set2 = {5,6,7,8,9,10}

has_common = not set1.isdisjoint(set2)

if(has_common):
    print("The sets have elements in common.")

else:
    print("The sets have no elements in common.")