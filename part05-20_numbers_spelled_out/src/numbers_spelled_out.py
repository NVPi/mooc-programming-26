def dict_of_numbers():
    dic = {
    0: "zero",
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten",
    11: "eleven",
    12: "twelve",
    13: "thirteen",
    14: "fourteen",
    15: "fifteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    19: "nineteen",
    20: "twenty",
    30: "thirty",
    40: "forty",
    50: "fifty",
    60: "sixty",
    70: "seventy",
    80: "eighty",
    90: "ninety", }

    print(dic)
    

    for key in range(20,100):
        if key not in dic:
            ten = key // 10 * 10
            one = key % 10
            dic[key] = (dic[ten] + "-" + dic[one])
    return dic




if __name__ == "__main__":
    numbers = dict_of_numbers()
    print(numbers[0])
    print(numbers[11])
    print(numbers[66])

    
            









