from validator_collection import validators, errors


def main():
    check_value(input("What's your email address? "))


def check_value(value):
    try:
        validators.email(value)
        print("valid")
    except (errors.EmptyValueError, errors.CannotCoerceError, errors.InvalidEmailError):
        print("invalid")


if __name__ == "__main__":
    main()
