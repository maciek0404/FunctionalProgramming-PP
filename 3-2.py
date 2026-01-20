text = "I completely agree with you"
spltxt = text.split()

result = map(lambda x: len(x), spltxt)

print(f"Text: {text}")
print(f"No. of letters in words: {list(result)}")