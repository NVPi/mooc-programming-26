def invert(dictionary: dict):
    inverted = {}

    for key in dictionary:
        inverted[dictionary[key]] = key

    for key in list(dictionary):
        del dictionary[key]

    for key in inverted:
        dictionary[key] = inverted[key]