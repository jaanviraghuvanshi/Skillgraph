
from .models import Skill, LearningTopic, AssessmentQuestion


SKILLS = {
    "Python": {
        "category": "Programming",
        "description": "Python programming fundamentals and application development.",
        "aliases": ["py"],
        "topics": {
            "Python Fundamentals": [
                ("Variables and Data Types", [
                    ("Which data type stores True or False?", ["int", "str", "bool", "list"], "bool", "Boolean values are represented by bool."),
                    ("Which symbol is used for comments in Python?", ["//", "#", "/*", "<!--"], "#", "Python single-line comments start with #.")
                ]),
                ("Control Flow", [
                    ("Which keyword is used for conditional execution?", ["for", "if", "def", "import"], "if", "The if statement checks a condition."),
                    ("Which loop is commonly used to iterate over a sequence?", ["if", "for", "try", "class"], "for", "A for loop iterates over sequences.")
                ]),
                ("Functions", [
                    ("Which keyword defines a function in Python?", ["function", "define", "def", "fun"], "def", "Functions are defined using def."),
                    ("What does return do?", ["Repeats a loop", "Sends a value back", "Imports a module", "Creates a class"], "Sends a value back", "return sends a result back to the caller.")
                ])
            ]
        },
        "initial": [
            ("What is Python?", ["A database", "A programming language", "An operating system", "A browser"], "A programming language"),
            ("Which collection stores key-value pairs?", ["List", "Tuple", "Dictionary", "Set"], "Dictionary")
        ]
    },

    "SQL": {
        "category": "Database",
        "description": "Database querying and relational data management.",
        "aliases": ["structured query language"],
        "topics": {
            "SQL Fundamentals": [
                ("Basic Queries", [
                    ("Which command retrieves data from a table?", ["GET", "SELECT", "FETCH ALL", "OPEN"], "SELECT", "SELECT retrieves records from a table."),
                    ("Which clause filters rows?", ["ORDER BY", "GROUP BY", "WHERE", "JOIN"], "WHERE", "WHERE applies conditions to rows.")
                ]),
                ("Database Operations", [
                    ("Which command adds new records?", ["INSERT", "UPDATE", "DELETE", "ALTER"], "INSERT", "INSERT adds records to a table."),
                    ("Which command modifies existing records?", ["CREATE", "UPDATE", "DROP", "SELECT"], "UPDATE", "UPDATE modifies existing rows.")
                ]),
                ("Joins and Keys", [
                    ("Which key uniquely identifies a row?", ["Foreign key", "Primary key", "Duplicate key", "Index only"], "Primary key", "A primary key uniquely identifies each row."),
                    ("Which JOIN returns matching rows from both tables?", ["INNER JOIN", "CROSS JOIN", "FULL JOIN", "SELF JOIN"], "INNER JOIN", "INNER JOIN returns rows with matching values.")
                ])
            ]
        },
        "initial": [
            ("What does SQL stand for?", ["Structured Query Language", "Simple Question Language", "System Query Logic", "Structured Queue Link"], "Structured Query Language"),
            ("Which database object stores data in rows and columns?", ["Table", "Function", "Trigger", "View only"], "Table")
        ]
    },

    "Django": {
        "category": "Web Development",
        "description": "Python web framework for building database-driven applications.",
        "aliases": ["django framework"],
        "topics": {
            "Django Development": [
                ("Django Basics", [
                    ("Which command starts a Django development server?", ["runserver", "startapp", "migrate", "collectstatic"], "runserver", "The runserver command starts the development server."),
                    ("Which file contains project settings?", ["views.py", "settings.py", "models.py", "forms.py"], "settings.py", "settings.py contains project configuration.")
                ]),
                ("Models and Database", [
                    ("Which Django component defines database structure?", ["Template", "Model", "URL", "Middleware"], "Model", "Models define the database structure."),
                    ("Which command applies database migrations?", ["runserver", "makemigrations", "migrate", "createsuperuser"], "migrate", "migrate applies migrations to the database.")
                ]),
                ("Views and Templates", [
                    ("What is the main role of a Django view?", ["Store images", "Handle requests and return responses", "Create database tables", "Install packages"], "Handle requests and return responses", "Views process requests and return responses."),
                    ("Which language is used for Django templates?", ["Django Template Language", "SQL", "C++", "CSS only"], "Django Template Language", "Django templates use Django Template Language.")
                ])
            ]
        },
        "initial": [
            ("Django is primarily written in which language?", ["Java", "Python", "C#", "Ruby"], "Python"),
            ("Which architecture is commonly associated with Django?", ["MVC only", "MVT", "MVVM", "Microkernel"], "MVT")
        ]
    },

    "Machine Learning": {
        "category": "Artificial Intelligence",
        "description": "Algorithms that learn patterns from data.",
        "aliases": ["ml"],
        "topics": {
            "Machine Learning Fundamentals": [
                ("Learning Types", [
                    ("Which learning type uses labelled data?", ["Unsupervised", "Supervised", "Reinforcement", "Random"], "Supervised", "Supervised learning uses labelled examples."),
                    ("Which learning type discovers patterns without labels?", ["Supervised", "Unsupervised", "Reinforcement", "Transfer only"], "Unsupervised", "Unsupervised learning works with unlabelled data.")
                ]),
                ("Model Evaluation", [
                    ("What is overfitting?", ["Model performs well only on training data", "Model has no parameters", "Data is deleted", "Model cannot train"], "Model performs well only on training data", "Overfitting means poor generalisation to unseen data."),
                    ("Which metric is commonly used for classification accuracy?", ["Mean squared error", "Accuracy", "R-squared", "Variance"], "Accuracy", "Accuracy measures the fraction of correct predictions.")
                ]),
                ("Algorithms", [
                    ("Which algorithm is commonly used for classification?", ["K-Nearest Neighbors", "Linear Regression only", "PCA only", "Apriori only"], "K-Nearest Neighbors", "KNN can be used for classification."),
                    ("Which algorithm predicts continuous values?", ["Linear Regression", "K-Means", "Apriori", "DBSCAN"], "Linear Regression", "Linear regression predicts continuous numerical values.")
                ])
            ]
        },
        "initial": [
            ("What is the main goal of machine learning?", ["Memorise files", "Learn patterns from data", "Design hardware", "Create operating systems"], "Learn patterns from data"),
            ("What is a dataset?", ["A collection of data", "A programming language", "A computer part", "A network cable"], "A collection of data")
        ]
    }
}


