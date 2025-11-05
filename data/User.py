class User:
    def __init__ (self, userNumber, lastName, firstName, email, passwordHash, privilegeLevel = 0):
        self.userNumber = userNumber
        self.lastName = lastName
        self.firstName = firstName
        self.email = email
        self.passwordHash = passwordHash
        self.privilegeLevel = privilegeLevel

    def __str__ (self):
        return f"User: {self.userNumber}, {self.lastName}, {self.firstName}\n{self.email}\nPrivilege Level: {self.privilegeLevel})"

    def toDict (self):
        return {
            "userNumber": self.userNumber,
            "lastName": self.lastName,
            "firstName": self.firstName,
            "email": self.email,
            "passwordHash": self.passwordHash,
            "privilegeLevel": self.privilegeLevel
        }
    
    def fromDict (data):
        return User(
            data["userNumber"],
            data["lastName"],
            data["firstName"],
            data["email"],
            data["passwordHash"],
            data.get("privilegeLevel", 0)
        )