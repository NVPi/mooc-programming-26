def remove_smallest(numbers):
    s = 0
    n = numbers[s]
    small = 0
    for item in numbers:
        if item < n:
            n = item
    numbers.remove(n)

    
    








if __name__ == "__main__":
    numbers = [1,2]
    remove_smallest(numbers)
    print(numbers)