MARKS_CORRECT = 2         
MARKS_NEGATIVE = 0.5       
TOTAL_TIME_MINUTES = 30    



SECTIONS = [
    "General Intelligence and Reasoning",
    "General Awareness",
    "Quantitative Aptitude",
    "English Comprehension",
]

QUESTION_BANK = {

    
    "General Intelligence and Reasoning": [
        {
            "question": "Find the next number in the series: 2, 6, 12, 20, 30, ?",
            "options": ["40", "42", "44", "46"],
            "answer": 1,
            "topic": "Number Series",
            "explanation": "Differences are 4, 6, 8, 10, so next difference is 12. 30 + 12 = 42.",
        },
        {
            "question": "Book : Reading :: Fork : ?",
            "options": ["Cooking", "Writing", "Eating", "Drinking"],
            "answer": 2,
            "topic": "Analogy",
            "explanation": "A book is used for reading, in the same way a fork is used for eating.",
        },
        {
            "question": "If CAT is coded as DBU, then how will DOG be coded?",
            "options": ["FQI", "EPH", "CNF", "EPG"],
            "answer": 1,
            "topic": "Coding-Decoding",
            "explanation": "Each letter moves one step forward: D to E, O to P, G to H.",
        },
        {
            "question": "Find the odd one out.",
            "options": ["Apple", "Mango", "Banana", "Potato"],
            "answer": 3,
            "topic": "Odd One Out",
            "explanation": "Apple, Mango and Banana are fruits. Potato is a vegetable.",
        },
        {
            "question": "Pointing to a man, a woman said, \"His mother is the only daughter of my mother.\" How is the woman related to the man?",
            "options": ["Sister", "Mother", "Aunt", "Grandmother"],
            "answer": 1,
            "topic": "Blood Relation",
            "explanation": "The only daughter of the woman's mother is the woman herself. So she is the man's mother.",
        },
        {
            "question": "A man walks 5 km north, turns right and walks 3 km, then turns right again and walks 5 km. How far is he from the starting point?",
            "options": ["5 km", "8 km", "3 km", "13 km"],
            "answer": 2,
            "topic": "Direction Sense",
            "explanation": "The north and south distances cancel each other. Only 3 km east remains.",
        },
        {
            "question": "In a row of 30 students, Ravi's rank from the left is 12. What is his rank from the right?",
            "options": ["17", "18", "19", "20"],
            "answer": 2,
            "topic": "Ranking",
            "explanation": "Rank from right = Total - Rank from left + 1 = 30 - 12 + 1 = 19.",
        },
        {
            "question": "If today is Monday, what day will it be after 10 days?",
            "options": ["Wednesday", "Thursday", "Friday", "Tuesday"],
            "answer": 1,
            "topic": "Calendar",
            "explanation": "10 divided by 7 leaves remainder 3. Monday + 3 days = Thursday.",
        },
        {
            "question": "What is the angle between the hour hand and the minute hand at 3:00 o'clock?",
            "options": ["60 degrees", "90 degrees", "120 degrees", "180 degrees"],
            "answer": 1,
            "topic": "Clock",
            "explanation": "At 3:00 the minute hand is at 12 and the hour hand is at 3. That is 3 x 30 = 90 degrees.",
        },
        {
            "question": "Find the next letter in the series: A, C, F, J, ?",
            "options": ["N", "P", "O", "Q"],
            "answer": 2,
            "topic": "Alphabet Series",
            "explanation": "Letter positions are 1, 3, 6, 10. The gaps are 2, 3, 4, so next gap is 5. Position 15 is O.",
        },
    ],

    "General Awareness": [
        {
            "question": "What is the capital city of Australia?",
            "options": ["Sydney", "Melbourne", "Canberra", "Perth"],
            "answer": 2,
            "topic": "Geography",
            "explanation": "Canberra is the capital of Australia. Sydney is only the largest city.",
        },
        {
            "question": "Who is known as the Father of the Indian Constitution?",
            "options": ["Mahatma Gandhi", "Dr. B. R. Ambedkar", "Jawaharlal Nehru", "Sardar Patel"],
            "answer": 1,
            "topic": "Polity",
            "explanation": "Dr. B. R. Ambedkar was the Chairman of the Drafting Committee of the Constitution.",
        },
        {
            "question": "Which gas is present in the largest amount in the Earth's atmosphere?",
            "options": ["Oxygen", "Nitrogen", "Carbon dioxide", "Argon"],
            "answer": 1,
            "topic": "Science",
            "explanation": "Nitrogen makes up about 78 percent of air.",
        },
        {
            "question": "The Right to Life and Personal Liberty is given under which Article of the Indian Constitution?",
            "options": ["Article 14", "Article 19", "Article 21", "Article 32"],
            "answer": 2,
            "topic": "Polity",
            "explanation": "Article 21 protects the right to life and personal liberty.",
        },
        {
            "question": "Which is the largest planet of our Solar System?",
            "options": ["Saturn", "Jupiter", "Neptune", "Earth"],
            "answer": 1,
            "topic": "Science",
            "explanation": "Jupiter is the largest planet in the Solar System.",
        },
        {
            "question": "Who was the first President of India?",
            "options": ["Dr. Rajendra Prasad", "Dr. S. Radhakrishnan", "Jawaharlal Nehru", "Dr. Zakir Husain"],
            "answer": 0,
            "topic": "History",
            "explanation": "Dr. Rajendra Prasad became the first President of India in 1950.",
        },
        {
            "question": "What is the SI unit of force?",
            "options": ["Joule", "Watt", "Newton", "Pascal"],
            "answer": 2,
            "topic": "Science",
            "explanation": "Force is measured in Newton. Joule is for energy, Watt for power, Pascal for pressure.",
        },
        {
            "question": "Which vitamin is produced in our body when the skin is exposed to sunlight?",
            "options": ["Vitamin A", "Vitamin C", "Vitamin D", "Vitamin K"],
            "answer": 2,
            "topic": "Science",
            "explanation": "Sunlight helps the skin make Vitamin D.",
        },
        {
            "question": "Where is the headquarters of the Reserve Bank of India (RBI) located?",
            "options": ["New Delhi", "Mumbai", "Kolkata", "Chennai"],
            "answer": 1,
            "topic": "Economy",
            "explanation": "The RBI headquarters is in Mumbai.",
        },
        {
            "question": "In which year was the Battle of Plassey fought?",
            "options": ["1757", "1857", "1764", "1699"],
            "answer": 0,
            "topic": "History",
            "explanation": "The Battle of Plassey was fought in 1757 between the British East India Company and Siraj-ud-Daulah.",
        },
    ],


    "Quantitative Aptitude": [
        {
            "question": "What is 15% of 200?",
            "options": ["20", "25", "30", "35"],
            "answer": 2,
            "topic": "Percentage",
            "explanation": "15/100 x 200 = 30.",
        },
        {
            "question": "What is the average of 10, 20, 30, 40 and 50?",
            "options": ["25", "30", "35", "40"],
            "answer": 1,
            "topic": "Average",
            "explanation": "Sum = 150. Average = 150 / 5 = 30.",
        },
        {
            "question": "What is the simple interest on Rs. 1000 at 5% per year for 2 years?",
            "options": ["Rs. 50", "Rs. 100", "Rs. 150", "Rs. 200"],
            "answer": 1,
            "topic": "Simple Interest",
            "explanation": "SI = (P x R x T) / 100 = (1000 x 5 x 2) / 100 = 100.",
        },
        {
            "question": "A train runs at 60 km/h. How far will it go in 2.5 hours?",
            "options": ["120 km", "140 km", "150 km", "160 km"],
            "answer": 2,
            "topic": "Speed and Distance",
            "explanation": "Distance = Speed x Time = 60 x 2.5 = 150 km.",
        },
        {
            "question": "If A : B = 2 : 3 and B : C = 3 : 4, then A : C is?",
            "options": ["1 : 2", "2 : 3", "3 : 4", "1 : 3"],
            "answer": 0,
            "topic": "Ratio",
            "explanation": "B is common (3), so A : C = 2 : 4 = 1 : 2.",
        },
        {
            "question": "An article is bought for Rs. 400 and sold for Rs. 500. What is the profit percent?",
            "options": ["20%", "25%", "30%", "15%"],
            "answer": 1,
            "topic": "Profit and Loss",
            "explanation": "Profit = 100. Profit % = (100 / 400) x 100 = 25%.",
        },
        {
            "question": "What is the LCM of 12 and 18?",
            "options": ["6", "18", "36", "72"],
            "answer": 2,
            "topic": "LCM and HCF",
            "explanation": "12 = 2 x 2 x 3 and 18 = 2 x 3 x 3. LCM = 2 x 2 x 3 x 3 = 36.",
        },
        {
            "question": "What is the area of a circle of radius 7 cm? (Take pi = 22/7)",
            "options": ["44 sq cm", "154 sq cm", "132 sq cm", "176 sq cm"],
            "answer": 1,
            "topic": "Mensuration",
            "explanation": "Area = pi x r x r = (22/7) x 7 x 7 = 154.",
        },
        {
            "question": "If 3x + 5 = 20, what is the value of x?",
            "options": ["3", "4", "5", "6"],
            "answer": 2,
            "topic": "Algebra",
            "explanation": "3x = 20 - 5 = 15, so x = 5.",
        },
        {
            "question": "A can finish a work in 10 days and B can finish it in 15 days. In how many days will they finish it together?",
            "options": ["5 days", "6 days", "7 days", "8 days"],
            "answer": 1,
            "topic": "Time and Work",
            "explanation": "One day work = 1/10 + 1/15 = 1/6. So they take 6 days.",
        },
    ],

   
    "English Comprehension": [
        {
            "question": "Choose the word which is closest in meaning to RAPID.",
            "options": ["Slow", "Weak", "Late", "Quick"],
            "answer": 3,
            "topic": "Synonyms",
            "explanation": "Rapid means fast, so Quick is the closest word.",
        },
        {
            "question": "Choose the word which is opposite in meaning to ANCIENT.",
            "options": ["Old", "Modern", "Historic", "Past"],
            "answer": 1,
            "topic": "Antonyms",
            "explanation": "Ancient means very old. Its opposite is Modern.",
        },
        {
            "question": "Fill in the blank: She ______ to school every day.",
            "options": ["go", "going", "goes", "gone"],
            "answer": 2,
            "topic": "Fill in the Blanks",
            "explanation": "The subject 'She' is singular and the sentence is in present tense, so we use 'goes'.",
        },
        {
            "question": "Choose one word for: A person who loves books.",
            "options": ["Bibliophile", "Philanthropist", "Misanthrope", "Optimist"],
            "answer": 0,
            "topic": "One Word Substitution",
            "explanation": "A Bibliophile is a lover of books.",
        },
        {
            "question": "What is the meaning of the idiom \"A piece of cake\"?",
            "options": ["A very easy task", "A type of food", "A difficult problem", "A small piece"],
            "answer": 0,
            "topic": "Idioms",
            "explanation": "The idiom 'a piece of cake' means something that is very easy to do.",
        },
        {
            "question": "Choose the correctly spelt word.",
            "options": ["Acommodation", "Accomodation", "Accommodation", "Acomodation"],
            "answer": 2,
            "topic": "Spelling",
            "explanation": "The correct spelling has double 'c' and double 'm': Accommodation.",
        },
        {
            "question": "Choose the grammatically correct sentence.",
            "options": ["He don't like tea", "He doesn't like tea", "He not like tea", "He didn't likes tea"],
            "answer": 1,
            "topic": "Grammar",
            "explanation": "With a singular subject 'He' in present tense, we use 'doesn't' with the base verb 'like'.",
        },
        {
            "question": "Change to passive voice: \"She writes a letter.\"",
            "options": [
                "A letter is written by her",
                "A letter was written by her",
                "A letter is being written by her",
                "A letter has been written by her",
            ],
            "answer": 0,
            "topic": "Voice",
            "explanation": "Simple present active becomes 'is/are + past participle' in passive voice.",
        },
        {
            "question": "Fill in the blank: He is good ______ mathematics.",
            "options": ["in", "on", "at", "with"],
            "answer": 2,
            "topic": "Prepositions",
            "explanation": "The correct phrase is 'good at' a subject.",
        },
        {
            "question": "Choose the word which is opposite in meaning to GENEROUS.",
            "options": ["Kind", "Rich", "Brave", "Selfish"],
            "answer": 3,
            "topic": "Antonyms",
            "explanation": "Generous means giving freely. The opposite is Selfish.",
        },
    ],
}



def get_sections():
    """Return the list of section names."""
    return SECTIONS


def get_section_questions(section_name):
    """Return the list of questions of one section."""
    return QUESTION_BANK[section_name]


def get_all_questions():
    """
    Return one single list that has all the questions in order
    (section 1 first, then section 2, and so on).
    Each question also gets two extra keys:
      section : name of the section it belongs to
      number  : question number in the full test (starts from 1)
    """
    all_questions = []
    number = 1
    for section_name in SECTIONS:
        for q in QUESTION_BANK[section_name]:
            item = dict(q)              # make a copy so the original is not changed
            item["section"] = section_name
            item["number"] = number
            all_questions.append(item)
            number = number + 1
    return all_questions


def get_total_questions():
    """Return the total number of questions in the test."""
    return len(get_all_questions())


def get_maximum_marks():
    """Return the maximum marks possible in the test."""
    return get_total_questions() * MARKS_CORRECT



if __name__ == "__main__":
    print("Question bank check")
    print("-------------------")
    for section_name in SECTIONS:
        count = len(get_section_questions(section_name))
        print(section_name, ":", count, "questions")
    print("Total questions :", get_total_questions())
    print("Maximum marks   :", get_maximum_marks())
