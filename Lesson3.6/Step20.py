class UserMail:
    def __init__(self, login, email):
        self.login = login
        self.email = email

    def get_email(self):
        return self.__email

    def set_email(self, new_email):
        index_at = 0
        domain_part = 0

        if not isinstance(new_email, str):
            raise ValueError(f'ErrorMail:{new_email}')

        if new_email.count("@") == 1 and new_email.count(".") == 1:
            for i in range(len(new_email) - 1):
                if new_email[i] == "@":
                    index_at = i
                elif new_email[i] == ".":
                    domain_part = i
        if domain_part > index_at:
            self.__email = new_email

        else:
            raise ValueError(f'ErrorMail:{new_email}')

    email = property(fget=get_email, fset=set_email)
