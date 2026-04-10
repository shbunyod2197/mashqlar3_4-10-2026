# 1-m
numbers = [1, 2, 3, 4, 5]
result = ",".join(map(str, numbers))

print(result)

# 2-m
words = ["Python", "", "Django", "", "API"]
result = " ".join(filter(None, words))

print(result)

# 3-m
words = ["python", "backend", "api"]
result = " ".join(word.upper() for word in words)

print(result)

# 4-m
data = {"name": "Ali", "age": 20, "city": "Tashkent"}
result = ",".join(data.keys())

print(result)

# 5-m
params = {"page": 1, "limit": 10}
result = "&".join(f"{k}={v}" for k, v in params.items())

print(result)

# 6-m
words = ["python", "django", "api"]
result = " ".join(f"#{word}" for word in words)

print(result)

# 7-m
words = ["abc", "def", "ghi"]
result = " ".join(word[::-1] for word in words)

print(result)

# 8-m
words = ["hi", "python", "js", "django"]
result = " ".join(word for word in words if len(word) > 3)

print(result)

# 9-m
text = "CODE"
result = ".".join(text)

print(result)

# 10-m
path = ["home", "user", "downloads", "file.txt"]
result = "/".join(path)

print(result)
