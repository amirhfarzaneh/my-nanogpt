import tiktoken
import random

def visualize_tokens_html(text, encoding_name="gpt2"):
    enc = tiktoken.get_encoding(encoding_name)
    tokens = enc.encode(text)
    token_strings = [enc.decode([t]) for t in tokens]

    html = ""
    for tok in token_strings:
        color = f"#{random.randint(0, 0xFFFFFF):06x}"
        html += f"<span style='background:{color}; padding:4px; margin:2px; border-radius:4px;'>{tok}</span>"

    return html