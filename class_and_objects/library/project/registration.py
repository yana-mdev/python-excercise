from project3.user import User
from project3.library import Library

class Registration:
    def __init__(self):
        pass

    def add_user(self, user: User, library: Library):
        for existing_user in library.user_records:
            if existing_user.user_id == user.user_id:
                return f"User with id = {user.user_id} already registered in the library!"
        library.user_records.append(user)


    def remove_user(self, user: User, library: Library):
        for existing_user in library.user_records:
            if existing_user.user_id == user.user_id:
                library.user_records.remove(existing_user)
                return None
        return "We could not find such user to remove!"

    def change_username(self, user_id, new_username, library: Library):
        for user in library.user_records:
            if user.user_id == user_id:
                if user.username == new_username:
                    return "Please check again the provided username - it should be different than the username used so far!"

                old_username = user.username
                user.username = new_username

                if old_username in library.rented_books:
                    library.rented_books[new_username] = library.rented_books.pop(old_username)

                return f"Username successfully changed to: {new_username} for user id: {user_id}"

        return f"There is no user with id = {user_id}!"
