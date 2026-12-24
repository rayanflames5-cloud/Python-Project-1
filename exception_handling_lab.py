"""
exception_handling_lab.py
@author: Rayan Aitoufkir ITP 150
Date Created: November 26, 2026
This script works through the basics of understanding errors and exceptions
and exception handlers.
"""


def validate_age():
    while True:
        try:
            age = int(input('Please enter age >= 65 to see senior citizen discount.'))
            if age < 65:
                raise ValueError
            else:  # This else belongs to the if and not to the try block
                return age
        except ValueError:
            print('Invalid. The age must be >= 65')


def find_length(val1):
    try:
        result = len(val1)
    except TypeError:
        # This block executes if a TypeError occurs in the 'try' block
        print('Error: Cannot find length of incompatible type.', type(val1))
        print('Please provide compatible sequence types (e.g., list, string).')
        return None  # Indicate failure by returning None
    else:
        # This block executes ONLY if no exception occurred in the 'try' block
        print("The length is", result)
        return result
    finally:
        # This block ALWAYS executes, regardless of success or failure
        print("Find length attempt concluded.")


def process_the_file(filename):
    found_file = False  # set before try so finally can always check it
    try:
        file = open(filename, 'r')
        found_file = True  # only reached if the file opened
        # file.write('Writing in the file') # Uncomment for 2nd call
    except FileNotFoundError:  # prefer to use specific before broad
        print('The file was not found.')
    except IOError as err:
        print('The process cannot take place on the file:', err)
    except Exception as err:  # broad exception that will catch anything other than above
        print('An error occurred and it was.', err)
    finally:  # finally blocks always execute and they can throw an error
        # so consider if you need a finally block. Be careful with it.
        if found_file:
            file.close()


def main():

    print('Task 1. Raise Syntax Error.')
    # print('Hello World") # Comment out and then fix as shown below
    print('Hello World')

    print('Task 2. Raise Runtime Error.')
    num_tests = 0
    test1 = 70
    test2 = 80
    test3 = 90
    # average = (test1 + test2 + test3) / num_tests # comment then use below:
    num_tests = 3
    average = (test1 + test2 + test3) / num_tests
    print(average)

    print('Task 3. Logic Error')
    average = test1 + test2 + test3 / num_tests  # Ooops forgot the ()
    print(average)

    print('Task 4. ValueError')
    # age = validate_age()
    # print('An age of', age, 'gets a Senior Citizen discount of 5%.')

    print('Task 5. TypeError')
    print(find_length(10))
    print(find_length('ten'))

    print('Task 6. File I/O Errors')
    # Create elephants.txt if it is missing (existing contents are kept)
    open('elephants.txt', 'a').close()
    # process_the_file('elephants.text') # Call 1. FileNotFound
    process_the_file('elephants.txt')  # Call 2. Not writable
    # process_the_file('elephants.txt') # Call 3.


if __name__ == '__main__':
    main()