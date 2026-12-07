import csv
import os
import datetime
import tkinter as tk

import questions

RESULT_FILE = "results.csv"    # every attempt is saved in this file

COLOR_HEADER = "#1a3c6e"
COLOR_GREEN = "#2e7d32"
COLOR_RED = "#c62828"
COLOR_ORANGE = "#ef6c00"


def format_time(seconds):
    """Convert seconds into mm:ss text."""
    minutes, secs = divmod(int(seconds), 60)
    return format(minutes, "02d") + ":" + format(secs, "02d")


def calculate_result(question_list, answers, times):
    """
    Compare the student's answers with the correct answers.
    Returns a dictionary with the total result, section-wise result
    and topic-wise result.
    """
    correct = 0
    wrong = 0
    unattempted = 0

    section_data = {}
    for section in questions.get_sections():
        section_data[section] = {"correct": 0, "wrong": 0, "unattempted": 0,
                                 "score": 0, "time": 0.0}

   
    topic_data = {}

    for i in range(len(question_list)):
        q = question_list[i]
        section = q["section"]
        topic = q["topic"]

        if topic not in topic_data:
            topic_data[topic] = [0, 0]
        topic_data[topic][1] = topic_data[topic][1] + 1

        section_data[section]["time"] = section_data[section]["time"] + times[i]

        if answers[i] is None:
            unattempted = unattempted + 1
            section_data[section]["unattempted"] += 1
        elif answers[i] == q["answer"]:
            correct = correct + 1
            section_data[section]["correct"] += 1
            topic_data[topic][0] = topic_data[topic][0] + 1
        else:
            wrong = wrong + 1
            section_data[section]["wrong"] += 1

    # Marks = correct x 2 minus wrong x 0.5
    score = correct * questions.MARKS_CORRECT - wrong * questions.MARKS_NEGATIVE

    for section in section_data:
        data = section_data[section]
        data["score"] = (data["correct"] * questions.MARKS_CORRECT
                         - data["wrong"] * questions.MARKS_NEGATIVE)

    attempted = correct + wrong
    if attempted > 0:
        accuracy = correct / attempted * 100
    else:
        accuracy = 0

    result = {
        "correct": correct,
        "wrong": wrong,
        "unattempted": unattempted,
        "score": score,
        "max_marks": len(question_list) * questions.MARKS_CORRECT,
        "accuracy": accuracy,
        "section_data": section_data,
        "topic_data": topic_data,
    }
    return result


def get_weak_topics(topic_data):
    """A topic is weak when less than half of its questions are correct."""
    weak = []
    for topic in topic_data:
        correct = topic_data[topic][0]
        total = topic_data[topic][1]
        if correct / total < 0.5:
            weak.append(topic)
    return weak


def get_remark(score, max_marks):
    percent = score / max_marks * 100
    if percent >= 80:
        return "Excellent performance"
    elif percent >= 60:
        return "Good, a little more practice needed"
    elif percent >= 40:
        return "Average, keep practising"
    else:
        return "Needs more practice"



# File part: saving and reading the attempts


def save_result(student_name, result):
    """Add one line for this attempt at the end of results.csv."""
    file_exists = os.path.exists(RESULT_FILE)
    try:
        with open(RESULT_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Date", "Name", "Score", "Correct", "Wrong",
                                 "Not Attempted", "Accuracy"])
            date_text = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            writer.writerow([date_text, student_name, result["score"], result["correct"],
                             result["wrong"], result["unattempted"],
                             round(result["accuracy"], 1)])
    except OSError:
        pass    # if the file cannot be written, the app should not crash


def read_history(student_name):
    """Return the last 5 earlier attempts of this student."""
    history = []
    if not os.path.exists(RESULT_FILE):
        return history
    try:
        with open(RESULT_FILE, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)    # skip the heading line
            for row in reader:
                if len(row) >= 3 and row[1].lower() == student_name.lower():
                    history.append(row)
    except OSError:
        return []
    return history[-5:]



