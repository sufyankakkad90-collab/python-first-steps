# Lesson 4: if, elif and else

**Goal:** I can make a program choose what to do.

```python
temperature = 41
if temperature > 40:
    print("Very hot")
elif temperature > 25:
    print("Warm")
else:
    print("Cool")
```

This prints `Very hot`. Python checks from top to bottom and stops at the first true condition.

## Comparing values

| Sign | Meaning |
|---|---|
| `==` | equal to |
| `!=` | not equal to |
| `>` `<` | greater than, less than |
| `>=` `<=` | greater or equal, less or equal |

One `=` stores a value. Two `==` compare values.

Remember the colon `:` at the end of the line, and the 4 spaces before the code inside.

## Think

1. What does the example print if the temperature is 40?
2. What would go wrong if `temperature > 25` was checked first?
3. When do you need `elif` instead of a second `if`?

**Now try exercises 7 and 8.**
