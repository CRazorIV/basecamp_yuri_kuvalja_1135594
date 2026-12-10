# Python 10: (Plain) Data Files

**Introduction**: This document presents learning steps for Python 10. In Python 10, you will get introduced with plain data files in Python.

**Note**: In this phase, it is expected the learner can divide the program into smaller learning steps. The goal and direction of the topics will be provided. The learning must take smaller steps towards the goals such that can implement solutions to the given problems and product(s).

## Materials:

The activities are designed based on these following references:

- **BRef-01**: Book, Bill Lubanovic; "Introducing Python: Modern Computing in Simple Packages"; [Available here](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/)
- **ORef-01**: Online Tutorial; Charles Severance; "Python for Everybody"; [Available here](https://books.trinket.io/pfe/index.html)


## Path:

### Step: Files and Content.

#### Goals:

```
After taking this step, you will be able to:
	1. interpret and implement Python programs using plain data files: encoding / decoding, ascii and utf-8 encodings, binary vs text files, reading / modifying / wrting binary / text data files, searching content using regular expressions.
```

#### What to Learn?

1. Using **BRef-01: Chapter 12**, **BRef-01: Chapter 14**, **ORef-01: Chapter 7** and **ORef-01: Chapter 11** answer and experiment the following questions:
   1. What is encoding and decoding?
   2. How can we encode a string to bytes in Python? How can we decode some bytes to a string?
   3. What are text data and binary data? Experiment with some examples.
   4. Given an existing text file, how can we open and read the content in Python? What about a binary file?
   5. Given an existing text file, how can we open and add some new content? What about a binary file?
   6. Given an existing text file, how can we open and add search for an exact value? What about a binary file?
   7. Given an existing text file, how can we open and add search for a pattern using regular expression?

**1. Encoding / decoding:** A computer only stores bytes (numbers 0-255). *Encoding* turns text (characters) into bytes using a table such as ASCII or UTF-8; *decoding* turns bytes back into text. ASCII knows only 128 characters (1 byte each, no `é` or `€`). UTF-8 knows every Unicode character and uses 1 to 4 bytes per character; the first 128 are the same as ASCII. You must decode with the same encoding that was used to encode, otherwise you get wrong characters or a `UnicodeDecodeError`.

**2. In Python:** `str.encode()` gives `bytes`, `bytes.decode()` gives a `str`.

```python
text = "Café €"
data = text.encode("utf-8")
print(data)                    # b'Caf\xc3\xa9 \xe2\x82\xac'
print(len(text), len(data))    # 6 9 -> é takes 2 bytes, € takes 3
print(data.decode("utf-8"))    # Café €
print(text.encode("ascii", errors="replace"))  # b'Caf? ?'
```

**3. Text vs binary data:** Text data is bytes that are meant to be read as characters with an encoding (`.txt`, `.py`, `.csv`). Binary data is bytes with any other meaning (images, pdf, zip, executables); decoding it as text makes no sense. In Python text is `str` and binary is `bytes`.

```python
print(type("abc"), type(b"abc"))  # <class 'str'> <class 'bytes'>
print(list(b"AB"))                # [65, 66] -> bytes are just numbers
print(bytes([72, 105]).decode())  # Hi
```

**4. Open and read:** Use `with open(...)` so the file is always closed. Text: mode `"r"` plus an encoding; binary: mode `"rb"`, which gives `bytes`.

```python
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("first line\nsecond line\n")

with open("example.txt", "r", encoding="utf-8") as file:
    print(file.read())              # whole file as one string
with open("example.txt", "r", encoding="utf-8") as file:
    for line in file:               # line by line, memory friendly
        print(line.rstrip("\n"))
with open("example.txt", "rb") as file:
    print(file.read(5))             # b'first'
```

**5. Add new content:** mode `"a"` (append) writes at the end of the file without removing what is there (`"w"` would empty the file first). For binary files use `"ab"`.

```python
with open("example.txt", "a", encoding="utf-8") as file:
    file.write("third line\n")
with open("example.bin", "wb") as file:
    file.write(b"\x01\x02")
with open("example.bin", "ab") as file:
    file.write(b"\x03")
with open("example.bin", "rb") as file:
    print(file.read())   # b'\x01\x02\x03'
```

**6. Search for an exact value:** In a text file use `in` on the content or on each line (then you also know the line number). In a binary file search for a `bytes` value with `bytes.find()` which gives the position (offset) or `-1`.

```python
with open("example.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        if "second" in line:
            print(number, line.strip())   # 2 second line
with open("example.bin", "rb") as file:
    print(file.read().find(b"\x02"))     # 1
```

**7. Search for a pattern:** the `re` module. `re.search` finds the first match, `re.findall` all matches, `re.sub` replaces them.

```python
import re

with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()
print(re.findall(r"\w+ line", content))   # ['first line', 'second line', 'third line']
print(re.search(r"s\w+", content).group()) # st -> from 'first'
```

#### Exercises:

1. Design at least ten different exercises of your own. They should improve understanding topics of this step. Share your exercises with your learning community and practice.

Every exercise creates the file(s) it needs first, so each block can run on its own.

**Exercise 1 (encode / decode):** Write functions that encode a string to UTF-8 bytes, decode it back, and encode it "safely" to ASCII. Compare the length of the string and the bytes.

```python
ENCODING: str = "utf-8"

def encode_text(text: str) -> bytes:
    return text.encode(ENCODING)

def decode_bytes(data: bytes) -> str:
    return data.decode(ENCODING)

# ascii only knows 128 characters, unknown ones become '?'
def encode_ascii_safe(text: str) -> bytes:
    return text.encode("ascii", errors="replace")

data = encode_text("Café")
print(data, len("Café"), len(data))  # b'Caf\xc3\xa9' 4 5
print(decode_bytes(data))            # Café
print(encode_ascii_safe("Café"))     # b'Caf?'
```

**Exercise 2 (write and read):** Write a list of lines to a text file and read it back. What happens if you write again with mode `"w"`?

```python
ENCODING: str = "utf-8"

def write_lines(path: str, lines: list[str]) -> None:
    with open(path, "w", encoding=ENCODING) as file:
        for line in lines:
            file.write(line + "\n")

def read_text(path: str) -> str:
    with open(path, "r", encoding=ENCODING) as file:
        return file.read()

write_lines("notes.txt", ["one", "two"])
print(repr(read_text("notes.txt")))  # 'one\ntwo\n'
write_lines("notes.txt", ["three"])
print(repr(read_text("notes.txt")))  # 'three\n' -> "w" overwrites the file
```

**Exercise 3:** Count the lines, words and characters of a text file (like the `wc` command).

```python
ENCODING: str = "utf-8"

def count_file_stats(path: str) -> tuple[int, int, int]:
    lines, words, characters = 0, 0, 0
    with open(path, "r", encoding=ENCODING) as file:
        for line in file:
            lines += 1
            words += len(line.split())
            characters += len(line)
    return lines, words, characters

with open("stats.txt", "w", encoding=ENCODING) as file:
    file.write("hello world\nbye\n")
print(count_file_stats("stats.txt"))  # (2, 3, 16) -> the two '\n' are characters too
```

**Exercise 4 (append):** Create a `Logger` class that adds every message as a new line to a log file, and can read all messages back.

```python
ENCODING: str = "utf-8"

class Logger:
    def __init__(self, path: str) -> None:
        self.path = path

    def log(self, message: str) -> None:
        with open(self.path, "a", encoding=ENCODING) as file:
            file.write(message + "\n")

    def read_all(self) -> list[str]:
        with open(self.path, "r", encoding=ENCODING) as file:
            return [line.rstrip("\n") for line in file]

open("app.log", "w").close()  # start with an empty file
logger = Logger("app.log")
logger.log("start")
logger.log("stop")
print(Logger("app.log").read_all())  # ['start', 'stop'] -> a new object reads the same file
```

**Exercise 5 (search exact value):** Return the line numbers of the lines that contain a given word (case sensitive).

```python
ENCODING: str = "utf-8"

def find_lines_with_word(path: str, word: str) -> list[int]:
    with open(path, "r", encoding=ENCODING) as file:
        return [number for number, line in enumerate(file, start=1) if word in line.split()]

with open("languages.txt", "w", encoding=ENCODING) as file:
    file.write("Python is fun\nI like java\npython again\n")
print(find_lines_with_word("languages.txt", "Python"))  # [1] -> 'python' on line 3 is not an exact match
```

**Exercise 6 (regular expression):** Find all e-mail addresses in a text file.

```python
import re

EMAIL_PATTERN: str = r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"

with open("contacts.txt", "w", encoding="utf-8") as file:
    file.write("mail jan@hr.nl or yuri.k@student.hr.nl, not @wrong or a@b\n")
with open("contacts.txt", "r", encoding="utf-8") as file:
    print(re.findall(EMAIL_PATTERN, file.read()))  # ['jan@hr.nl', 'yuri.k@student.hr.nl']
```

`[\w.+-]+` is the name part, `@`, then a domain that must contain at least one `.something`, so `a@b` and `@wrong` are not matched.

**Exercise 7 (modify content):** Convert every date `dd-mm-yyyy` in a file to `yyyy-mm-dd` and write the result to a new file. Return how many dates were changed.

```python
import re

DATE_PATTERN: str = r"\b(\d{2})-(\d{2})-(\d{4})\b"

def convert_dates(source: str, destination: str) -> int:
    with open(source, "r", encoding="utf-8") as file:
        new_text, replacements = re.subn(DATE_PATTERN, r"\3-\2-\1", file.read())
    with open(destination, "w", encoding="utf-8") as file:
        file.write(new_text)
    return replacements

with open("dates.txt", "w", encoding="utf-8") as file:
    file.write("exam 09-12-2026 and 1-1-2027 or 31-01-2027\n")
print(convert_dates("dates.txt", "dates_iso.txt"))  # 2 -> '1-1-2027' has no 2 digit day/month
with open("dates_iso.txt", "r", encoding="utf-8") as file:
    print(file.read(), end="")  # exam 2026-12-09 and 1-1-2027 or 2027-01-31
```

The groups `(...)` are numbered 1, 2, 3, so `\3-\2-\1` puts the year first.

**Exercise 8 (binary file):** Write all 256 possible byte values to a binary file, read them back and read only the first 4 bytes.

```python
with open("all.bin", "wb") as file:
    file.write(bytes(range(256)))
with open("all.bin", "rb") as file:
    data = file.read()
print(len(data), data == bytes(range(256)))  # 256 True
with open("all.bin", "rb") as file:
    print(file.read(4))                      # b'\x00\x01\x02\x03'
```

Most of these bytes are not valid UTF-8 text, so opening this file with `"r"` would give a `UnicodeDecodeError`.

**Exercise 9:** Copy any file (also images or pdf's) in chunks, so even a very big file does not have to fit in memory. Return the number of copied bytes.

```python
DEFAULT_CHUNK_SIZE: int = 1024

def copy_binary(source: str, destination: str, chunk_size: int = DEFAULT_CHUNK_SIZE) -> int:
    copied = 0
    with open(source, "rb") as src, open(destination, "wb") as dst:
        while chunk := src.read(chunk_size):
            dst.write(chunk)
            copied += len(chunk)
    return copied

with open("original.bin", "wb") as file:
    file.write(bytes(range(256)) * 5)
print(copy_binary("original.bin", "copy.bin", chunk_size=100))  # 1280
with open("original.bin", "rb") as a, open("copy.bin", "rb") as b:
    print(a.read() == b.read())  # True
```

`read(chunk_size)` returns an empty `bytes` object at the end of the file, which is "falsy", so the `while` stops.

**Exercise 10 (search in a binary file):** Every file type starts with fixed bytes, the "magic number". Create a `FileTypeDetector` class that recognises png, pdf and jpg files, and a function that finds the position of some bytes in a file.

```python
def find_bytes(path: str, value: bytes) -> int:
    with open(path, "rb") as file:
        return file.read().find(value)

class FileTypeDetector:
    SIGNATURES: dict[bytes, str] = {
        b"\x89PNG\r\n\x1a\n": "png",
        b"%PDF": "pdf",
        b"\xff\xd8\xff": "jpg",
    }

    def detect(self, path: str) -> str:
        with open(path, "rb") as file:
            header = file.read(max(len(signature) for signature in self.SIGNATURES))
        for signature, file_type in self.SIGNATURES.items():
            if header.startswith(signature):
                return file_type
        return "unknown"

with open("image.png", "wb") as file:
    file.write(b"\x89PNG\r\n\x1a\n" + b"rest of the image")
with open("text.txt", "wb") as file:
    file.write(b"hi")
detector = FileTypeDetector()
print(detector.detect("image.png"), detector.detect("text.txt"))  # png unknown
print(find_bytes("image.png", b"PNG"))  # 1
```


## Code Analysis

There is a code provided below by a programmer. Looking to the initializer of the class, it seems the code starts by reading data from a file. Unfortunately, we don't have access to the file, but we can analyze the code and understand how the content of the file is structured.

- Read the body of `load_data(self)`. Try to guess how the data columns are structured.
- Reading the method `load_data(self)` we may understand the structure of the data columns and data types, but still we don't know the meaning of data values. This is something we can extract from the method `construct_temprature_list(self)`. Read this method carefully and try to explain what will be result of this method? 
- Manually write some lines within a text file and try to run the code using your own data values. Does it print what you expect?


```python

class TemperatureDataAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.temperature_data = []
    # Method to open the file and load lines as an attribute
    def load_data(self):
        with open(self.file_path, 'r') as file:
            data = [line.strip().split() for line in file]
            self.temperature_data = [list(map(int,d[:-1]))+[float(d[len(d)-1])] for d in data]    
    # Method to perform the analysis and construct the list
    def construct_temperature_list(self):
        temperature_list = []
        for data in self.temperature_data:
            month, day, year, temperature = data[:]
            if year not in [item[0] for item in temperature_list]:
                temperature_list.append((year, {}))
            if month not in temperature_list[-1][1]:
                temperature_list[-1][1][month] = 0.0
            temperature_list[-1][1][month] = max(temperature , temperature_list[-1][1][month]) 
        return temperature_list

def main():
    file_path = './temps.txt'  
    analyzer = TemperatureDataAnalyzer(file_path)
    analyzer.load_data()
    temperature_list = analyzer.construct_temperature_list()
    print(temperature_list)

if __name__ == '__main__':
    main()

```
**Structure of the file (from `load_data`):** every line is split on whitespace. All columns except the last are converted to `int`, the last one to `float`. In `construct_temperature_list` a line is unpacked as `month, day, year, temperature`, so a line looks like:

```
1 20 2023 7.25
```

= month 1, day 20, year 2023, temperature 7.25. `self.temperature_data` becomes a list like `[[1, 20, 2023, 7.25], ...]`.

**Result of `construct_temperature_list`:** a list of tuples `(year, {month: highest temperature of that month})`, one tuple per year. With my own `temps.txt` (see `week10/temps.txt`):

```
1 5 2023 3.5
1 20 2023 7.25
2 3 2023 10.0
1 2 2024 -1.5
1 9 2024 4.0
```

the output is what I expected:

```
[(2023, {1: 7.25, 2: 10.0}), (2024, {1: 4.0})]
```

**But testing with other data shows two bugs:**

| Input (`temps.txt`) | Expected | Actual |
|---|---|---|
| `1 1 2024 -5.0` / `1 2 2024 -2.5` | `[(2024, {1: -2.5})]` | `[(2024, {1: 0.0})]` |
| `1 1 2023 5.0` / `1 1 2024 8.0` / `2 1 2023 9.0` | `[(2023, {1: 5.0, 2: 9.0}), (2024, {1: 8.0})]` | `[(2023, {1: 5.0}), (2024, {1: 8.0, 2: 9.0})]` |

1. A new month starts at `0.0`, so when all temperatures of a month are below zero the "maximum" is `0.0`, a temperature that was never measured. Fix: start with the first measured temperature of that month.
2. The code always writes into `temperature_list[-1]`, the *last added* year, instead of the year of the current line. That only works when the file is sorted by year. February 2023 ends up under 2024. Fix: look up the tuple of the correct year.

**Fixed version** (also in `week10/main.py`):

```python
class TemperatureDataAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.temperature_data = []
    # Method to open the file and load lines as an attribute
    def load_data(self):
        with open(self.file_path, 'r') as file:
            data = [line.strip().split() for line in file]
            self.temperature_data = [list(map(int,d[:-1]))+[float(d[len(d)-1])] for d in data]
    # Find the month dictionary of a year, add the year when it is new
    def get_months_of_year(self, temperature_list, year):
        for list_year, months in temperature_list:
            if list_year == year:
                return months
        months = {}
        temperature_list.append((year, months))
        return months
    # Method to perform the analysis and construct the list
    def construct_temperature_list(self):
        temperature_list = []
        for data in self.temperature_data:
            month, day, year, temperature = data[:]
            months = self.get_months_of_year(temperature_list, year)
            if month not in months:
                months[month] = temperature
            months[month] = max(temperature, months[month])
        return temperature_list
```

`get_months_of_year` returns the dictionary object that is *inside* the tuple, so changing `months[month]` changes the dictionary in the list directly (a tuple itself cannot be changed, but the dictionary inside it can). Both cases from the table now give the expected output, and an empty file gives `[]`.
