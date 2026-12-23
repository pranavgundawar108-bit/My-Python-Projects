#Program to merge two dictionaries:

dict1 = {"a":1,"b":2,"c":3}
dict2 = {"d":5,"e":6,"f":7}

dict1.update(dict2)
print(dict1)

new_dict = {**dict1,**dict2}
print(new_dict)

