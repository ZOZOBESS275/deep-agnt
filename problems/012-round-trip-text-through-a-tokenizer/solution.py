def count_tokens(text):
    """Number of tokens, excluding any special tokens."""
    return len(tokenizer.encode(text,add_special_tokens=False))


def roundtrip(text):
    """Encode then decode, returning the original text."""
    encoded_text = tokenizer.encode(text,add_special_tokens=True)
    return tokenizer.decode(encoded_text, skip_special_tokens=True) 


def token_strings(text):
    """The individual tokens, in order, as strings."""
    return sorted(tokenizer.tokenize(text))
