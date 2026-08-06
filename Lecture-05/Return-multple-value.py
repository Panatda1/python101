def calculate_stats(numbers):
    total_sum = sum(numbers)
    average = total_sum / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    return total_sum, average, maximum, minimum
numbers = [5,0,10,150,20,25]
total, avg, max_num, min_num = calculate_stats(numbers)
print(f"total sum: {total}")
print(f"average: {avg}")
print(f"maximum: {max_num}")
print(f"minimum: {min_num}")
