# from https://www.py4e.com/html3/15-database

import sqlite3

connection = sqlite3.connect('registration.sqlite')
cursor = connection.cursor()

choice = ""

while choice != "QUIT":

    choice = input("Enter a choice: 1-Faculty, 2-Students, 3-Courses, 4-Sections, 5-Enroll, 6-Transcript (or QUIT): ")

    if choice == "1":
        action = input("Enter 1 for List Faculty, 2 for Add Faculty, 3 for Update Faculty")

        if action == "1":
            cursor.execute('SELECT * FROM Faculty')
            print("id, name, email")
            for row in cursor:
                print(row)
       
        elif action == "2":
            name = input("Enter name")
            email = input("Enter email")
            cursor.execute('INSERT INTO faculty (name, email) VALUES (?, ?)',(name, email))
            connection.commit()
        
        elif action == "3":
            id = int(input("Enter the ID to update"))
            name = input("Enter name")
            email = input("Enter email")
            cursor.execute('update faculty set name = ?, email = ? WHERE id = ?', (name, email, id) )
            connection.commit()

    elif choice == "2":
        action = input("Enter 1 List, 2 Add, 3 Update Student: ")
        if action == "1":
            cursor.execute('SELECT * FROM Student')
            print("id, name, major")
            for row in cursor:
                print(row)

        elif action == "2":
            name = input("Enter name: ")
            major = input("Enter major: ")
            cursor.execute('INSERT INTO Student (Name, Major) VALUES (?, ?)', (name, major))
            connection.commit()

        elif action == "3":
            id = int(input("Enter ID to update: "))
            name = input("Enter name: ")
            major = input("Enter major: ")
            cursor.execute('UPDATE Student SET Name = ?, Major = ? WHERE ID = ?', (name, major, id))
            connection.commit()
   
    elif choice == "3":
        action = input("Enter 1 List, 2 Add, 3 Update Course: ")
        if action == "1":
            cursor.execute('SELECT * FROM Course')
            print("id, department, number, credits, description")
            for row in cursor:
                print(row)

        elif action == "2":
            dept = input("Department: ")
            num = input("Number: ")
            credits = input("Credits: ")
            desc = input("Description: ")
            cursor.execute('INSERT INTO Course (Department, Number, Credits, Description) VALUES (?, ?, ?, ?)',
                (dept, num, credits, desc))
            connection.commit()

        elif action == "3":
            id = int(input("Enter Course ID to update: "))
            dept = input("Department: ")
            num = input("Number: ")
            credits = input("Credits: ")
            desc = input("Description: ")
            cursor.execute('UPDATE Course SET Department=?, Number=?, Credits=?, Description=? WHERE ID=?',
                (dept, num, credits, desc, id))
            connection.commit()
            
    elif choice == "4":
        action = input("Enter 1 List, 2 Add, 3 Update Section: ")
        if action == "1":
            cursor.execute('SELECT * FROM Section')
            print("id, course_id, faculty_id, semester, day, time")
            for row in cursor:
                print(row)

        elif action == "2":
            c_id = input("Course ID: ")
            f_id = input("Faculty ID: ")
            sem = input("Semester: ")
            day = input("Day: ")
            time = input("Time: ")
            cursor.execute('INSERT INTO Section (Course_ID, Faculty_ID, Semester, Day, Time) VALUES (?, ?, ?, ?, ?)', 
                (c_id, f_id, sem, day, time))
            connection.commit()

        elif action == "3":
            id = int(input("Enter Section ID to update: "))
            c_id = input("Course ID: ")
            f_id = input("Faculty ID: ")
            sem = input("Semester: ")
            day = input("Day: ")
            time = input("Time: ")
            cursor.execute('UPDATE Section SET Course_ID=?, Faculty_ID=?, Semester=?, Day=?, Time=? WHERE ID=?',
                (c_id, f_id, sem, day, time, id))
            connection.commit()
    elif choice == "5":
        action = input("Enter 1 List, 2 Add, 3 Update Grade, 4 Delete: ")

        if action == "1":
            cursor.execute('SELECT * FROM Enrollment')
            for row in cursor:
                print(row)

        elif action == "2":
            s_id = input("Student ID: ")
            sec_id = input("Section ID: ")
            grade = input("Grade: ")
            cursor.execute('INSERT INTO Enrollment (Student_ID, Section_ID, Grade) VALUES (?, ?, ?)',
                            (s_id, sec_id, grade))
            connection.commit()

        elif action == "3":
            id = int(input("Enrollment ID: "))
            grade = input("New Grade: ")
            cursor.execute('UPDATE Enrollment SET Grade = ? WHERE ID = ?', (grade, id))
            connection.commit()

        elif action == "4":
            id = int(input("Enrollment ID to delete: "))
            cursor.execute('DELETE FROM Enrollment WHERE ID = ?', (id,))
            connection.commit()

    elif choice == "6":
        student_id = input("Enter Student ID: ")

        query = '''
        SELECT course.Department, Course.Number, course.Credits, Enrollment.Grade 
        FROM Enrollment
        INNER JOIN student ON Student.id = Enrollment.Student_ID
        INNER JOIN section ON Section.ID = Enrollment.Section_ID
        INNER JOIN course ON Course.id = Section.Course_ID
        where Student_ID = ?
        '''
        cursor.execute(query, (student_id,))

        print("\nDepartment | Number | Credits | Grade")
        for row in cursor:
            print(row)

connection.close()