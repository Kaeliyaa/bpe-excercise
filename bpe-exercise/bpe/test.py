import tiktoken
from gpt4 import GPT4Tokenizer

text = "<|endoftext|>hello world!!!? (안녕하세요!) lol123 😉"

enc = tiktoken.get_encoding("cl100k_base")
ref_ids = enc.encode(text, allowed_special="all")
ref_text = enc.decode(ref_ids)

tokenizer_gw = GPT4Tokenizer()
ids = tokenizer_gw.encode(text)
text = tokenizer_gw.decode(ids)

print("Match encode:", ref_ids == ids)   # should be True
print("Match decode:", ref_text == text) # should also be True

print("Reference IDs:", ref_ids)
print("My Tokenizer IDs:", ids)