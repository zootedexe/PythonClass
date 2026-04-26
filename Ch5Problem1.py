def calcAvg(scores):
    return sum(scores) / len(scores)
def calcLetter(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"
scores = [float(i) for i in input("Enter 5 grades (comma separated, no spaces): ").split(",")]
avg = calcAvg(scores)
grade = calcLetter(avg)

print(f"scores={scores} | avg={avg:.2f} | grade={grade}")
