from database import get_db_connection

def user_login():
    user_name = input("Enter Your Username:")
    password = input("Enter Your Password:")

    CHECK_USER = f"SELECT user_name, password from users WHERE user_name = '{user_name}';"

    connection = get_db_connection()
    cursor = connection.cursor()
    result = cursor.execute(CHECK_USER)
    data = result.fetchall()[0]
    if data['password'] == password:
        print("Login success")
    else:
        print("Invalid Credentials")

def create_user_login():
    connection = get_db_connection()
    cursor = connection.cursor()

    user_name = input("Enter Your Username:").lower()
    password = input("Enter Your Password:")

    CHECK_SQL = f"SELECT * FROM users WHERE user_name = '{user_name}';" 
    result = cursor.execute(CHECK_SQL)
    data = result.fetchall()

    if len(data) > 0:
        print("User Already Exists. Cannot create more")
        return


    QUERY = f"""INSERT INTO users(user_name, password) 
    VALUES ('{user_name}', '{password}');"""

    cursor.execute(QUERY)
    print("Welcome to our platform")
    connection.commit()
