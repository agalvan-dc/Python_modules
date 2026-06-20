#!/usr/bin/python3

def secure_archive(file: str, option: str = "r",
                   text: str = "") -> tuple[bool, str]:
    try:
        with open(file, option) as file_io:
            if option == "w" or option == "a":
                file_io.write(text)
                return True, "Content successfully written to file"
            else:
                content = file_io.read()
                return True, content
                
    except Exception as e:
        return False, str(e)


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive('/not/existing/file', 'r'))

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive('/etc/master.passwd', 'r'))

    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive('archivo_seguro.txt', 'w', 'hello hello'))

    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive('archivo_seguro.txt'))


if __name__ == "__main__":
    main()
