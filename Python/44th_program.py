#Program to sort ascending and descending order a dictionary by value:
marks = {"Pranav":27,"Ram":25,"Jay":30}

asc = dict(sorted(marks.items(),key = lambda x:x[1]))
desc = dict(sorted(marks.items(),key = lambda x:x[1],reverse=True))
print("Assending Order:",asc)
print("Descending Order:",desc)