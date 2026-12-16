# 11. text analyzer
def analyze_text(text):
    words = text.lower().split()
    longest = max(words, key=len)
    counts = {}

    for w in words:
        counts[w] = counts.get(w, 0) + 1

    print("Words:", len(words))
    print("Longest word:", longest)
    print("Counts:", counts)

analyze_text("Bu yil qish sovuq keldi lekin bu yil qor kam")
