"""Core utility functions."""
import re
import unicodedata


def validate_email(email: str) -> bool:
    """Validate an email address format.
    
    Args:
        email: The email address to validate.
        
    Returns:
        True if valid email format, False otherwise.
    """
    if not email or not isinstance(email, str):
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug.
    
    Args:
        text: The text to convert.
        
    Returns:
        A lowercase slug with spaces replaced by hyphens.
    """
    if not text or not isinstance(text, str):
        return ""
    # Normalize unicode characters
    text = unicodedata.normalize('NFKD', text)
    # Remove non-alphanumeric characters except spaces and hyphens
    text = re.sub(r'[^\w\s-]', '', text)
    # Replace spaces with hyphens and convert to lowercase
    text = re.sub(r'[-\s]+', '-', text)
    return text.strip('-').lower()


def truncate(text: str, length: int, suffix: str = "...") -> str:
    """Truncate text to a maximum length.
    
    Args:
        text: The text to truncate.
        length: Maximum length including suffix.
        suffix: The string to append when truncating.
        
    Returns:
        Truncated text with suffix if text exceeds length.
    """
    if not isinstance(text, str):
        return ""
    if length < 0:
        return ""
    if len(suffix) >= length:
        return suffix[:length]
    if len(text) <= length:
        return text
    return text[:length - len(suffix)] + suffix


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word.
    
    Args:
        text: The text to capitalize.
        
    Returns:
        Text with each word capitalized.
    """
    if not text or not isinstance(text, str):
        return ""
    return ' '.join(word.capitalize() for word in text.split())


def remove_duplicates(items: list) -> list:
    """Remove duplicate items while preserving order.
    
    Args:
        items: A list of items (must be hashable).
        
    Returns:
        A new list with duplicates removed.
    """
    if not isinstance(items, list):
        return []
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