def seed():
    created_questions = 0

    for skill_name, data in SKILLS.items():
        skill, _ = Skill.objects.get_or_create(
            name=skill_name,
            defaults={
                "category": data["category"],
                "description": data["description"],
                "aliases": data["aliases"],
                "is_active": True,
            }
        )

        # Create learning topics, subtopics and topic questions
        for topic_name, subtopic_data in data["topics"].items():
            topic, _ = LearningTopic.objects.get_or_create(
                skill=skill,
                title=topic_name,
                parent=None,
                defaults={
                    "description": f"Learn the core concepts of {topic_name}.",
                    "difficulty": "beginner",
                    "is_active": True,
                }
            )

            for subtopic_name, questions in subtopic_data:
                subtopic, _ = LearningTopic.objects.get_or_create(
                    skill=skill,
                    title=subtopic_name,
                    parent=topic,
                    defaults={
                        "description": f"Study {subtopic_name}.",
                        "difficulty": "beginner",
                        "is_active": True,
                    }
                )

                for question, options, answer, explanation in questions:
                    _, created = AssessmentQuestion.objects.get_or_create(
                        skill=skill,
                        topic=subtopic,
                        question_text=question,
                        defaults={
                            "question_type": "mcq",
                            "options": options,
                            "correct_answer": answer,
                            "explanation": explanation,
                            "difficulty": "beginner",
                            "points": 1,
                            "is_active": True,
                        }
                    )
                    created_questions += int(created)

        # Initial skill assessment questions (topic=None)
        for question, options, answer in data["initial"]:
            _, created = AssessmentQuestion.objects.get_or_create(
                skill=skill,
                topic=None,
                question_text=question,
                defaults={
                    "question_type": "mcq",
                    "options": options,
                    "correct_answer": answer,
                    "explanation": "Review this concept to strengthen your skill knowledge.",
                    "difficulty": "beginner",
                    "points": 1,
                    "is_active": True,
                }
            )
            created_questions += int(created)

    print("SkillGraph database seeded successfully!")
    print(f"Skills available: {Skill.objects.count()}")
    print(f"Learning topics and subtopics: {LearningTopic.objects.count()}")
    print(f"Assessment questions: {AssessmentQuestion.objects.count()}")
    print(f"New questions added: {created_questions}")
