# Lesson 3: User input

**Goal:** I can ask the user for a value and use it.

```python
name = input("What is your name? ")
print("Hello", name)
```

`input()` always gives you **text**. To do maths, change it to a number first:

```python
age = int(input("How old are you? "))
print("Next year you will be", age + 1)
```

Use `int()` for whole numbers and `float()` for decimals.

## Think

1. What goes wrong if you remove `int()` from the age program?
2. Which one would you use for a height in metres: `int()` or `float()`?
3. What happens if the user types `ten`?

**Stay safe:** never write a program that asks for real passwords or private details.

**Now try exercises 5 and 6.**
