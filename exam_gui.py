import time
import tkinter as tk
from tkinter import messagebox

import questions

#colors..
COLOR_HEADER = "#1a3c6e"        # dark blue
COLOR_TAB_BG = "#dfe6f0"        # light blue-grey

COLOR_NOT_VISITED = "#9e9e9e"   # grey
COLOR_NOT_ANSWERED = "#e53935"  # red
COLOR_ANSWERED = "#43a047"      # green
COLOR_MARKED = "#fb8c00"        # orange

STATUS_COLORS = {
    "not_visited": COLOR_NOT_VISITED,
    "not_answered": COLOR_NOT_ANSWERED,
    "answered": COLOR_ANSWERED,
    "marked": COLOR_MARKED,
}

STATUS_NAMES = {
    "answered": "Answered",
    "not_answered": "Not Answered",
    "not_visited": "Not Visited",
    "marked": "Marked for Review",
}


class ExamWindow:
    """Builds the exam screen and handles everything that happens in it."""

    def __init__(self, root, student_name, on_finish):
        self.root = root
        self.student_name = student_name
        self.on_finish = on_finish   

        # Load all questions from questions.py
        self.questions = questions.get_all_questions()
        self.total = len(self.questions)
        self.sections = questions.get_sections()

        # Lists that store the student's progress.
        # Index 0 of each list belongs to question 1, and so on.
        self.answers = [None] * self.total          
        self.status = ["not_visited"] * self.total  
        self.times = [0.0] * self.total             # seconds spent on each question

        
        self.section_start = {}
        for i in range(self.total):
            section = self.questions[i]["section"]
            if section not in self.section_start:
                self.section_start[section] = i

        self.current = 0                            
        self.question_start = time.time()           
        self.start_time = time.time()               
        self.time_left = questions.TOTAL_TIME_MINUTES * 60
        self.timer_job = None
        self.finished = False

        self.choice = tk.IntVar(value=-1)

        self.build_screen()
        self.show_question(0)
        self.update_timer()

  
    def build_screen(self):
        self.root.title("SSC CGL Mock Test")
        self.root.geometry("1050x680")

      
        top_bar = tk.Frame(self.root, bg=COLOR_HEADER)
        top_bar.pack(fill="x")

        tk.Label(top_bar, text="SSC CGL Tier 1 - Mock Test", bg=COLOR_HEADER,
                 fg="white", font=("Arial", 14, "bold")).pack(side="left", padx=10, pady=8)

        self.timer_label = tk.Label(top_bar, text="", bg=COLOR_HEADER,
                                    fg="white", font=("Arial", 14, "bold"))
        self.timer_label.pack(side="right", padx=10)

        tk.Label(top_bar, text="Candidate: " + self.student_name, bg=COLOR_HEADER,
                 fg="white", font=("Arial", 11)).pack(side="right", padx=20)

    # section
        tab_bar = tk.Frame(self.root, bg=COLOR_TAB_BG)
        tab_bar.pack(fill="x")

        self.section_tabs = []
        for section in self.sections:
            tab = tk.Label(tab_bar, text=section, padx=12, pady=6,
                           font=("Arial", 10, "bold"), cursor="hand2")
            tab.pack(side="left", padx=2, pady=2)
            # When a tab is clicked, go to the first question of that section
            tab.bind("<Button-1>", lambda event, s=section: self.go_to_section(s))
            self.section_tabs.append(tab)

       
        body = tk.Frame(self.root)
        body.pack(fill="both", expand=True)

        right_frame = tk.Frame(body, width=300, bg="#f2f2f2")
        right_frame.pack(side="right", fill="y")
        right_frame.pack_propagate(False)

        left_frame = tk.Frame(body)
        left_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)

        self.build_question_area(left_frame)
        self.build_palette_area(right_frame)

    def build_question_area(self, left_frame):
       
        button_frame = tk.Frame(left_frame)
        button_frame.pack(side="bottom", fill="x", pady=10)

        tk.Button(button_frame, text="Previous", width=10,
                  command=self.previous_question).pack(side="left", padx=5)
        tk.Button(button_frame, text="Mark for Review & Next", width=22,
                  bg=COLOR_MARKED, fg="white",
                  command=self.mark_and_next).pack(side="left", padx=5)
        tk.Button(button_frame, text="Clear Response", width=14,
                  command=self.clear_response).pack(side="left", padx=5)
        tk.Button(button_frame, text="Save & Next", width=14,
                  bg=COLOR_ANSWERED, fg="white",
                  command=self.save_and_next).pack(side="right", padx=5)

       
        self.number_label = tk.Label(left_frame, text="", font=("Arial", 12, "bold"),
                                     anchor="w")
        self.number_label.pack(fill="x")

        self.marks_label = tk.Label(left_frame, text="", font=("Arial", 10),
                                    fg="gray30", anchor="w")
        self.marks_label.pack(fill="x", pady=(0, 10))

      
        self.question_label = tk.Label(left_frame, text="", font=("Arial", 13),
                                       wraplength=680, justify="left", anchor="w")
        self.question_label.pack(fill="x", pady=(0, 15))

       
        self.option_buttons = []
        for i in range(4):
            option = tk.Radiobutton(left_frame, text="", variable=self.choice, value=i,
                                    font=("Arial", 12), anchor="w", justify="left",
                                    wraplength=650)
            option.pack(fill="x", pady=4)
            self.option_buttons.append(option)

    def build_palette_area(self, right_frame):
        tk.Label(right_frame, text="Question Palette", bg="#f2f2f2",
                 font=("Arial", 12, "bold")).pack(pady=(10, 5))

       
        grid_frame = tk.Frame(right_frame, bg="#f2f2f2")
        grid_frame.pack()

        self.palette_labels = []
        for i in range(self.total):
            box = tk.Label(grid_frame, text=str(i + 1), width=4, height=2,
                           fg="white", bg=COLOR_NOT_VISITED, cursor="hand2")
            box.grid(row=i // 5, column=i % 5, padx=3, pady=3)
           
            box.bind("<Button-1>", lambda event, n=i: self.show_question(n))
            self.palette_labels.append(box)

        
        legend_frame = tk.Frame(right_frame, bg="#f2f2f2")
        legend_frame.pack(pady=10, anchor="w", padx=15)

        self.legend_labels = {}
        for status in ["answered", "not_answered", "not_visited", "marked"]:
            row = tk.Frame(legend_frame, bg="#f2f2f2")
            row.pack(anchor="w", pady=2)
            tk.Label(row, width=3, bg=STATUS_COLORS[status]).pack(side="left")
            text_label = tk.Label(row, text="", bg="#f2f2f2", font=("Arial", 10))
            text_label.pack(side="left", padx=6)
            self.legend_labels[status] = text_label

        tk.Button(right_frame, text="Submit Test", width=20, bg=COLOR_HEADER,
                  fg="white", font=("Arial", 11, "bold"),
                  command=self.submit_clicked).pack(side="bottom", pady=15)

   
    def add_time_for_current(self):
        """Add the time spent on the current question to its total."""
        spent = time.time() - self.question_start
        self.times[self.current] += spent
        self.question_start = time.time()

    def show_question(self, index):
        
        self.add_time_for_current()

        self.current = index

        
        if self.status[index] == "not_visited":
            self.status[index] = "not_answered"

        q = self.questions[index]

        self.number_label.config(text="Question " + str(index + 1) + " of " + str(self.total)
                                 + "     (" + q["section"] + ")")
        self.marks_label.config(text="Marks: +" + str(questions.MARKS_CORRECT)
                                + "   Negative: -" + str(questions.MARKS_NEGATIVE))
        self.question_label.config(text=q["question"])

        letters = ["A", "B", "C", "D"]
        for i in range(4):
            self.option_buttons[i].config(text=letters[i] + ".  " + q["options"][i])

       
        if self.answers[index] is None:
            self.choice.set(-1)
        else:
            self.choice.set(self.answers[index])

        self.refresh_screen()

    def refresh_screen(self):
        """Update the colours of the palette, the section tabs and the counts."""
        # Palette boxes
        for i in range(self.total):
            box = self.palette_labels[i]
            box.config(bg=STATUS_COLORS[self.status[i]])
            if i == self.current:
                box.config(relief="sunken", bd=4)    
            else:
                box.config(relief="raised", bd=2)

       
        current_section = self.questions[self.current]["section"]
        for i in range(len(self.sections)):
            tab = self.section_tabs[i]
            if self.sections[i] == current_section:
                tab.config(bg=COLOR_HEADER, fg="white")
            else:
                tab.config(bg=COLOR_TAB_BG, fg="black")

       
        for status in self.legend_labels:
            count = self.status.count(status)
            self.legend_labels[status].config(text=STATUS_NAMES[status] + " : " + str(count))

   
    def go_to_section(self, section):
        self.show_question(self.section_start[section])

    def go_next(self):
        if self.current < self.total - 1:
            self.show_question(self.current + 1)
        else:
            self.refresh_screen()    

    def previous_question(self):
        if self.current > 0:
            self.show_question(self.current - 1)

    def save_and_next(self):
        selected = self.choice.get()
        if selected == -1:
            self.answers[self.current] = None
            self.status[self.current] = "not_answered"
        else:
            self.answers[self.current] = selected
            self.status[self.current] = "answered"
        self.go_next()

    def mark_and_next(self):
        
        selected = self.choice.get()
        if selected == -1:
            self.answers[self.current] = None
        else:
            self.answers[self.current] = selected
        self.status[self.current] = "marked"
        self.go_next()

    def clear_response(self):
        self.choice.set(-1)
        self.answers[self.current] = None
        self.status[self.current] = "not_answered"
        self.refresh_screen()


    # Timer
    
    def update_timer(self):
        minutes = self.time_left // 60
        seconds = self.time_left % 60
        self.timer_label.config(text="Time Left: " + format(minutes, "02d") + ":" + format(seconds, "02d"))

        # Last 5 minutes: show the timer in red
        if self.time_left <= 300:
            self.timer_label.config(fg="#ff8a80")

        if self.time_left <= 0:
            messagebox.showinfo("Time Over", "Time is over. Your test will be submitted now.")
            self.finish_exam()
            return

        self.time_left = self.time_left - 1
        # Call this same function again after 1000 milliseconds (1 second)
        self.timer_job = self.root.after(1000, self.update_timer)

   
    def submit_clicked(self):
        answered = self.status.count("answered")
        marked = self.status.count("marked")
        not_answered = self.status.count("not_answered")
        not_visited = self.status.count("not_visited")

        message = ("Answered : " + str(answered) + "\n"
                   + "Marked for Review : " + str(marked) + "\n"
                   + "Not Answered : " + str(not_answered) + "\n"
                   + "Not Visited : " + str(not_visited) + "\n\n"
                   + "Do you want to submit the test?")

        if messagebox.askyesno("Submit Test", message):
            self.finish_exam()

    def finish_exam(self):
        if self.finished:        # make sure the test is submitted only once
            return
        self.finished = True

  
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)

        self.add_time_for_current()
        total_time = time.time() - self.start_time

  
        self.on_finish(self.questions, self.answers, self.times, total_time)
