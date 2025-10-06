"""Small demo script with input validation and helper functions.

This file refactors the original interactive script into functions
that can be tested and reused. It includes:
- voting eligibility check
- number sign check (positive/negative/zero)
- score grade check (distinction/pass/fail)
- even/odd check
- comparison examples
"""

def is_eligible_to_vote(age: int) -> bool:
    """Return True if age >= 18."""
    return age >= 18


def number_sign(n: int) -> str:
    """Return 'positive', 'negative', or 'zero' for integer n."""
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    return "zero"


def grade_from_score(score: int) -> str:
    """Return grade category for a numeric score."""
    if score >= 70:
        return "distinction"
    if 50 <= score < 70:
        return "pass"
    return "fail"


def is_even(n: int) -> bool:
    """Return True if n is even, False otherwise."""
    return n % 2 == 0


def print_comparisons(a: int, b: int) -> None:
    """Print comparison examples between two integers."""
    print(f"a = {a}, b = {b}")
    print(f"a == b: {a == b}")
    print(f"a > b : {a > b}")
    print(f"b > a : {b > a}")
    print(f"b != a : {b != a}")


def ask_int(prompt: str) -> int:
    """Prompt the user until a valid integer is entered."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")


def main() -> None:
    # Voting eligibility
    age = ask_int("Enter your age: ")
    if is_eligible_to_vote(age):
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")

    print("\nexamples:")
    print_comparisons(50, 100)

    # Number sign
    num = ask_int("Enter a number: ")
    print(number_sign(num))

    # Score -> grade
    score = ask_int("Enter your score: ")
    print(grade_from_score(score))

    # Even/odd
    number = ask_int("Enter any number to check even/odd: ")
    if is_even(number):
        print("even number")
    else:
        print("odd number")


if __name__ == "__main__":
    main()