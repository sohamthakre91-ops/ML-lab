"""Hinglish coding helper. Offline by default."""
import argparse
import os
import re

EXAMPLES = {
    "reverse": ("Slicing mein -1 step se string ulte order mein milti hai.",
                "def reverse(text):\n    return text[::-1]"),
    "unique": ("Dictionary keys unique hoti hain aur pehla order preserve hota hai. Elements hashable hone chahiye.",
               "def unique(items):\n    return list(dict.fromkeys(items))"),
    "palindrome": ("Case aur punctuation ignore karke dono directions compare karo.",
                   "def palindrome(text):\n    clean = ''.join(c for c in text.casefold() if c.isalnum())\n    return clean == clean[::-1]"),
    "frequency": ("Counter har item kitni baar aaya woh count karta hai.",
                  "from collections import Counter\n\ndef frequency(items):\n    return dict(Counter(items))"),
    "sort": ("sorted ek nayi ascending list deta hai. Original list same rahegi.",
             "def sort_items(items):\n    return sorted(items)"),
}

RULES = {
    "palindrome": r"palindrome|palindrom",
    "frequency": r"frequency|freq|kitni baar|occurrences",
    "unique": r"duplicates?|dupes?|unique|repeat hata",
    "reverse": r"reverse|ulta|ulti|palat",
    "sort": r"sort|ascending|chote se bade",
}


def classify(prompt):
    text = " ".join(re.findall(r"\w+", prompt.casefold()))
    if re.search(r"\b(js|javascript|java|cpp|descending|mat|nahi)\b|c\+\+", prompt.casefold()):
        return None
    hits = [key for key, pattern in RULES.items()
            if re.search(r"\b(?:" + pattern + r")\b", text)]
    return hits[0] if len(hits) == 1 else None


def answer(prompt, online=False):
    if online:
        if not os.getenv("ADAPTION_API_KEY"):
            raise SystemExit("Set ADAPTION_API_KEY locally first.")
        from adaption import Adaption
        result = Adaption().responses.create(
            model="qwen3.5-397b",
            input=("Act as a coding tutor. Explain briefly in Roman Hinglish, "
                   "give runnable code and one test. Ask if unclear.\n" + prompt),
        )
        return result.output_text
    key = classify(prompt)
    if not key:
        return "Ek Python task choose karo: string reverse, unique list, palindrome, frequency ya ascending sort."
    explanation, code = EXAMPLES[key]
    return f"{explanation}\n\n{code}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt")
    parser.add_argument("--online", action="store_true", help="Send prompt to Adaption, may use credits")
    args = parser.parse_args()
    print(answer(args.prompt, args.online))
