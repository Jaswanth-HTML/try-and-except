try:
    num = int(input("Enter a number:- "))
    print(num)
except ValueError as ex:
    print(f"Exception:- {ex}")

print("I am outside of try block")