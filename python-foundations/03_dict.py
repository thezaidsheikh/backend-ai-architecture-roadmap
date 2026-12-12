developer = {
    "name": "Zaid",
    "experience": 7,
    "skills": ["Node.js", "TypeScript", "Python"],
    "is_learning_ai": True,
}

# print(developer["name"])  # Print the developer's name
# print(developer["skills"][0])  # Print the first skill
# developer["company"] = "SkyRift"  # Add a new key "company"
# developer["experience"] = 8  # Update experience to 8
# salary = developer.get("salary", "Not specified")  # Safely retrieve "salary"
# print(salary)  # Print the salary value
# del developer["is_learning_ai"]  # Remove "is_learning_ai"
# print(developer.keys())  # Print all dictionary keys
# print(developer.values())  # Print all dictionary values

# 1. Iterate over all items
for key, value in developer.items():
    print(key, ":", value)

# 2. Print only keys
for key in developer.keys():
    print(key)

# 3. Print only values
for value in developer.values():
    print(value)

# 4. Check company
if "company" in developer:
    print("Company is present")
else:
    print("Company is not present")

# 5. Check salary
if "salary" in developer:
    print("Salary is present")
else:
    print("Salary is not present")
