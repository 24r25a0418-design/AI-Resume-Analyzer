def generate_questions(skills):

    question_bank = {

        "Python":[
            "Explain List vs Tuple.",
            "What are Python decorators?",
            "What are lambda functions?",
            "Explain OOP in Python."
        ],

        "SQL":[
            "What is an INNER JOIN?",
            "Difference between DELETE and TRUNCATE?",
            "Explain Primary Key and Foreign Key.",
            "What is Normalization?"
        ],

        "Git":[
            "What is Git?",
            "Difference between Git Fetch and Git Pull?",
            "Explain Git Branching."
        ],

        "HTML":[
            "What is Semantic HTML?",
            "Difference between div and span?"
        ],

        "CSS":[
            "Difference between Flexbox and Grid?",
            "Explain CSS Specificity."
        ],

        "JavaScript":[
            "Difference between let, var and const?",
            "Explain Promises."
        ],

        "Flask":[
            "What is Flask?",
            "Difference between Flask and Django?"
        ],

        "REST API":[
            "What is REST?",
            "Difference between GET and POST?"
        ],

        "Machine Learning":[
            "What is supervised learning?",
            "Difference between classification and regression?"
        ]
    }

    questions = []

    for skill in skills:

        if skill in question_bank:
            questions.extend(question_bank[skill])

    return questions