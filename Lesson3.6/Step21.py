class UserMail:
    instances = []

    def __init__(self, login, email):
        self.login = login
        self.email = email
        UserMail.instances.append(self)

    def get_login(self):
        return self.__login

    def set_login(self, new_login):
        if not isinstance(new_login, str):
            raise TypeError(f"{new_login} не является строкой")

        for obj in UserMail.instances:
            current_obj_login = obj._UserMail__login if hasattr(obj, '_UserMail__login') else None
            if current_obj_login == new_login:
                raise ValueError(f"Логин {new_login} уже имеется в системе")
        self.__login = new_login

    login = property(fget=get_login, fset=set_login)
