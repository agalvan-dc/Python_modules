#!/usr/bin/python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature(temp_str: str) -> int:
    try:
        if input_temperature(temp_str) > 40:
            raise Exception(f"{input_temperature(temp_str)}"
                            "ºC is to hot for plants (max 40º)")
        elif input_temperature(temp_str) < 0:
            raise Exception(f"{input_temperature(temp_str)}"
                            "ºC is to cold for plants (min 0º)")
        else:
            return (input_temperature(temp_str))
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
        return 0


if __name__ == "__main__":
    tmp = test_temperature("abc")
    print("=== Garden Temperature ===\n"
          "Input data is '25'"
          "Temperature is now", {tmp}, "ºC\n")
