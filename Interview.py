import mysql.connector

connection = None

class FetchRecords:
    def __init__(self):
        self.cursor = None
        self.connect()

    def connect(self):
        connection = mysql.connector.connect(
            user='username', password='password',
            host='localhost', database='mydb'
        )
        self.cursor = connection.cursor()

    def get_record(self, id, timeout=None):
        query = "SELECT * FROM users where id = '" + id + "'"
        self.cursor.execute(query)
        for row in self.cursor:
            return row

# assume this method is called approximately once per second by other code elsewhere in the program
def print_record(id):
    fetch_records = FetchRecords()

    record = fetch_records.get_record("4e9c477d-f9d3-412b-babd-29ab8972d6c5", timeout=5)
    print(f"ID: {record[0]}, Name: {record[1]}, Email: {record[2]}")
