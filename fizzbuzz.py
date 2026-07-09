#I need to make a loop that allows for a range of numbers. 
#  the file should check if the number is divisable by 3 and 5,
#  if the number is divisable by both it should print fizzbuzz,
#  if the number is divisable by 3 it should print fizz,
#  if the number is divisable by 5 it should print buzz, 
#  if the number is not divisable by either it should print the number. 

def fizzbuzz(number):
    result: list[str] = []

    for index in range(1, number + 1):
        if index % 3 == 0 and index % 5 == 0:
            result.append("fizzbuzz")
        elif index % 3 == 0:
            result.append("fizz")
        elif index % 5 == 0:
            result.append("buzz")
        else:
            result.append(str(index))

    return result


n = 15
print(fizzbuzz(n))