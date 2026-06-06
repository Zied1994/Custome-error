class Error(Exception):
    pass

class ValueTooSmallError (Error):
    pass

class ValueTooLargeError (Error):
    pass
number = 10


while True:
    try:
        i_num = int (input("Enter a number :"))
        if i_num < number:
            raise ValueTooSmallError
        elif i_num > number:
            raise ValueTooLargeError
        break
    except ValueTooSmallError :
        print("value is too small, try again!")
    except ValueTooLargeError:
        print("value is too large, try again!")
print("you guessed it correctly. :")
