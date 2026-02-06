from transformers import AutoTokenizer

text="Welcome to the class"

a=AutoTokenizer.from_pretrained("bert-base-uncased")

b=a.tokenize(text)

c=a.convert_tokens_to_ids(b)

print("tokens ",b)
print("vector",c)