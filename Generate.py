import itertools
import time

def all_case_combinations(word):
    """Generate all capitalization combinations for a single word."""
    return map("".join, itertools.product(*[(c.lower(), c.upper()) for c in word]))

def generate_combinations(words, separators=["", "_", "-", " "]):
    """Generate all possible permutations with capitalization and separators."""
    all_variations = []
    
    # For every possible permutation of the given words
    for perm in itertools.permutations(words, len(words)):
        # Generate capitalization variations for each word in the permutation
        case_lists = [list(all_case_combinations(w)) for w in perm]
        
        # Cartesian product for capitalization
        for combo in itertools.product(*case_lists):
            # Now add separator variations
            for sep_combo in itertools.product(separators, repeat=len(combo)-1):
                combined = "".join(word + (sep_combo[i] if i < len(sep_combo) else "")
                                   for i, word in enumerate(combo))
                all_variations.append(combined)
    
    return all_variations


if __name__ == "__main__":
    # Example input: words and numbers
    words = input("Enter words/numbers separated by space: ").split()
    
    results = generate_combinations(words)
    
    print(f"\nGenerated {len(results)} combinations.")
    
    # Create unique filename with timestamp
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f"combinations_{timestamp}.txt"
    
    with open(filename, "w", encoding="utf-8") as f:
        for r in results:
            f.write(r + "\n")
    
    print(f"✅ All combinations saved to {filename}")
