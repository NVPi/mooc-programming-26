
def longest(strings: list) -> str:
    c = ""
    for s in strings:
        if len(s) > len(c):
            c = s
    return c









if __name__ == "__main__":
    strings = ["hi", "hiya", "hello", "howdydoody", "hi there"]
    print(longest(strings))