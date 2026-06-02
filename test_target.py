# Test File with Flaws
db_password = "SuperSecretPassword123"
user_input = input("Enter ID: ")
query = "SELECT * FROM users WHERE id = " + user_input
eval("print(" + user_input + ")")