class ResultScreen:
    """Shows the result after the test is submitted."""

    def __init__(self, root, student_name, question_list, answers, times,
                 total_time, on_restart):
        self.root = root
        self.student_name = student_name
        self.question_list = question_list
        self.answers = answers
        self.times = times
        self.total_time = total_time
        self.on_restart = on_restart

        self.result = calculate_result(question_list, answers, times)
        self.weak_topics = get_weak_topics(self.result["topic_data"])

        # Read the old attempts first, then save this attempt
        self.history = read_history(student_name)
        save_result(student_name, self.result)

        self.build_screen()

    def build_screen(self):
        self.root.title("SSC CGL Mock Test - Result")
        self.root.geometry("900x700")

        result = self.result

        # ---- Heading ----
        top_bar = tk.Frame(self.root, bg=COLOR_HEADER)
        top_bar.pack(fill="x")
        tk.Label(top_bar, text="Test Result", bg=COLOR_HEADER, fg="white",
                 font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(self.root, text="Candidate: " + self.student_name
                 + "      Time Taken: " + format_time(self.total_time),
                 font=("Arial", 11)).pack(pady=(10, 0))

        
        score_text = ("Score: " + format(result["score"], ".2f")
                      + " / " + str(result["max_marks"]))
        tk.Label(self.root, text=score_text, font=("Arial", 22, "bold"),
                 fg=COLOR_HEADER).pack(pady=(10, 0))
        tk.Label(self.root, text=get_remark(result["score"], result["max_marks"]),
                 font=("Arial", 11), fg="gray30").pack()

        summary_frame = tk.Frame(self.root)
        summary_frame.pack(pady=15)
        self.make_box(summary_frame, "Correct", str(result["correct"]), COLOR_GREEN)
        self.make_box(summary_frame, "Wrong", str(result["wrong"]), COLOR_RED)
        self.make_box(summary_frame, "Not Attempted", str(result["unattempted"]), COLOR_ORANGE)
        self.make_box(summary_frame, "Accuracy", format(result["accuracy"], ".1f") + "%", COLOR_HEADER)

      
        tk.Label(self.root, text="Section-wise Analysis",
                 font=("Arial", 12, "bold")).pack(pady=(5, 5))
        self.build_section_table()

        tk.Label(self.root, text="Topics to Revise",
                 font=("Arial", 12, "bold")).pack(pady=(15, 3))
        if len(self.weak_topics) == 0:
            weak_text = "No weak topic. Well done!"
        else:
            weak_text = ", ".join(self.weak_topics)
        tk.Label(self.root, text=weak_text, wraplength=800, justify="center",
                 font=("Arial", 10), fg=COLOR_RED).pack()

      
        tk.Label(self.root, text="Your Earlier Attempts",
                 font=("Arial", 12, "bold")).pack(pady=(15, 3))
        if len(self.history) == 0:
            history_text = "This is your first attempt."
        else:
            lines = []
            for row in self.history:
                lines.append(row[0] + "   Score: " + row[2])
            history_text = "\n".join(lines)
        tk.Label(self.root, text=history_text, font=("Arial", 10)).pack()

        button_frame = tk.Frame(self.root)
        button_frame.pack(side="bottom", pady=15)
        tk.Button(button_frame, text="Review Answers", width=16,
                  command=self.show_review).pack(side="left", padx=8)
        tk.Button(button_frame, text="Take Another Test", width=16,
                  command=self.on_restart).pack(side="left", padx=8)
        tk.Button(button_frame, text="Exit", width=10,
                  command=self.root.destroy).pack(side="left", padx=8)

    def make_box(self, parent, title, value, color):
        box = tk.Frame(parent, bg=color, width=150, height=70)
        box.pack(side="left", padx=8)
        box.pack_propagate(False)
        tk.Label(box, text=value, bg=color, fg="white",
                 font=("Arial", 18, "bold")).pack(pady=(8, 0))
        tk.Label(box, text=title, bg=color, fg="white",
                 font=("Arial", 10)).pack()

    def build_section_table(self):
        table = tk.Frame(self.root)
        table.pack()

        headings = ["Section", "Correct", "Wrong", "Not Attempted", "Score", "Time"]
        for col in range(len(headings)):
            tk.Label(table, text=headings[col], font=("Arial", 10, "bold"),
                     bg="#dfe6f0", width=32 if col == 0 else 13,
                     relief="solid", bd=1).grid(row=0, column=col)

        row_number = 1
        for section in questions.get_sections():
            data = self.result["section_data"][section]
            values = [section, data["correct"], data["wrong"], data["unattempted"],
                      format(data["score"], ".1f"), format_time(data["time"])]
            for col in range(len(values)):
                tk.Label(table, text=str(values[col]), font=("Arial", 10),
                         width=32 if col == 0 else 13,
                         relief="solid", bd=1).grid(row=row_number, column=col)
            row_number = row_number + 1


    def show_review(self):
        window = tk.Toplevel(self.root)
        window.title("Review Answers")
        window.geometry("800x600")

        scrollbar = tk.Scrollbar(window)
        scrollbar.pack(side="right", fill="y")

        text = tk.Text(window, wrap="word", font=("Arial", 11),
                       yscrollcommand=scrollbar.set, padx=10, pady=10)
        text.pack(fill="both", expand=True)
        scrollbar.config(command=text.yview)

        # Tags give colours to some parts of the text
        text.tag_config("right", foreground=COLOR_GREEN, font=("Arial", 11, "bold"))
        text.tag_config("wrong", foreground=COLOR_RED, font=("Arial", 11, "bold"))
        text.tag_config("skip", foreground=COLOR_ORANGE, font=("Arial", 11, "bold"))

        letters = ["A", "B", "C", "D"]

        for i in range(len(self.question_list)):
            q = self.question_list[i]
            chosen = self.answers[i]

            if chosen is None:
                verdict = "Not Attempted"
                tag = "skip"
                your_answer = "-"
            elif chosen == q["answer"]:
                verdict = "Correct"
                tag = "right"
                your_answer = letters[chosen] + ". " + q["options"][chosen]
            else:
                verdict = "Wrong"
                tag = "wrong"
                your_answer = letters[chosen] + ". " + q["options"][chosen]

            correct_answer = letters[q["answer"]] + ". " + q["options"][q["answer"]]

            text.insert("end", "Q" + str(i + 1) + ".  [" + q["section"] + "]   ")
            text.insert("end", verdict + "\n", tag)
            text.insert("end", q["question"] + "\n")
            text.insert("end", "Your answer: " + your_answer + "\n")
            text.insert("end", "Correct answer: " + correct_answer + "\n")
            text.insert("end", "Explanation: " + q["explanation"] + "\n")
            text.insert("end", "Time spent: " + str(int(self.times[i])) + " sec\n")
            text.insert("end", "-" * 70 + "\n\n")

        text.config(state="disabled")    # the text can only be read, not edited
