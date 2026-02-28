## Even or Odd Solution
def even_or_odd(number):
    if number % 2 == 0 :
        return ("Even")
    else: 
        return ("Odd")

## Convert a Number to a String Solution
def number_to_string(num):
    return str(num)

##Remove String Spaces Solution
def no_space(x):
    return x.replace (" ", "")

## Vowel Count Solution
def get_count(sentence):
    vowels = "aeiou"
    count = 0
    for letter in sentence:
        if letter in vowels:
            count += 1
    return count