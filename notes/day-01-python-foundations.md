# Day 01 --- Python Foundations

> **Purpose:** Build enough Python fluency to write small, testable
> utilities for Applied AI Engineering.\
> **Status:** Completed\
> **Repository area:** `python-foundations/`

## 1. What we covered

-   Python variables, basic data types and dynamic typing.
-   Inspecting values with `type()`, `dir()`, `help()`, `id()` and
    `isinstance()`.
-   Lists: adding/removing items, length, indexing and slicing.
-   Dictionaries: key/value access, safe lookup, iteration and
    membership.
-   Functions, parameters, return values and basic error handling.
-   Modules, imports and the `if __name__ == "__main__":` guard.
-   Text processing with regular expressions and `collections.Counter`.
-   Basic automated tests using `unittest`.

## 2. Python mental models

### Variables and dynamic typing

A variable name refers to an object. Python is dynamically typed: the
type belongs to the object, and a name can later refer to an object of
another type.

``` python
name = "Zaid"
age = 30
is_active = True

print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(isinstance(age, int))  # True
```

Useful inspection tools:

  Tool                     What it tells you
  ------------------------ -------------------------------------
  `type(value)`            The object's type
  `isinstance(value, T)`   Whether value is an instance of T
  `dir(value)`             Available attributes/methods
  `help(value)`            Documentation/help
  `id(value)`              Object identity during this process

**Interview point:** Python is dynamically typed, but it is not
"typeless." Objects have types; type annotations can add static-analysis
support but are not generally enforced by the runtime.

### Lists

A list is an ordered, mutable collection. It can contain repeated values
and mixed types.

``` python
marks = [80, 90, 85]

marks.append(95)
marks.remove(90)

print(len(marks))
print(marks[0])     # First item
print(marks[-1])    # Last item
print(marks[0:2])   # Index 0 inclusive, index 2 exclusive
print(marks[::-1])  # Reversed copy
```

**Indexing vs slicing**

-   Indexing selects one item: `items[0]`.
-   Slicing selects a range: `items[start:stop:step]`.
-   The `stop` index is excluded.
-   Negative indexes count from the end (`-1` is the last item).

### Dictionaries

A dictionary stores key/value mappings. Keys are unique.

``` python
student = {
    "name": "Rahul",
    "marks": 90
}

print(student["name"])          # Direct access; raises KeyError if missing
print(student.get("age"))      # Safe lookup; returns None if missing
print(student.get("age", 0))   # Safe lookup with a default

print("name" in student)       # Checks keys
print(student.keys())
print(student.values())
print(student.items())

for key, value in student.items():
    print(key, value)
```

**Important:** `in` checks dictionary keys, not values. Use `.get()`
when a key may be absent and you want to avoid `KeyError`.

## 3. Functions, modules and the entry-point guard

A function packages reusable behavior. `return` sends a result back to
the caller; `print()` only displays something.

``` python
def add_bonus(marks, bonus):
    return marks + bonus

updated = add_bonus(80, 5)
print(updated)  # 85
```

A module is a Python file that can be imported. Use the main guard to
keep demo/CLI code from running when the file is imported by tests or
another module.

``` python
def analyze_text(text):
    ...

if __name__ == "__main__":
    result = analyze_text("Python is useful")
    print(result)
```

## 4. Text analyzer --- practical exercise

The exercise counted words and returned the five most frequent words.

``` python
import re
from collections import Counter

def analyze_text(text):
    words = re.findall(r"\b[\w']+\b", text.lower())
    word_counts = Counter(words)

    return {
        "word_count": len(words),
        "most_frequent_words": word_counts.most_common(5)
    }

if __name__ == "__main__":
    result = analyze_text("Python is great. Python is powerful!")
    print(result)
```

### How it works

1.  `text.lower()` normalizes casing so `Python` and `python` are
    counted together.
2.  `re.findall(...)` extracts word-like tokens.
3.  `Counter(words)` counts occurrences.
4.  `len(words)` returns the total number of extracted words.
5.  `.most_common(5)` returns up to five `(word, count)` pairs.

**Note:** This is a small learning tokenizer, not a production-grade NLP
tokenizer. Its tokenization behavior depends on the regular expression.

## 5. Error handling

