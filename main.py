def test_login(user, password):
    if user == "admin" and password == "1234":
        print("Success")
    else:
        print("Fail")

test_login("admin", "1234")
test_login("useddr", "0000")
print("usuario 1")
