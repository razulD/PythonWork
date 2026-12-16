questions = [
    {"q": "Which Linux command lists directory contents?", "options": ["cd", "ls", "pwd"], "correct": 1},
    {"q": "What port does HTTPS use by default?", "options": ["80", "22", "443"], "correct": 2},
    {"q": "Which protocol resolves domain names to IP addresses?", "options": ["DNS", "ARP", "ICMP"], "correct": 0},
    {"q": "What is 2 ** 5 in Python?", "options": ["10", "32", "64"], "correct": 1}
]
answers = [1, 2, 1, 1]

def play(questions, answers):
    score = 0
    for i in range(len(questions)):
        q_data = questions[i]
        ans = answers[i]
        right = q_data["correct"]

        if ans == right:
            score += 1
            print(f"Q{i + 1}: {q_data['q']} -> {q_data['options'][ans]} ✓")
        else:
            print(f"Q{i + 1}: {q_data['q']} -> {q_data['options'][ans]} ✗ (correct: {q_data['options'][right]})")

    pct = int(score / len(questions) * 100)
    if score == len(questions):
        verdict = "Champion!"
    elif pct >= 50:
        verdict = "Not bad"
    else:
        verdict = "Read more books"

    print(f"Result: {score}/{len(questions)} ({pct}%) - {verdict}")

play(questions, answers)
