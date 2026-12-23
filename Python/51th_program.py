#Program to return a set of elements present in setA or B,but not both: 

def symmetric_diff(a:set,b:set) -> set:
    return a ^ b
a = {1,2,3,4,5}
b = {4,5,6,7,8}
print(symmetric_diff(a,b))