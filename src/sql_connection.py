import mysql.connector 



def create_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sharma@9850",
        database="hr_analytics_cleaned"
    )

    if connection.is_connected():
        print("MySQL connected successfully!")

    return connection  