print("Enter amount of test cases:")
test_cases_number = int(input())
data = []

# Test cases input
for i in range(test_cases_number):
    print(f"{i+1}. enter test case number:")
    test_case = input().replace(" ", "")
    while len(test_case) != 4:
        print("Invalid input. Test case must be a 4-digit number. Please try again.")
        test_case = input()
    data.append(test_case)

# Calculate if square is possible for each test case
for j in range(len(data)):
    test_case = data[j]
    digits = []
    i = 4
    while i > 0:
        digits = test_case % 10
        test_case = test_case // 10
        i -= 1
    digits.reverse()


print(data)
