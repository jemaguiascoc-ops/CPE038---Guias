
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


print("Factorial of 4:", factorial(4))


def count_items(menu):
    count = 0

    for item in menu:
        if isinstance(item, list):
            count += count_items(item)
        else:
            count += 1

    return count


menu = ['Home', ['Products', ['Laptops', 'Phones'], 'Services'], 'About', ['Help', ['FAQ']]]

print("Total menu items:", count_items(menu))
