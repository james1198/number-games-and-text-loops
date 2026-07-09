#this program will let the user enter a string, 
# it will count all of the vowels in the string and return the total number of vowels in the string.

def count_vowels(text):
    vowels: str = "aeiouAEIOU"
    count: int = 0

    for char in text:
        if char in vowels:
            count += 1

    return count


input_string: str = input("Enter a string: ").strip()
print(f"The number of vowels in the string is: {count_vowels(input_string)}")