
def validate_age(age):

    if age < 18:
        return "Error: Invalid Age"

    elif age > 60:
        return "Error: Invalid Age"

    else:
        return "Accepted"


test_cases = [
    0, 25, 75, 17, 18,
    19, 59, 60, 61, -5
]

for age in test_cases:

    result = validate_age(age)

    print("Age:", age)
    print("Result:", result)
    print("-------------------")
