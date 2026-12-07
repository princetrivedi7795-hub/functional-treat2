


"""
Project: Data Analyzer and Transformer
Description: A menu-driven Python program to analyze
and transform 1D and 2D datasets.
"""

# Global variable
dataset_summary = {}


# 1. Function to input data
def input_data():
    """Accept 1D or 2D data from the user."""

    global dataset_summary

    print("\nChoose Data Type:")
    print("1. 1D Array")
    print("2. 2D Array")

    choice = input("Enter your choice: ")

    if choice == "1":
        values = input("Enter numbers separated by spaces: ")
        data = list(map(int, values.split()))

    elif choice == "2":
        print("Enter rows separated by semicolons.")
        print("Example: 12 21 34; 43 56 78")

        rows = input("Enter 2D data: ").split(";")
        data = [list(map(int, row.split())) for row in rows]

    else:
        print("Invalid data type!")
        return None

    dataset_summary = {
        "Total Values": len(flatten_data(data)),
        "Data Type": "2D" if choice == "2" else "1D"
    }

    print("\nData stored successfully!")
    display_data(data)
    return data


# Helper function to convert 2D list into 1D list
def flatten_data(data):
    """Convert nested lists into a single list."""

    if data and isinstance(data[0], list):
        return [item for row in data for item in row]

    return data


# 2. Display data
def display_data(data):
    """Display 1D or 2D dataset."""

    print("\nDataset:")

    if data and isinstance(data[0], list):
        for row in data:
            print(" | ".join(map(str, row)))
    else:
        print(data)


# 3. Built-in functions
def data_summary(data):
    """Display basic statistics using built-in functions."""

    numbers = flatten_data(data)

    if not numbers:
        print("Dataset is empty!")
        return

    print("\nData Summary:")
    print("Total elements:", len(numbers))
    print("Minimum value:", min(numbers))
    print("Maximum value:", max(numbers))
    print("Sum of all values:", sum(numbers))
    print("Average value:", sum(numbers) / len(numbers))


# 4. User-defined functions
def calculate_average(numbers):
    """Calculate average of numbers."""

    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


def find_duplicates(numbers):
    """Find duplicate values in the dataset."""

    return list(set(
        number for number in numbers
        if numbers.count(number) > 1
    ))


def find_unique(numbers):
    """Find unique values in the dataset."""

    return list(dict.fromkeys(numbers))


# 5. *args and **kwargs
def display_statistics(*args, **kwargs):
    """Accept multiple values and keyword arguments."""

    print("\nStatistics using *args:")

    if args:
        print("Total:", sum(args))
        print("Minimum:", min(args))
        print("Maximum:", max(args))
        print("Average:", sum(args) / len(args))

    print("\nStatistics using **kwargs:")

    for key, value in kwargs.items():
        print(key, ":", value)


# 6. Recursive factorial function
def factorial(num):
    """Calculate factorial using recursion."""

    if num == 0 or num == 1:
        return 1

    return num * factorial(num - 1)


# 7. Lambda function with filter and map
def filter_data(data):
    """Filter and transform data using lambda."""

    numbers = flatten_data(data)

    threshold = int(input(
        "Enter threshold value: "
    ))

    print("\nChoose filtering option:")
    print("1. Values greater than or equal to threshold")
    print("2. Values less than or equal to threshold")

    choice = input("Enter choice: ")

    if choice == "1":
        filtered = list(
            filter(lambda x: x >= threshold, numbers)
        )

    elif choice == "2":
        filtered = list(
            filter(lambda x: x <= threshold, numbers)
        )

    else:
        print("Invalid choice!")
        return

    print("\nFiltered Data:", filtered)

    # Map function to transform filtered values
    transformed = list(
        map(lambda x: x * 2, filtered)
    )

    print("Transformed Data (Double):", transformed)


# 8. Sorting data
def sort_data(data):
    """Sort 1D data or rows of a 2D list."""

    print("\nChoose sorting option:")
    print("1. Ascending")
    print("2. Descending")

    choice = input("Enter your choice: ")

    reverse = choice == "2"

    if choice not in ["1", "2"]:
        print("Invalid choice!")
        return

    if data and isinstance(data[0], list):

        print("\nOriginal 2D Data:")
        display_data(data)

        # sort() changes original list
        for row in data:
            row.sort(reverse=reverse)

        print("\nSorted rows using sort():")
        display_data(data)

        # sorted() creates a new sorted list
        new_data = sorted(data, reverse=reverse)

        print("\nSorted rows using sorted():")
        display_data(new_data)

    else:
        # sort() changes original list
        data.sort(reverse=reverse)

        print("\nSorted Data using sort():")
        print(data)

        # sorted() returns a new list
        new_data = sorted(data, reverse=reverse)

        print("\nSorted Data using sorted():")
        print(new_data)


# 9. Return multiple values
def get_statistics(data):
    """Return minimum, maximum, sum and average."""

    numbers = flatten_data(data)

    if not numbers:
        return None, None, 0, 0

    minimum = min(numbers)
    maximum = max(numbers)
    total = sum(numbers)
    average = calculate_average(numbers)

    return minimum, maximum, total, average


# 10. Global summary function
def update_global_summary(data):
    """Update global dataset summary."""

    global dataset_summary

    numbers = flatten_data(data)

    if numbers:
        dataset_summary = {
            "Total Values": len(numbers),
            "Minimum": min(numbers),
            "Maximum": max(numbers),
            "Sum": sum(numbers),
            "Average": sum(numbers) / len(numbers)
        }


# Main program
def main():
    """Main menu of Data Analyzer and Transformer."""

    data = []

    print("=" * 45)
    print("Welcome to the Data Analyzer and Transformer Program")
    print("=" * 45)

    while True:

        print("\nMain Menu:")
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Calculate Factorial (Recursion)")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Exit Program")

        choice = input("\nPlease enter your choice: ")

        if choice == "1":

            result = input_data()

            if result is not None:
                data = result
                update_global_summary(data)

        elif choice == "2":

            if data:
                data_summary(data)
            else:
                print("Please input data first!")

        elif choice == "3":

            num = int(input("Enter a number to calculate factorial: "))

            if num < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                print("Factorial of", num, "is:", factorial(num))

        elif choice == "4":

            if data:
                filter_data(data)
            else:
                print("Please input data first!")

        elif choice == "5":

            if data:
                sort_data(data)
            else:
                print("Please input data first!")

        elif choice == "6":

            if data:
                minimum, maximum, total, average = get_statistics(data)

                print("\nDataset Statistics:")
                print("Minimum value:", minimum)
                print("Maximum value:", maximum)
                print("Sum of all values:", total)
                print("Average value:", round(average, 2))

                numbers = flatten_data(data)

                display_statistics(
                    *numbers,
                    **dataset_summary
                )

                print("\nFunction Documentation:")
                print(main.__doc__)

            else:
                print("Please input data first!")

        elif choice == "7":

            print("\nThank you for using the Data Analyzer and Transformer Program.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1 to 7.")


# Run the program
if __name__ == "__main__":
    main()
