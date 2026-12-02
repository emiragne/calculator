from batch_calculator import process_calculation

def test_successful_calculations():
	assert process_calculation("add", "2", "  3	") == ("OK", 5, "")
	assert process_calculation("subtract", "4", "3.2") == ("OK", 4 - 3.2, "") # Floating point math error here
	assert process_calculation("divide", "12", "4") == ("OK", 3, "")
	assert process_calculation("multiply", "2", "-3") == ("OK", -6, "")

def test_expected_errors():
	assert process_calculation("lorem ipsum", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("add", "two", "3") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("divide", "2", "0") == ("ERROR", "", "DIVISION_BY_ZERO")