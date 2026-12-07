import requests
import matplotlib.pyplot as plt 
url = "http://127.0.0.1:5000/students"

response = requests.get(url)

if response.status_code == 200 :
    students = response.json() 
    names = []
    scores = []
    for student in students :
        names.append(student["name"])
        scores.append(student["score"])
    if len(scores) > 0:
        average = sum(scores) /len(scores)
    else:
         average = 0
    print("Student Names:", names)
    print("Student Scores:", scores)
    print("Average Score:", average)
    plt.bar(names, scores)
    plt.xlabel("Student Names")
    plt.ylabel("Scores")
    plt.title("Student Scores")
    plt.show()
    plt.axhline(y=average, label=f"Average: {average:.2f}")
    plt.legend()
    plt.show()
