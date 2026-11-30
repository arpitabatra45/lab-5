try:
    with open("marks.txt", "r") as f:
        marks = []
        for line in f:
            line = line.strip()
            if line == "":
                continue
            marks.append(float(line))

    if len(marks) == 0:
        print("No marks found in file.")
    else:
        average = sum(marks) / len(marks)
        with open("average.txt", "w") as out:
            out.write(f"Average Marks: {average:.2f}")
        print(f"Average Marks: {average:.2f} written to average.txt")

except FileNotFoundError:
    print("Error: marks.txt file not found.")

except ValueError:
    print("Error: File contains invalid (non-numeric) marks.")




    