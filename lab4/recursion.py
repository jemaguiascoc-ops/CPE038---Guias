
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


def depth(menu):
    max_depth = 1

    for item in menu:
        if isinstance(item, list):
            max_depth = max(max_depth, 1 + depth(item))

    return max_depth


print("Menu depth:", depth(menu))


def binary_search(data, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    print(f"low={low}, high={high}, mid={mid}")

    if data[mid] == target:
        return mid
    elif data[mid] < target:
        return binary_search(data, target, mid + 1, high)
    else:
        return binary_search(data, target, low, mid - 1)


data = [3, 8, 15, 21, 34, 42, 57, 63]

print("\nSearching for 34:")
print("Result:", binary_search(data, 34, 0, len(data) - 1))

print("\nSearching for 40:")
print("Result:", binary_search(data, 40, 0, len(data) - 1))
