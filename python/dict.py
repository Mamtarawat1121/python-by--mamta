dict1 = {
    "Python": 80,
    "Java": 70,
    "C++": 60
}

dict2 = {
    "Python": 90,
    "Java": 85,
    "HTML": 75
}

result = dict1.copy()

for key, value in dict2.items():

    if key in result:
        result[key] += value
    else:
        result[key] = value

print("Merged Dictionary:", result)