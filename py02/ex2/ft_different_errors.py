def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            try:
                int("str")
            except Exception as e:
                print(f"Caught ValueError: {e}")
        case 1:
            try:
                1 / 0
            except Exception as e:
                print(f"Caught ZeroDivisionError: {e}")
        case 2:
            try:
                open("archive.txt")
            except Exception as e:
                print(f"Caught FileNotFoundError: {e}")
        case 3:
            try:
                print("hello" + 15)    # type: ignore
            except Exception as e:
                print(f"Caught TypeError: {e}")
        case _:
            return


def test_error_types() -> None:
    for i in range(0, 5):
        print(f"Testing operation {i}...")
        garden_operations(i)
    print("Operation completed successfully")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===\n")
    test_error_types()
    print("All error types tested successfully!")
