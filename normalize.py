import re

def normalize(text):
    """
    Normalize text for ASR evaluation.
    - Lowercase
    - Remove punctuation
    - Collapse multiple spaces
    - Strip whitespace
    """
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)  # Remove punctuation
    text = re.sub(r"\s+", " ", text)     # Collapse spaces
    return text.strip()

# Future enhancements could include:
# - Number expansion: "10" -> "ten"
# - Legal term standardization
# - Speaker label removal
