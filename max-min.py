print("=====================\nsalendra rakha wijaya\n241080200064\n=====================")
numbers = [13,80,8,59,82,35,40]

max = numbers[0]
min = numbers[0]

for numbers in numbers:
    if numbers > max:
        max = numbers
    if numbers < min:
        min = numbers

print(f"angka terbesar dalam list (numbers) adalah {max}")
print(f"angka terkecil dalam list (numbers) adalah {min}")