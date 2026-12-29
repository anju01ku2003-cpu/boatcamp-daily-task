import random

quiz = {
    "Python": {
        "Basic": [
            ("Who developed Python?", ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Elon Musk"], "A"),
            ("Which function displays output?", ["input()", "print()", "show()", "display()"], "B"),
            ("Which symbol is used for comments?", ["//", "/*", "#", "--"], "C"),
            ("Which keyword defines a function?", ["class", "return", "import", "def"], "D"),
            ("Which data type stores True or False?", ["bool", "int", "str", "float"], "A")
        ],
        "Intermediate": [
            ("Which function returns the length of a list?", ["size()", "len()", "count()", "length()"], "B"),
            ("Which method adds an item to a list?", ["insert()", "push()", "append()", "add()"], "C"),
            ("Which keyword creates a class?", ["object", "struct", "define", "class"], "D"),
            ("Which operator performs floor division?", ["//", "/", "%", "**"], "A"),
            ("Which keyword begins exception handling?", ["catch", "try", "error", "check"], "B")
        ],
        "Advanced": [
            ("Which keyword is used in generators?", ["return", "next", "yield", "generate"], "C"),
            ("Which module supports regular expressions?", ["math", "os", "sys", "re"], "D"),
            ("Which decorator defines a static method?", ["@staticmethod", "@classmethod", "@property", "@abstractmethod"], "A"),
            ("Which method initializes an object?", ["__new__", "__init__", "__str__", "__repr__"], "B"),
            ("Which method returns an iterator?", ["__next__", "__call__", "__iter__", "__len__"], "C")
        ]
    },

    "AI": {
        "Basic": [
            ("What does AI stand for?", ["Artificial Intelligence", "Automatic Internet", "Advanced Input", "Artificial Internet"], "A"),
            ("Which is an example of AI?", ["Keyboard", "Chatbot", "Mouse", "Monitor"], "B"),
            ("Which field processes human language?", ["HTML", "CSS", "NLP", "SQL"], "C"),
            ("Which AI field analyzes images?", ["Networking", "Accounting", "Web Hosting", "Computer Vision"], "D"),
            ("Which language is commonly used in AI?", ["Python", "HTML", "CSS", "XML"], "A")
        ],
        "Intermediate": [
            ("Which algorithm uses heuristics for pathfinding?", ["Bubble Sort", "A*", "Merge Sort", "Selection Sort"], "B"),
            ("Which algorithm explores nodes level by level?", ["DFS", "Minimax", "BFS", "K-means"], "C"),
            ("Which algorithm is used in game-playing AI?", ["KNN", "PCA", "Regression", "Minimax"], "D"),
            ("What does NLP stand for?", ["Natural Language Processing", "Neural Logic Program", "Network Language Protocol", "Natural Learning Process"], "A"),
            ("Which AI system uses IF-THEN rules?", ["Compiler", "Expert System", "Spreadsheet", "Image Editor"], "B")
        ],
        "Advanced": [
            ("Which method optimizes minimax search?", ["Gradient Descent", "Bubble Sort", "Alpha-Beta Pruning", "K-means"], "C"),
            ("Which logic supports degrees of truth?", ["Binary Logic", "Boolean Logic", "Propositional Logic", "Fuzzy Logic"], "D"),
            ("Which algorithm uses simulations in game search?", ["Monte Carlo Tree Search", "Binary Search", "Insertion Sort", "Linear Search"], "A"),
            ("Which model represents sequential decisions?", ["Decision Table", "Markov Decision Process", "HTML DOM", "Binary Heap"], "B"),
            ("Which algorithm uses an admissible heuristic for optimal pathfinding?", ["DFS", "Hill Climbing", "A*", "Random Search"], "C")
        ]
    },

    "ML": {
        "Basic": [
            ("What does ML stand for?", ["Machine Learning", "Machine Language", "Modern Learning", "Manual Learning"], "A"),
            ("Which learning uses labeled data?", ["Unsupervised", "Supervised", "Random", "Manual"], "B"),
            ("Which learning uses unlabeled data?", ["Supervised", "Manual", "Unsupervised", "Rule-Based"], "C"),
            ("Which task predicts continuous values?", ["Classification", "Clustering", "Association", "Regression"], "D"),
            ("Which task predicts categories?", ["Classification", "Regression", "Clustering", "Sorting"], "A")
        ],
        "Intermediate": [
            ("Which algorithm groups similar data points?", ["Linear Regression", "K-means", "Naive Bayes", "Logistic Regression"], "B"),
            ("Which algorithm uses nearest neighbors?", ["PCA", "Apriori", "KNN", "Gradient Boosting"], "C"),
            ("Which metric measures correct predictions out of total predictions?", ["Recall", "Precision", "Loss", "Accuracy"], "D"),
            ("Which technique divides data into training and testing sets?", ["Train-test split", "Normalization", "Encoding", "Clustering"], "A"),
            ("Which algorithm builds a tree of decisions?", ["K-means", "Decision Tree", "PCA", "Linear Regression"], "B")
        ],
        "Advanced": [
            ("Which technique penalizes large model coefficients?", ["Oversampling", "Clustering", "Regularization", "Tokenization"], "C"),
            ("Which method combines many decision trees?", ["KNN", "Linear Regression", "PCA", "Random Forest"], "D"),
            ("Which technique reduces feature dimensions?", ["PCA", "KNN", "SVM", "Naive Bayes"], "A"),
            ("Which technique evaluates a model across multiple folds?", ["Normalization", "Cross-validation", "Encoding", "Tokenization"], "B"),
            ("Which problem occurs when a model memorizes training data?", ["Underflow", "Normalization", "Overfitting", "Clustering"], "C")
        ]
    },

    "DL": {
        "Basic": [
            ("What does DL stand for?", ["Deep Learning", "Data Language", "Digital Learning", "Direct Learning"], "A"),
            ("Which network is used in Deep Learning?", ["Computer Network", "Neural Network", "Social Network", "Mobile Network"], "B"),
            ("Which network is commonly used for images?", ["RNN", "LSTM", "CNN", "MLP"], "C"),
            ("Which network processes sequential data?", ["CNN", "GAN", "MLP", "RNN"], "D"),
            ("Which library is used in Deep Learning?", ["TensorFlow", "HTML", "CSS", "Bootstrap"], "A")
        ],
        "Intermediate": [
            ("What does CNN stand for?", ["Computer Neural Network", "Convolutional Neural Network", "Central Neural Network", "Connected Neural Network"], "B"),
            ("What does RNN stand for?", ["Random Neural Network", "Recursive Node Network", "Recurrent Neural Network", "Regular Neural Network"], "C"),
            ("Which function introduces nonlinearity in a neural network?", ["Loss Function", "Cost Function", "Sorting Function", "Activation Function"], "D"),
            ("Which function measures prediction error?", ["Loss Function", "Input Function", "Print Function", "Search Function"], "A"),
            ("What is one complete pass through the training dataset called?", ["Batch", "Epoch", "Iteration", "Layer"], "B")
        ],
        "Advanced": [
            ("Which algorithm calculates gradients in neural networks?", ["Bubble Sort", "Binary Search", "Backpropagation", "DFS"], "C"),
            ("Which RNN architecture helps address vanishing gradients?", ["CNN", "GAN", "MLP", "LSTM"], "D"),
            ("Which architecture uses self-attention?", ["Transformer", "Decision Tree", "KNN", "Random Forest"], "A"),
            ("Which technique randomly disables neurons during training?", ["Normalization", "Dropout", "Encoding", "Clustering"], "B"),
            ("What does GAN stand for?", ["General Artificial Network", "Global Attention Network", "Generative Adversarial Network", "Gradient Activation Network"], "C")
        ]
    },

    "Data Structures": {
        "Basic": [
            ("Which data structure follows FIFO?", ["Queue", "Stack", "Tree", "Graph"], "A"),
            ("Which data structure follows LIFO?", ["Queue", "Stack", "Array", "Graph"], "B"),
            ("Which structure stores elements using indexes?", ["Graph", "Tree", "Array", "Stack"], "C"),
            ("Which structure contains nodes and edges?", ["Array", "Stack", "Queue", "Graph"], "D"),
            ("Which structure represents hierarchical data?", ["Tree", "Queue", "Stack", "Array"], "A")
        ],
        "Intermediate": [
            ("Which operation inserts an element into a stack?", ["Pop", "Push", "Dequeue", "Peek"], "B"),
            ("Which operation removes an element from a stack?", ["Push", "Enqueue", "Pop", "Insert"], "C"),
            ("Which operation inserts an element into a queue?", ["Pop", "Push", "Peek", "Enqueue"], "D"),
            ("Which operation removes an element from a queue?", ["Dequeue", "Push", "Peek", "Insert"], "A"),
            ("What is the basic element of a linked list?", ["Edge", "Node", "Root", "Index"], "B")
        ],
        "Advanced": [
            ("Which is a self-balancing binary search tree?", ["Binary Heap", "Trie", "AVL Tree", "Graph"], "C"),
            ("Which structure is commonly used for priority queues?", ["Stack", "Array", "Linked List", "Heap"], "D"),
            ("Which algorithm traverses a graph level by level?", ["BFS", "DFS", "Binary Search", "Merge Sort"], "A"),
            ("Which algorithm explores a graph depth first?", ["BFS", "DFS", "KNN", "K-means"], "B"),
            ("Which structure stores key-value pairs using hashing?", ["Stack", "Queue", "Hash Table", "Tree"], "C")
        ]
    }
}

print("========== WELCOME TO QUIZ CHATBOT ==========")

name = input("Enter your name: ")

while True:

    print("\nSelect Topic:")

    topics = list(quiz.keys())

    for i, topic in enumerate(topics, 1):
        print(f"{i}. {topic}")

    try:
        choice = int(input("Enter topic number: "))

        if choice < 1 or choice > len(topics):
            print("Invalid topic!")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    topic = topics[choice - 1]

    print("\nSelect Level:")
    print("1. Basic")
    print("2. Intermediate")
    print("3. Advanced")
    print("4. All Levels (15 Questions)")

    level_choice = input("Enter level number: ")

    levels = ["Basic", "Intermediate", "Advanced"]

    if level_choice in ["1", "2", "3"]:
        level = levels[int(level_choice) - 1]
        questions = quiz[topic][level].copy()

    elif level_choice == "4":
        level = "All Levels"
        questions = []

        for selected_level in levels:
            questions.extend(quiz[topic][selected_level])

    else:
        print("Invalid level!")
        continue

    random.shuffle(questions)

    score = 0

    for i, (question, options, correct) in enumerate(questions, 1):

        print(f"\nQuestion {i}: {question}")

        for j, option in enumerate(options):
            print(f"{chr(65+j)}. {option}")

        while True:
            answer = input("Enter your answer (A/B/C/D): ").strip().upper()

            if answer in ["A", "B", "C", "D"]:
                break

            print("Please enter A, B, C or D.")

        if answer == correct:
            print("Correct Answer!")
            score += 1

        else:
            print("Wrong Answer!")
            print("Correct Answer:", correct)

    total = len(questions)
    percentage = (score / total) * 100

    print("\n========== RESULT ==========")
    print("Name:", name)
    print("Topic:", topic)
    print("Level:", level)
    print("Score:", score, "/", total)
    print("Percentage:", round(percentage, 2), "%")

    if percentage >= 80:
        print("Excellent Performance!")

    elif percentage >= 50:
        print("Good Performance!")

    else:
        print("Keep Practicing!")

    again = input("\nDo you want to play again? (yes/no): ")

    if again.strip().lower() != "yes":
        print("Thank you for playing!")
        break