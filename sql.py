import sqlite3

def create_database():
    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()

    table = '''
    CREATE TABLE IF NOT EXISTS Students(
        name TEXT,
        class TEXT,
        marks INTEGER,
        company TEXT
    )
    '''
    cursor.execute(table)

    students = [
        ("Sijo", "BTech", 75, "JSW"),
        ("Lijo", "MTech", 69, "TCS"),
        ("Rijo", "BSc", 79, "WIPRO"),
        ("Sibin", "MSc", 89, "INFOSYS"),
        ("Dilsha", "MCom", 99, "Cyient")
    ]

    cursor.executemany("INSERT INTO Students VALUES(?,?,?,?)", students)

    connection.commit()
    connection.close()


def read_data():
    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()

    data = cursor.execute("SELECT * FROM Students")
    results = data.fetchall()

    connection.close()
    return results