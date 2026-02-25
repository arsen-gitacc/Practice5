import re

pattern1 = r"ab*"
print(bool(re.fullmatch(pattern1, "a")))
print(bool(re.fullmatch(pattern1, "abbb")))

pattern2 = r"ab{2,3}"
print(bool(re.fullmatch(pattern2, "abb")))
print(bool(re.fullmatch(pattern2, "abbb")))
print(bool(re.fullmatch(pattern2, "abbbb")))

pattern3 = r"[a-z]+_[a-z]+"
print(bool(re.search(pattern3, "hello_world")))

pattern4 = r"[A-Z][a-z]"
print(bool(re.search(pattern4, "Hello")))

pattern5 = r"a.b"
print(bool(re.fullmatch(pattern5, "acb")))
print(bool(re.fullmatch(pattern5, "aab")))

text6 = "Hello, world. Python is fun"
result6 = re.sub(r"[ ,\.]", ":", text6)
print(result6)

def snake_to_camel(s):
    return re.sub(r"_([a-z])", lambda m: m.group(1).upper(), s)

print(snake_to_camel("hello_world_python"))

text8 = "HelloWorldPython"
result8 = re.findall(r"[A-Z][^A-Z]*", text8)
print(result8)

text9 = "HelloWorldPython"
result9 = re.sub(r"(?=[A-Z])", " ", text9).strip()
print(result9)

def camel_to_snake(s):
    return re.sub(r"([A-Z])", r"_\1", s).lower().lstrip("_")

print(camel_to_snake("helloWorldPython"))