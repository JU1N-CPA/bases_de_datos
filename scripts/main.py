import random
import time
def main():
    time_sleep = 10
    opt = input("press 1 for sum and 2 for rest: ")

    while opt == '1' or opt == '2':
        if opt == '1':
            print("Sum")
            num1 = random.randint(1, 100)
            num2 = random.randint(1, 100)
            print(f"What is {num1} + {num2}?")
            time.sleep(time_sleep)
            print(num1 + num2)
        if opt == '2':
            print("Rest")
            num1 = random.randint(1, 100)
            num2 = random.randint(1, 100)
            print(f"What is {num1} - {num2}?")
            time.sleep(time_sleep)
            print(num1 - num2)
        opt = input("press 1 for sum, 2 for rest and 3 to finish: ")

if __name__ == "__main__":
    main()