Use `try/except` when an operation can fail for an expected reason and
you can handle that failure meaningfully.

``` python
try:
    value = int("123")
except ValueError:
    print("Input must be a valid integer")
```

Avoid catching every exception without a reason. Broad exception
handling can hide programming bugs.

## 6. Unit testing with `unittest`

Tests verify behavior automatically and make regressions easier to
catch.

``` python
import unittest
from text_analyzer import analyze_text

class TestAnalyzeText(unittest.TestCase):
    def test_empty_input(self):
        result = analyze_text("")
        self.assertEqual(result["word_count"], 0)
        self.assertEqual(result["most_frequent_words"], [])

    def test_repeated_words(self):
        result = analyze_text("Python python Java")
        self.assertEqual(result["word_count"], 3)
        self.assertEqual(result["most_frequent_words"][0], ("python", 2))

if __name__ == "__main__":
    unittest.main()
```

The actual exercise covered empty input, punctuation and repeated words.
The user's reported test run passed all three tests.

Run the test suite from the repository root:

``` bash
python -m unittest discover -s python-foundations -p "test_*.py" -v
```

Reported result:

``` text
Ran 3 tests
OK
```

## 7. Environment and project commands

The virtual environment is inside `python-foundations/.venv`.

From the repository root:

``` bash
source python-foundations/.venv/bin/activate
python --version
python -m unittest discover -s python-foundations -p "test_*.py" -v
```

Deactivate it with:

``` bash
deactivate
```

## 8. Common mistakes and interview reminders

  -----------------------------------------------------------------------
  Mistake / question                  Correct understanding
  ----------------------------------- -----------------------------------
  `list[0:2]` includes index 2        No. Stop is exclusive; it returns
                                      indexes 0 and 1.

  `dict.get("x")` raises if key is    No. It returns `None` unless a
  absent                              default is supplied.

  `"x" in my_dict` checks values      It checks keys.

  `print()` and `return` are the same No. `print` displays; `return`
                                      gives a value to the caller.

  Why use the main guard?             So script-only code does not run on
                                      import.

  Why write unit tests?               To verify behavior and catch
                                      regressions automatically.

  What does `Counter` do?             Counts hashable items and provides
                                      helpers such as `.most_common()`.

  What does `re.findall()` do?        Returns all non-overlapping matches
                                      of a regex pattern.
  -----------------------------------------------------------------------

## 9. Quick interview Q&A

**Q: Is Python dynamically typed?**\
A: Yes. Names are bound to objects at runtime, and a name can later
refer to an object of a different type.

**Q: List vs dictionary?**\
A: A list is an ordered sequence accessed by position; a dictionary maps
unique keys to values.

**Q: What is the difference between `[]` and `.get()` for dictionary
access?**\
A: `[]` raises `KeyError` for a missing key. `.get()` returns `None` or
a provided default.

**Q: What is a Python module?**\
A: A Python file that can be imported, allowing code to be organized and
reused.

**Q: Why use `if __name__ == "__main__":`?**\
A: It runs the enclosed code only when the file is executed as the main
program, not when imported.

**Q: What is a unit test?**\
A: A small automated test that checks a specific unit of behavior
against expected results.

## 10. Day 01 exit checklist

-   [x] Create and activate a virtual environment.
-   [x] Work with variables and basic types.
-   [x] Use lists and dictionaries.
-   [x] Write functions and import modules.
-   [x] Process text using `re` and `Counter`.
-   [x] Add a main guard.
-   [x] Write and run unit tests.
-   [x] Confirm the three reported tests pass.

## 11. One-minute revision

-   **List:** ordered, mutable sequence; `append`, `remove`, indexing,
    slicing.
-   **Dictionary:** key/value mapping; `[]`, `.get()`, `.keys()`,
    `.values()`, `.items()`.
-   **Function:** reusable behavior; parameters go in, `return` sends a
    result out.
-   **Module:** reusable Python file.
-   **Main guard:** protects script entry-point code from running on
    import.
-   **Regex:** pattern-based text matching.
-   **Counter:** frequency counting.
-   **unittest:** built-in Python testing framework.

**Next checkpoint:** Continue the roadmap from the last completed task.
Do not restart Python fundamentals.
