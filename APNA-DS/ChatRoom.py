class User:
    def __init__(self, username):
        self.username = username

    def send_message(self, chatroom, content):
        message = Message(self, content)
        chatroom.add_message(message)


class Message:
    def __init__(self, sender, content):
        self.sender = sender
        self.content = content

    def display(self):
        print(f"{self.sender.username}: {self.content}")


class ChatRoom:
    def __init__(self, room_name):
        self.room_name = room_name
        self.users = []
        self.messages = []

    def join(self, user):
        if user not in self.users:
            self.users.append(user)
            print(f"{user.username} joined the chatroom.")
        else:
            print("User already exists in the chatroom.")

    def leave(self, user):
        if user in self.users:
            self.users.remove(user)
            print(f"{user.username} left the chatroom.")
        else:
            print("User is not in the chatroom.")

    def add_message(self, message):
        if message.sender in self.users:
            self.messages.append(message)
            message.display()
        else:
            print("Join the chatroom before sending messages.")

    def view_history(self):
        print(f"\nChat History - {self.room_name}")

        for message in self.messages:
            message.display()


# Creating User objects
user1 = User("Alex")
user2 = User("Sam")

# Creating ChatRoom object
room = ChatRoom("Python Developers")

# Joining the chatroom
room.join(user1)
room.join(user2)

# Sending messages
user1.send_message(room, "Hello Sam!")
user2.send_message(room, "Hey Alex!")

# Viewing chat history
room.view_history()

# Leaving the chatroom
room.leave(user1)