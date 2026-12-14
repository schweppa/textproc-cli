from typing import Callable, Sequence

def create_replacer(old: str, new: str):
    def replacer(text: str):
        return text.replace(old, new)
    return replacer

def create_prefix_adder(prefix: str):
    def prefix_adder(text: str):
        lines = text.split("\n")
        return "\n".join(prefix + line for line in lines)
    return prefix_adder

def create_word_filter(min_length: int):
    def word_filter(text: str):
        words = text.split()
        kept = [w for w in words if len(w) >= min_length]
        return " ".join(kept)
    return word_filter

def create_pipeline(funcs: Sequence[Callable[[str], str]],):
    funcs_list = list(funcs)
    def pipeline(text: str):
        result = text
        for func in funcs_list:
            result = func(result)
        return result
    return pipeline


