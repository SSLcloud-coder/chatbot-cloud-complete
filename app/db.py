import pyodbc

server = "chatbot-sql-server-8391.database.windows.net"
database = "chatbotdb"
username = "azureuser"
password = "YourPassword123"
driver = "{ODBC Driver 17 for SQL Server}"

connection_string = f"""
DRIVER={driver};
SERVER={server};
DATABASE={database};
UID={username};
PWD={password}
"""

def save_chat(question, answer):

    try:

        conn = pyodbc.connect(connection_string)

        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO chat_history (question, answer) VALUES (?, ?)",
            question,
            answer
        )

        conn.commit()

        cursor.close()
        conn.close()

    except Exception as e:
        print("DB Error:", e)