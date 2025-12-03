from langchain.memory import ConversationBufferMemory

class LangChainMemory:

    def __init__(self):

        self.memory = ConversationBufferMemory()
        self.store = {}

    def get(self, key, default=None):
        return self.store.get(key, default)

    def set(self, key, value):
        self.store[key] = value

    def update(self, mapping: dict):
        self.store.update(mapping)

    def add_message(self, message: str):
        self.memory.chat_memory.add_user_message(message)

    def get_history(self):
        return self.memory.chat_memory.messages

    def __repr__(self):
        return f"LangChainMemory(store={self.store}, history={self.get_history()})"
