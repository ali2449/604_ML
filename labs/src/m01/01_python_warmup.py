# title: 1. Python warm-up: variables, lists, dictionaries, f-strings
# Python basics you will use in every module.
course = "IAF 604"
students = 28
avg_score = 87.456

print(f"{course} has {students} students; average score {avg_score:.1f}")

# Lists keep order
scores = [92, 78, 85, 99, 64, 88]
print("Highest:", max(scores), "| Lowest:", min(scores), "| Count:", len(scores))
print("Sorted:", sorted(scores))
print("First three:", scores[:3])

# Dictionaries map keys to values
house = {"size_sqft": 1850, "bedrooms": 3, "neighborhood": "Midtown"}
house["price_usd"] = 412_000
for key, value in house.items():
    print(f"  {key:>12}: {value}")

# List comprehension: square only the even numbers
evens_squared = [n ** 2 for n in range(10) if n % 2 == 0]
print("Even squares:", evens_squared)
