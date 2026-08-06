def convert_string(string):
    result = ""

    for character in reversed(string):
        result = result + character

    return result


if __name__ == "__main__":
    string = input("Ingrese palabra: ")
    print(convert_string(string))