#!/usr/bin/python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)

def test_temperature(temp_str: str) -> int:
    try:
        return input_temperature(temp_str)
    except Exception as e:
        print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    tmp = test_temperature("abc")
    #n = test_temperature("5")

    print("=== Garden Temperature ===\n"
          "Input data is '25'"
          "Temperature is now", {tmp}, "ºC\n")