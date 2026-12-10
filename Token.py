import tiktoken


encoding = tiktoken.get_encoding("o200k_base")

text = "Hello this is arjun, How are you? is it all ok."

tokens = encoding.encode(text)

print("Tokens: ",tokens)

print("total count: ",len(tokens))

result = encoding.decode(tokens)

print("Result text: ",result)