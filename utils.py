def slugify(text):
    """
    Convert a string to a URL-friendly slug by lowercasing and replacing spaces with hyphens.
    
    Args:
        text (str): The input string to convert
        
    Returns:
        str: The slugified string
    """
    return text.lower().replace(' ', '-')