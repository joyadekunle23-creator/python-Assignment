cbt = {
    1: {
        "question":  "Which Language is python?",
     "Option": {
          "A.":"High-Level",
          "B.":"Low Level",
          "C.":"Assembly", 
          "D.":"Machine"
    },
         "Answer": "A"
    },
     2: {
        "question": "What is dataset?",
         "Option": {
              "A":"A type of computer",
              "B": "A collection of data",
              "C": "A programming Language", 
              "D":"A Software"
         },
         "Answer": "B"
    },
     3: {
        "question":  "Which keyword is used to stop a loop?",
         "Option": {
              "A":"Stop",
              "B": "Break",
              "C":"End", 
              "D":"Exit"
         },
         "Answer": "B"
    },
     4: {
        "question": "What is Data Science mainly used for?",
         "Option": {
              "A":"Playing games",
              "B": "Drawing pictures",
              "C": "Analyzing data for insights", 
              "D":"Typing document"
         },
         "Answer": "C"
    },
     5: {
        "question":   "What does append method do?",
         "Option": {
              "A":"Remove ",
              "B": "Add",
              "C": "Replace", 
              "D":"Sorts"
         },
         "Answer": "B"
    },
     6: {
        "question": "What symbol is used for comments in python?",
         "Option": {
              "A":"//",
              "B":".",
              "C":"#", 
              "D":"**"
         },
         "Answer": "C"
    },
     7: {
        "question":"Which of the following is a Boolean value?",
         "Option": {
              "A":"'True'",
              "B": "true",
              "C":"True", 
              "D":"TRUE"
         },
         "Answer": "C"
    },
     8: {
        "question": "Which function is used to take input from user in python",
         "Option": {
              "A":"get()",
              "B": "input()",
              "C":"read()", 
              "D":"scan()"
         },
         "Answer": "B"
    }, 
    9: {
        "question": "Which data types stores key-value pairs?",
         "Option": {
                "A":"List",
              "B": "Dictionary",
              "C": "Tuple", 
              "D":"Set"
         },
         "Answer": "B"
    }, 
    10: {
        "question":"What does len() do?",
         "Option": {
              "A":"Adds number",
              "B": "Counts items",
              "C": "Converts to String", 
              "D":"Prints output"
         },
         "Answer": "B"
    },
     11: {
        "question": "Which keyword is used to create a function in python?",
         "Option": {
              "A":"Function",
              "B": "define",
              "C": "def", 
              "D":"fun"
         },
         "Answer": "C"
    },
     12: {
        "question": "Which of these data types cannot be changed after creation?",
         "Option": {
              "A":"List",
              "B": "Dictionary",
              "C": "Tuple", 
              "D":"Set"
         },
         "Answer": "C"
    },
     13: {
        "question":  "What data type is this?'Hello World'",
         "Option": {
              "A":"Integer",
              "B":"Float",
              "C": "String", 
              "D":"Boolean"
         },
         "Answer": "C"
    },
     14: {
        "question":  "Which of the following is a correct variable name in python?",
         "Option": {
              "A":"2name",
              "B": "name_2",
              "C": "name-2", 
              "D":"@name"
         },
         "Answer": "B"
    },
      15: {
        "question":"Machine learning is a part of:?",
         "Option": {
              "A":"Web Design",
              "B":"Data science",
              "C": "Graphics Design", 
              "D":"Networking"
         },
         "Answer": "B"
    }

}
score = 0
for key, value in cbt.items():
    #key and value
    print("Question", key) 
    #value
    print(value["question"])
    for option, text in value["Option"].items():
        print(option, ".", text)
    user_input=(input("Enter the correct answer: ")).upper()
    if user_input== value["Answer"]:
       print("CORRECT!!")
       score+=1
    else:
        print("INCORRECT!!")

print("Score:",score)