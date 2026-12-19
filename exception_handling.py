# Module 02: Exception Handling
try:
    numerator = int(input("Enter numerator: "))
    denominator = int(input("Enter denominator: "))
    result = numerator / denominator
    print("Result:", result)

except ValueError:
    print("Please enter valid whole numbers.")

except ZeroDivisionError:
    print("A number cannot be divided by zero.")

finally:
    print("Program execution completed.")
