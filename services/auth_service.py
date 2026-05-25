from flask import session


class AuthService:

    ADMIN_USERNAME = "admin"
    ADMIN_PASSWORD = "12345"

    @staticmethod
    def login(username, password):

        if (
            username == AuthService.ADMIN_USERNAME and
            password == AuthService.ADMIN_PASSWORD
        ):

            session["admin"] = True

            return True

        return False

    @staticmethod
    def logout():

        session.pop("admin", None)

    @staticmethod
    def is_admin():

        return session.get("admin")