# Archer Niemi 12-8-2026
# Final Exam Review!

import math

def is_lucas_sequence(my_list):
    for i in range(2,len(my_list)):
        if my_list[i-2] + my_list[i-1] != my_list[i]:
            return False
    return True

def is_purple_number(n):
    if n == 0:
        return False
    return math.factorial(n) % (n ** 2) == 0

def find_purple_numbers(max):
    purple_numbers = []
    for i in range(max):
        if is_purple_number(i):
            purple_numbers.append(i)
    return purple_numbers

def mystery(x,y):
    return x > y and y != 0 or x == 0

def main():
    print(is_lucas_sequence([-7,5,2,7,9,16,25]))
    print(find_purple_numbers(100))
    print(mystery(4,3))

if __name__ == "__main__":
    main()