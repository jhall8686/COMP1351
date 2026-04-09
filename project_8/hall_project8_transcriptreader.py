def readTranscript()->None:
    while True:
        try:
            fname = input("Please input your first name: ")
            lname = input("Please input your last name: ")
            fileName = f"project_8/transcript_reader_files/{fname.lower()}_{lname.lower()}.txt"
            print(fileName)
            file = open(fileName,mode="r")

        except FileNotFoundError:
            print(f"Transcript file {fileName} not found. ")
        else: 
            break
    while True:
        maj = input("What is the student's major? ").upper()
        if len(maj) == 4:
            break
        else:
            print("Please enter the 4 letter code corresponding to your major.")
    
    credit_hours = 0
    maj_credit_hours = 0
    gpasum = 0
    gpacount = 0
    maj_gpasum = 0
    maj_gpacount = 0
    gradeToGPA = {
        "A+": 4.0,
        "A": 4.0,
        "A-": 3.7,
        "B+": 3.3,
        "B": 3.0,
        "B-": 2.7,
        "C+": 2.3,
        "C": 2.0,
        "C-": 1.7,
        "D+": 1.3,
        "D": 1.0,
        "F": 0.0
    }
    
    for line in file:
        current = line.strip().split(",")
        if current[4] != "F":
            credit_hours += float(current[3])
            if current[0] == maj:
                maj_credit_hours += float(current[3])
        if current[4] != "P" and current[4] != "T":
            gpasum += gradeToGPA[current[4]]
            gpacount += 1
            
            if current[0] == maj:
                maj_gpasum += gradeToGPA[current[4]]
                maj_gpacount += 1
    
    print(f"Name: {fname.lower().capitalize()} {lname.lower().capitalize()}")
    print(f"Major: {maj}")
    print(f"University credit hours: {credit_hours}")
    if gpacount != 0:
        print(f"GPA: {gpasum/gpacount:.3}")
    else:
        print(f"No GPA yet.")
    print(f"Credit hours in major: {maj_credit_hours}")
    if maj_gpacount != 0:
        print(f"GPA in major: {maj_gpasum/maj_gpacount:.3}")
    else:
        print(f"No major GPA yet.")
    file.close()
readTranscript()

