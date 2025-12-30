import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Quiz 
data = {
    "Question": [
        "Python kis type ki language hai?",
        "NumPy ka main use kya hai?",
        "Pandas ka use kisliye hota hai?",
        "Data Science mein sabse important kya hai?"
    ],
    "A": ["Compiled", "Web Design", "Game Development", "Data"],
    "B": ["Interpreted", "Numerical Computing", "Data Analysis", "Design"],
    "C": ["Machine Code", "AI only", "Image Editing", "Animation"],
    "Correct": ["B", "B", "B", "A"]
}

df = pd.DataFrame(data)

score = 0
answers = []

print("Quiz")

for i in range(len(df)):
    print(f"Q{i+1}. {df.loc[i, 'Question']}")
    print("A.", df.loc[i, 'A'])
    print("B.", df.loc[i, 'B'])
    print("C.", df.loc[i, 'C'])

    user_ans = input("Your Answer (A/B/C): ").upper()
    answers.append(user_ans)

    if user_ans == df.loc[i, "Correct"]:
        score += 1

# NumPy 
total = len(df)
wrong = total - score
percentage = np.round((score / total) * 100, 2)

print("Results")
print("Correct:", score)
print("Wrong:", wrong)
print("Percentage:", percentage, "%")

# Mat visual
labels = ['Correct', 'Wrong']
values = [score, wrong]

plt.figure()
plt.bar(labels, values)
plt.title("Quiz Performance")
plt.xlabel("Answer Type")
plt.ylabel("Number of Questions")
plt.show()


print("\nThank you for participating in the quiz!")
print("Your Answers:", answers)
print("Correct Answers:", df["Correct"].tolist())
print("Your Score:", score, "/", total, f"({percentage}%)")