# 8. vocab trainer
words = {"olma": "apple", "kitob": "book", "quyosh": "sun", "daryo": "river"}
answers = {"olma": "apple", "kitob": "notebook", "quyosh": "sun", "daryo": "sea"}

score = 0
for uz, eng in words.items():
    user_ans = answers.get(uz)
    if user_ans == eng:
        score += 1
        print(uz, "->", user_ans, "✓")
    else:
        print(f"{uz} -> {user_ans} ✗ (correct: {eng})")

percent = int(score / len(words) * 100)
print(f"Score: {score}/{len(words)} ({percent}%)")
