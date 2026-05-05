class ChatBot:
    def __init__(self):
        self.greetings = ["salom", "hello", "hi"]
        self.farewells = ["xayr", "bye", "_exit"]
        self.intents = {
            "salom": "salom, bugun qanday kun?",
            "hello": "salom, bugun qanday kun?",
            "hi": "salom, bugun qanday kun?",
            "xayr": "xayr, yaxshi kun tilayman",
            "bye": "xayr, yaxshi kun tilayman",
            "_exit": "dasturdan chiqildi",
        }

    def get_response(self, user_input):
        for intent in self.intents:
            if intent in user_input.lower():
                return self.intents[intent]
        return "siz nima deb aytayapsiz?"

    def run(self):
        while True:
            user_input = input("siz: ")
            if "xayr" in user_input.lower() or "_exit" in user_input.lower() or "bye" in user_input.lower():
                print("bot: ", self.get_response(user_input))
                break
            else:
                print("bot: ", self.get_response(user_input))

class UserManager:
    def __init__(self):
        self.users = {}

    def add_user(self, name, password):
        self.users[name] = password

    def check_user(self, name, password):
        if name in self.users:
            return self.users[name] == password
        return False

class ChatSystem:
    def __init__(self):
        self.bot = ChatBot()
        self.user_manager = UserManager()

    def run(self):
        print("1. Ro'yxatdan o'tish")
        print("2. Kirish")
        choice = input("siz: ")
        if choice == "1":
            name = input("ismingiz: ")
            password = input("parolingiz: ")
            self.user_manager.add_user(name, password)
            print(" Ro'yxatdan muvaffaqiyatli o'tildi!")
            self.bot.run()
        elif choice == "2":
            name = input("ismingiz: ")
            password = input("parolingiz: ")
            if self.user_manager.check_user(name, password):
                print("Kirish muvaffaqiyatli!")
                self.bot.run()
            else:
                print("Noto'g'ri ism yoki parol!")
        else:
            print("Noto'g'ri tanlov!")

if __name__ == "__main__":
    chat_system = ChatSystem()
    chat_system.run()