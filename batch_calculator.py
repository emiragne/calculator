"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """

    a_text = a_text.strip()
    b_text = b_text.strip()

    if "-" in a_text:
        if a_text[0] != "-" or not a_text[1:].isdecimal():
            return ("ERROR", "", "INVALID_NUMBER")
    elif not a_text.isdecimal():
        if not "." in a_text and len(a_text.split(".")) <= 2:
            return ("ERROR", "", "INVALID_NUMBER")

    if "-" in b_text:
        if b_text[0] != "-" or not b_text[1:].isdecimal():
            return ("ERROR", "", "INVALID_NUMBER")
    elif not b_text.isdecimal():
        if not "." in b_text and len(b_text.split(".")) <= 2:
            return ("ERROR", "", "INVALID_NUMBER")

    a = float(a_text.strip())
    b = float(b_text.strip())

    result = None

    match operation.strip():
        case "add":
            result = add(a, b)

        case "subtract":
            result = subtract(a, b)

        case "divide":
            if b == 0:
                return ("ERROR", "", "DIVISION_BY_ZERO")
            result = divide(a, b)

        case "multiply":
            result = multiply(a, b)

        case _:
            return ("ERROR", "", "UNKNOWN_OPERATION")

    return ("OK", result, "")