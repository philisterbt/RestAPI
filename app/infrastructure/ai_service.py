# A simple mock AI service for integration demonstration
import random

def generate_note_summary(content: str) -> str:
    """
    In a real-world scenario, this would call an external API (like OpenAI) 
    or a local ML model to generate a summary or extract sentiment.
    """
    if not content:
        return "No content provided."
    
    words = content.split()
    if len(words) < 5:
        return f"Short note: {' '.join(words)}"
    
    keywords = ["urgent", "important", "todo", "meeting"]
    tags = [kw for kw in keywords if kw in content.lower()]
    
    tag_str = f" [Tags: {', '.join(tags)}]" if tags else ""
    return f"AI Summary: {words[0]} {words[1]}... ({len(words)} words){tag_str}"
