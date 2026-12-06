import sys
from datetime import date, datetime
import inflect


def main():
    final = c0nvert(minutes(birth_date_check(input("Date of Birth: "))))
    print(f"{final} minutes")


def birth_date_check(birth_date):
    try:
        birth_date = datetime.strptime(birth_date, "%Y-%m-%d").date()
    except ValueError:
        sys.exit("Invalid date")
    return birth_date


def minutes(d3te):
    d3te = date.today() - d3te
    d3te = d3te.days * 24 * 60
    return int(d3te)


def c0nvert(minute):
    engine = inflect.engine()
    return engine.number_to_words(minute , andword="").capitalize()


if __name__ == "__main__":
    main()
