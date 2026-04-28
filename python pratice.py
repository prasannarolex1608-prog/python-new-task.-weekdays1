#1. Log File Analyzer

logs = ["ERROR: Disk full", "INFO: User logged in", "WARNING: CPU high", "ERROR: Disk full"]

error_count = 0
warning_count = 0
info_count = 0

for log in logs:
    if "ERROR" in log:
        error_count += 1
    elif "WARNING" in log:
        warning_count += 1
    elif "INFO" in log:
        info_count += 1

print("ERROR:", error_count)
print("WARNING:", warning_count)
print("INFO:", info_count)

if error_count >= warning_count and error_count >= info_count:
    print("Most frequent: ERROR")
elif warning_count >= error_count and warning_count >= info_count:
    print("Most frequent: WARNING")
else:
    print("Most frequent: INFO")


#2. Student Result Processing You have a list of students with marks:
students = [("A", 85), ("B", 40), ("C", 72), ("D", 30)]

passed = []
total = 0
topper = ("", 0)

for name, marks in students:
    if marks >= 50:
        passed.append(name)
    total += marks
    if marks > topper[1]:
        topper = (name, marks)

average = total / len(students)

print("Passed students:", passed)
print("Average marks:", average)
print("Topper:", topper)

#3. E-commerce Cart System
cart = {"apple": 2, "banana": 3, "milk": 1}
prices = {"apple": 50, "banana": 20, "milk": 60}

total = 0
for item in cart:
    total += cart[item] * prices[item]

if total > 100:
    final_amount = total - (total * 0.1)
else:
    final_amount = total

print("Total:", total)
print("Final amount:", final_amount)

#4.. Password Strength Checker
def check_password(password):
    if len(password) < 8:
        return "Weak"

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_special = True

    if has_upper and has_lower and has_digit and has_special:
        return "Strong"
    else:
        return "Weak"

print(check_password("Hello@123"))
print(check_password("hello123"))

#5.. Rotate Array to Sorted Form
arr = [4, 5, 6, 1, 2, 3]

for i in range(len(arr)):
    if arr == sorted(arr):
        break
    first = arr[0]
    arr = arr[1:] + [first]

print(arr)


