def add(*args):
    total = 0

    for num in args:
        total += num

    print("Sum:", total)

add(10, 20, 30, 40, 50)