# Lab 4: Recursion

## Part A. Recursion

### 1. Factorial Trace Table

| Call | Waits for | Returns |
|---|---|---:|
| factorial(4) | factorial(3) | 24 |
| factorial(3) | factorial(2) | 6 |
| factorial(2) | factorial(1) | 2 |
| factorial(1) | Base case | 1 |

### 2. Binary Search Trace Table

| Search for | Calls (low, high, mid) | Result |
|---|---|---:|
| 34 | (0, 7, 3) → (4, 7, 5) → (4, 4, 4) | 4 |
| 40 | (0, 7, 3) → (4, 7, 5) → (4, 4, 4) → (5, 4, N/A) | -1 |

### 3. Base Cases and Recursive Cases

**Factorial(n)**
- Base case: If n is 0 or 1, return 1.
- Recursive case: Multiply n by factorial(n - 1).

**count_items(menu)**
- Base case: When the menu is empty, the function returns 0.
- Recursive case: If an item is a list, call count_items() again to count its items.

**depth(menu)**
- Base case: If there are no nested lists, return 1.
- Recursive case: Call depth() on each nested list and add 1 to its depth.

**binary_search(data, target, low, high)**
- Base case: If low is greater than high, return -1.
- Recursive case: Compare the middle element with the target, then recursively search the left or right half.

## Part B. Analysis Questions

**1. What happens if a recursive function has no base case (Downey, 2024)?**

A recursive function without a base case will continue calling itself indefinitely because there is no condition to stop the recursion. Eventually, the program may encounter a RecursionError when it exceeds Python's recursion limit.

**2. How many calls did binary search make for 34? For 40? Why is this faster than checking every item on large sorted data?**

Binary search made 3 calls when searching for 34 and 4 calls when searching for 40, including the final call where the search range becomes invalid. It is faster because binary search eliminates half of the remaining data in each step instead of checking every item one by one.

**3. Give one example of recursive data in a web system other than a menu.**

A comment section with replies is an example of recursive data in a web system. A comment can have replies, and each reply can also have its own replies, creating nested levels of comments.

**4. Which part of your beneficiary profile is still unclear, and how will you find out?**

The specific features and functions that the office staff and Operations Manager need in the proposed system are still unclear. I will find out by conducting an interview with them and asking about their current processes, difficulties, and expectations for the system.

## Part C. Reflection

**1. Which function was hardest to get right, and what was the bug?**

The binary search function was the hardest to understand because it required tracking the low, high, and mid values in every recursive call. It was confusing to understand how the search range changes depending on the middle value. The important part was updating the low or high value correctly to avoid searching the wrong portion of the list. I learned that even a small mistake in the conditions can cause the function to return an incorrect result.

**2. What do you expect to learn from your beneficiary next week?**

I expect to learn more about how VIVA ENTERPRISES currently handles its trip records, billing information, and transmittal documents. I also want to understand the difficulties experienced by the Operations Manager, Coordinator, and office staff in their daily tasks. Through the interview, I hope to identify the specific features they need in the proposed system. This will help me make sure that the system addresses their actual problems.
