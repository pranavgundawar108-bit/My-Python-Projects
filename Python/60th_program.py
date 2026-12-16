#Create a function named count vowels that accepts a string and returns the number of vowels in the string:

def count_vowel(word):
    vowel = {"a","e","i","o","u","A","E","I","O","U"}
    return sum(char in vowel for char in word)
print(count_vowel("hello"))