def alphabetic_string(string):
    
    result = string.split("-")
    result.sort()
    string_sorted = "-".join(result)

    return string_sorted

    