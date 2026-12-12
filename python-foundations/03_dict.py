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

for key, value in developer.items():
    print(key, ":", value)
    if key == "company":
        print("Company is present in the dictionary.")
    else:
        print("Company is not present in the dictionary.")
    if key == "salary":
        print("Salary is present in the dictionary.")
    else:
        print("Salary is not present in the dictionary.")
