def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

for i in range(1, 5):
    print(i, "is", check_even_odd(i))