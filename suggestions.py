def generate_suggestions(missing_skills):

    suggestions = []

    tips = {

        "Python": "Improve your Python programming skills by solving coding problems.",

        "SQL": "Practice SQL queries, JOINs, GROUP BY, and database normalization.",

        "Git": "Learn Git and upload your projects to GitHub.",

        "GitHub": "Maintain an active GitHub profile with your projects.",

        "HTML": "Learn HTML and build simple responsive web pages.",

        "CSS": "Practice CSS Flexbox and Grid layouts.",

        "JavaScript": "Learn JavaScript fundamentals and DOM manipulation.",

        "Flask": "Build a small Flask web application.",

        "REST API": "Understand REST APIs and create one using Flask.",

        "Machine Learning": "Learn Scikit-learn and build beginner ML projects.",

        "Communication": "Practice explaining your projects clearly during interviews.",

        "Problem Solving": "Solve coding questions regularly on LeetCode or HackerRank.",

        "Data Structures": "Practice arrays, linked lists, stacks, queues, trees, and graphs.",

        "OOP": "Understand classes, objects, inheritance, and polymorphism.",

        "Linux": "Learn basic Linux commands and file operations.",

        "Arduino": "Build Arduino-based hardware projects.",

        "ESP32": "Practice IoT projects using ESP32 and sensors."
    }

    for skill in missing_skills:

        if skill in tips:
            suggestions.append(tips[skill])

    return suggestions