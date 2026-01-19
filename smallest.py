import sys

def find_smallest_largest(num1,num2,num3):
    smallest = min(num1,num2,num3)
    largest = max(num1,num2,num3)
    return smallest, largest

if __name__ == "__main__":
    print("Find Smallest and Largest of Three Numbers")

    if len(sys.argv) != 4:
        print("Error: Please provide three numbers as arguments")
        print("Usage: python numbers.py <num1> <num2> <num3>")
        sys.exit(1)

    try:
        num1= float(sys.argv[1])
        num2= float(sys.argv[2])
        num3= float(sys.argv[3])

        smallest, largest = find_smallest_largest(num1,num2,num3)

        print("Smallest number:", smallest)
        print("Largest number:", largest)

    except ValueError:
        print("Error: All inputs must be numbers")
        sys.exit(1)
