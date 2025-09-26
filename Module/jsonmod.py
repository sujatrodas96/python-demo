import json

data = {
    "name": "Alice",
    "age": 30,
    "city": "New York"

}

# Serialize to JSON string
json_string = json.dumps(data)
print("Serialized JSON string:", json_string)   
# Deserialize back to Python dictionary
data_back = json.loads(json_string)
print("Deserialized Python dictionary:", data_back)
# Output:
# Serialized JSON string: {"name": "Alice", "age": 30, "city": "New York"}
# Deserialized Python dictionary: {'name': 'Alice', 'age': 30, 'city': 'New York'}