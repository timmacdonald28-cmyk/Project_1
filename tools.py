from agents import function_tool


@function_tool
def calculator(expression: str) -> str:
    """Evaluate a basic math expression like 24*17 or (60/45)*60."""
    allowed = "0123456789+-*/(). %"
    if any(ch not in allowed for ch in expression):
        return "Error: only basic arithmetic characters are allowed."

    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"


@function_tool
def translator(text: str, target_language: str) -> str:
    """Translate short phrases into Spanish, French, or Hindi."""
    text_clean = text.strip().lower()
    lang = target_language.strip().lower()

    small_dict = {
        ("hello", "spanish"): "hola",
        ("hello", "french"): "bonjour",
        ("hello", "hindi"): "namaste",
        ("thank you", "spanish"): "gracias",
        ("thank you", "french"): "merci",
        ("thank you", "hindi"): "dhanyavaad",
        ("good morning", "spanish"): "buenos días",
        ("good morning", "french"): "bonjour",
        ("good morning", "hindi"): "suprabhat",
    }

    if (text_clean, lang) in small_dict:
        return small_dict[(text_clean, lang)]

    return f"Translation fallback: '{text}' in {target_language}"