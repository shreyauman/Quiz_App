import tkinter as tk
from tkinter import messagebox

import questions
import exam_gui
import result

COLOR_HEADER = "#1a3c6e"


root = tk.Tk()


def clear_screen():
    """Remove everything from the window so that a new screen can be built."""
    for widget in root.winfo_children():
        widget.destroy()


def show_start_screen():
    clear_screen()
    root.title("SSC CGL Mock Test")
    root.geometry("760x640")

    # Heading
    top_bar = tk.Frame(root, bg=COLOR_HEADER)
    top_bar.pack(fill="x")
    tk.Label(top_bar, text="SSC CGL Tier 1 - CBT Mock Test", bg=COLOR_HEADER,
             fg="white", font=("Arial", 18, "bold")).pack(pady=15)

    # Instructions
    tk.Label(root, text="Instructions", font=("Arial", 13, "bold")).pack(pady=(15, 5))

    instructions = (
        "1.  The test has " + str(questions.get_total_questions()) + " questions in 4 sections.\n"
        "2.  Total time is " + str(questions.TOTAL_TIME_MINUTES) + " minutes. The timer runs on the top right.\n"
        "3.  Each correct answer gives +" + str(questions.MARKS_CORRECT) + " marks.\n"
        "4.  Each wrong answer cuts " + str(questions.MARKS_NEGATIVE) + " marks (negative marking).\n"
        "5.  Click 'Save & Next' to save your answer. An answer is saved only then.\n"
        "6.  Use 'Mark for Review & Next' for the questions you want to check again.\n"
        "7.  You can move between sections using the tabs or the question palette.\n"
        "8.  Palette colours:\n"
        "        Green = Answered      Red = Not Answered\n"
        "        Grey = Not Visited    Orange = Marked for Review\n"
        "9.  The test is submitted automatically when the time is over."
    )
    tk.Label(root, text=instructions, justify="left", font=("Arial", 11)).pack(padx=30, anchor="w")

    tk.Label(root, text="Enter your name:", font=("Arial", 11, "bold")).pack(pady=(20, 5))
    name_entry = tk.Entry(root, font=("Arial", 12), width=30, justify="center")
    name_entry.pack()
    name_entry.focus()

    agree = tk.IntVar(value=0)
    tk.Checkbutton(root, text="I have read the instructions", variable=agree,
                   font=("Arial", 10)).pack(pady=10)

    def start_clicked(event=None):
        name = name_entry.get().strip()
        if name == "":
            messagebox.showwarning("Name Required", "Please enter your name.")
        elif agree.get() == 0:
            messagebox.showwarning("Instructions", "Please tick the box after reading the instructions.")
        else:
            start_exam(name)

    tk.Button(root, text="Start Test", width=15, bg="#43a047", fg="white",
              font=("Arial", 12, "bold"), command=start_clicked).pack(pady=5)

  
    root.bind("<Return>", start_clicked)


def start_exam(student_name):
    root.unbind("<Return>")
    clear_screen()

    # This small function is called by exam_gui.py when the test ends.
    def exam_finished(question_list, answers, times, total_time):
        show_result(student_name, question_list, answers, times, total_time)

    exam_gui.ExamWindow(root, student_name, exam_finished)


def show_result(student_name, question_list, answers, times, total_time):
    clear_screen()
    result.ResultScreen(root, student_name, question_list, answers, times,
                        total_time, show_start_screen)


if __name__ == "__main__":
    show_start_screen()
    root.mainloop()
