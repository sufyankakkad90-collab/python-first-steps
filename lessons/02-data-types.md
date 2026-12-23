# Lesson 2: Data types

**Goal:** I can choose the right data type for a value.

| Type | Meaning | Example |
|---|---|---|
| `str` | text | `"Sara"` |
| `int` | whole number | `14` |
| `float` | decimal number | `3.5` |
| `bool` | true or false | `True` |

Use `type()` to check:

```python
print(type(14))
print(type("14"))
```

Output:

```
<class 'int'>
<class 'str'>
```

`14` is a number, but `"14"` is text. The `+` sign works differently on them:

```python
print(2 + 3)
print("2" + "3")
```

This prints `5`, then `23`.

## Think

1. Which type suits a phone number? Why might `int` be a bad choice?
2. What type is the result of `10 / 2`? Test it.
3. Why does `"5" + 5` give an error?

**Now try exercises 3 and 4.**
