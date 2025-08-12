def longest_consecutive_ones(n):
    binary = bin(n)[2:]
    max_count = 0
    count = 0

    for bit in binary:
        if bit == '1':
            count += 1
            if count > max_count:
                max_count = count
        else:
            count = 0

    return max_count

num = int(input("Enter your number: "))
print("Longest consecutive 1’s length :", longest_consecutive_ones(num))
