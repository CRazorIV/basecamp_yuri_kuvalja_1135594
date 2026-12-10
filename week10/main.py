from pathlib import Path

# import re

# ENCODING: str = "utf-8"
# EMAIL_PATTERN: str = r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"
# DATE_PATTERN: str = r"\b(\d{2})-(\d{2})-(\d{4})\b"
# DEFAULT_CHUNK_SIZE: int = 1024


# # Exercise 1: str -> bytes (encode) and bytes -> str (decode)
# def encode_text(text: str) -> bytes:
#     return text.encode(ENCODING)


# def decode_bytes(data: bytes) -> str:
#     return data.decode(ENCODING)


# # ascii only knows 128 characters, unknown ones become '?'
# def encode_ascii_safe(text: str) -> bytes:
#     return text.encode("ascii", errors="replace")


# # Exercise 2: write a list of lines ('w' overwrites) and read the whole file
# def write_lines(path, lines: list[str]) -> None:
#     with open(path, "w", encoding=ENCODING) as file:
#         for line in lines:
#             file.write(line + "\n")


# def read_text(path) -> str:
#     with open(path, "r", encoding=ENCODING) as file:
#         return file.read()


# # Exercise 3: (lines, words, characters) like the unix 'wc' command
# def count_file_stats(path) -> tuple[int, int, int]:
#     lines, words, characters = 0, 0, 0
#     with open(path, "r", encoding=ENCODING) as file:
#         for line in file:
#             lines += 1
#             words += len(line.split())
#             characters += len(line)
#     return lines, words, characters


# # Exercise 4: 'a' mode adds to the end instead of overwriting
# class Logger:
#     def __init__(self, path) -> None:
#         self.path = path

#     def log(self, message: str) -> None:
#         with open(self.path, "a", encoding=ENCODING) as file:
#             file.write(message + "\n")

#     def read_all(self) -> list[str]:
#         with open(self.path, "r", encoding=ENCODING) as file:
#             return [line.rstrip("\n") for line in file]


# # Exercise 5: exact (case sensitive) search, returns 1-based line numbers
# def find_lines_with_word(path, word: str) -> list[int]:
#     with open(path, "r", encoding=ENCODING) as file:
#         return [number for number, line in enumerate(file, start=1) if word in line.split()]


# # Exercise 6: search a pattern with a regular expression
# def find_emails(path) -> list[str]:
#     return re.findall(EMAIL_PATTERN, read_text(path))


# # Exercise 7: modify content: dd-mm-yyyy -> yyyy-mm-dd, write to a new file
# def convert_dates(source, destination) -> int:
#     new_text, replacements = re.subn(DATE_PATTERN, r"\3-\2-\1", read_text(source))
#     with open(destination, "w", encoding=ENCODING) as file:
#         file.write(new_text)
#     return replacements


# # Exercise 8: binary files use 'wb' / 'rb' and work with bytes, not str
# def write_bytes(path, data: bytes) -> None:
#     with open(path, "wb") as file:
#         file.write(data)


# def read_bytes(path) -> bytes:
#     with open(path, "rb") as file:
#         return file.read()


# def read_header(path, size: int) -> bytes:
#     with open(path, "rb") as file:
#         return file.read(size)


# # Exercise 9: copy any file (image, pdf, ...) in chunks so big files fit in memory
# def copy_binary(source, destination, chunk_size: int = DEFAULT_CHUNK_SIZE) -> int:
#     copied = 0
#     with open(source, "rb") as src, open(destination, "wb") as dst:
#         while chunk := src.read(chunk_size):
#             dst.write(chunk)
#             copied += len(chunk)
#     return copied


# # Exercise 10: search in a binary file, detect the type by its first bytes ("magic number")
# def find_bytes(path, value: bytes) -> int:
#     return read_bytes(path).find(value)


# class FileTypeDetector:
#     SIGNATURES: dict[bytes, str] = {
#         b"\x89PNG\r\n\x1a\n": "png",
#         b"%PDF": "pdf",
#         b"\xff\xd8\xff": "jpg",
#     }

#     def detect(self, path) -> str:
#         header = read_header(path, max(len(signature) for signature in self.SIGNATURES))
#         for signature, file_type in self.SIGNATURES.items():
#             if header.startswith(signature):
#                 return file_type
#         return "unknown"


# Code analysis: fixed TemperatureDataAnalyzer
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

def main():
    # temps.txt next to this file, so it works from any working directory
    file_path = Path(__file__).parent / 'temps.txt'
    analyzer = TemperatureDataAnalyzer(file_path)
    analyzer.load_data()
    temperature_list = analyzer.construct_temperature_list()
    print(temperature_list)

if __name__ == '__main__':
    main()
