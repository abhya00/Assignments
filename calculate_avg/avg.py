import requests
import matplotlib.pyplot as plt
url = "https://dummyjson.com/c/d6b9-0fa6-43c9-ac9c"

respones = requests.get(url)

respones.raise_for_status()


data = respones.json()

students = data["students"]

names = []

marks = [] 



for student in students:
    name = student["name"]
    mark = student["score"]

    names.append(name)
    marks.append(mark)

print("Names:",names)
print("Marks:",marks)    

Avg = sum(marks) / len(marks)

print(Avg)


plt.bar(names, marks)

plt.xlabel("Names")
plt.ylabel("Marks")

plt.title("Avg marks")

plt.axhline(y=Avg, linestyle="-", label=f"Average: {Avg}")

plt.legend()

plt.show()