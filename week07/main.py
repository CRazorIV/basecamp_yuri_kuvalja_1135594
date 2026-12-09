# import copy

# # Step-01 exercise 1: use the global x instead of a local x
# x = 10

# def my_function() -> None:
#     global x
#     x = 5
#     print("Inside the function, x =", x)

# my_function()
# print("Outside the function, x =", x)


# # Step-01 exercise 2: keep every item for which the lambda returns True
# def check_with_lambda(lam, l: list) -> list:
#     return [item for item in l if lam(item)]

# print(check_with_lambda(lambda a: a < 10, [1, 6, 19, 22, 7]))  # [1, 6, 7]
# print(check_with_lambda(lambda a: a[1] == 'b', ["abc", "bcd", "ube", "cur"]))  # ['abc', 'ube']


# # Step-01 exercise 3: filter and map on a list of names
# NAMES: list[str] = ["Mia", "Alex", "Sarah", "Benjamin", "Eve", "Christopher", "Leo", "Isabella", "Max", "Jonathan"]
# MIN_NAME_LENGTH: int = 5

# def get_long_names(names: list[str]) -> list[str]:
#     return list(filter(lambda name: len(name) > MIN_NAME_LENGTH, names))

# def names_to_upper(names: list[str]) -> list[str]:
#     return list(map(lambda name: name.upper(), names))

# print(get_long_names(NAMES))
# print(names_to_upper(NAMES))


# # Step-02 exercise 4: sort ascending on the last item of each tuple
# def sort_on_last_item(tuples: list[tuple]) -> list[tuple]:
#     return sorted(tuples, key=lambda t: t[-1])

# print(sort_on_last_item([(1, 5, 4), (1, 2), (8, 5, 19, 0)]))  # [(8, 5, 19, 0), (1, 2), (1, 5, 4)]


# # Step-02 exercise 5: tuples with the numbers 1..max_number in pairs of 2
# def create_pairs(max_number: int) -> list[tuple[int, int]]:
#     pairs: list[tuple[int, int]] = []
#     for number in range(1, max_number, 2):
#         pairs.append((number, number + 1))
#     return pairs

# print(create_pairs(10))  # [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10)]


# # Step-02 exercise 6: drop the tuples whose first item is odd
# def remove_odd_first(pairs: list[tuple[int, int]]) -> list[tuple[int, int]]:
#     is_odd = lambda pair: pair[0] % 2 != 0
#     return [pair for pair in pairs if not is_odd(pair)]

# print(remove_odd_first(create_pairs(10)))  # []


# # Step-02 exercise 7B: copy() vs deepcopy() on a list of lists
# grid: list[list[int]] = [[1, 2], [3, 4]]
# shallow: list[list[int]] = grid.copy()
# deep: list[list[int]] = copy.deepcopy(grid)
# grid[0][0] = 99
# print(shallow)  # [[99, 2], [3, 4]]
# print(deep)     # [[1, 2], [3, 4]]


# Step-03 exercise 1: first list are the keys, second list the values
def merge_lists_into_dictionary(l1: list, l2: list) -> dict:
    return dict(zip(l1, l2))

print(merge_lists_into_dictionary(['red', 'green', 'blue'], ['#FF0000', '#008000', '#0000FF']))


# Step-03 exercise 2: keep the keys in order, put the values in reversed order
def swith_the_values(l: list[dict]) -> list[dict]:
    keys: list = [key for d in l for key in d.keys()]
    values: list = [value for d in l for value in d.values()]
    return [{key: value} for key, value in zip(keys, reversed(values))]

print(swith_the_values([{'Math': 81}, {'Physics': 83}, {'Chemistry': 87}, {'English': 42}]))


# Step-03 exercise 3 + 4: subjects whose status (second tuple value) matches
def create_status_list(l: dict[str, tuple], status: str) -> list[str]:
    return [subject for subject, (_, result) in l.items() if result == status]

def create_pass_list(l: dict[str, tuple]) -> list[str]:
    return create_status_list(l, "Pass")

def create_fail_list(l: dict[str, tuple]) -> list[str]:
    return create_status_list(l, "Fail")

# Merge both lists into {'Pass': [...], 'Fail': [...]}
def create_result_dictionary(l: dict[str, tuple]) -> dict[str, list[str]]:
    return merge_lists_into_dictionary(["Pass", "Fail"], [create_pass_list(l), create_fail_list(l)])


# Step-03 exercise 5: every subject becomes its own key, sorted on the key
def result_per_subject(results: dict[str, list[str]]) -> dict[str, str]:
    per_subject: dict[str, str] = {subject: status for status, subjects in results.items() for subject in subjects}
    return dict(sorted(per_subject.items()))

grades: dict[str, tuple] = {'Math': (81, "Pass"), 'Physics': (50, "Fail"), 'Chemistry': (90, "Pass"), 'English': (42, "Fail")}
print(create_pass_list(grades))
print(create_result_dictionary(grades))
print(result_per_subject(create_result_dictionary(grades)))


# Step-03 exercise 6: same functions with a different starting dictionary
sports: dict[str, tuple] = {'Soccer': (9, "Pass"), 'Snowboarding': (3, "Fail"), 'Tennis': (7, "Pass")}
print(create_result_dictionary(sports))
print(result_per_subject(create_result_dictionary(sports)))
