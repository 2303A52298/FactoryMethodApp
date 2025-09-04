from abc import ABC, abstractmethod

# Step 1: Base class
class User(ABC):
    @abstractmethod
    def get_role(self):
        pass

# Step 2: Concrete classes
class Customer(User):
    def get_role(self):
        return "I am a Customer. I place orders."

class DeliveryPartner(User):
    def get_role(self):
        return "I am a Delivery Partner. I deliver food."

class Restaurant(User):
    def get_role(self):
        return "I am a Restaurant. I prepare food."

# Step 3: Factory class
class UserFactory:
    @staticmethod
    def create_user(user_type: str) -> User:
        if user_type == "customer":
            return Customer()
        elif user_type == "delivery":
            return DeliveryPartner()
        elif user_type == "restaurant":
            return Restaurant()
        else:
            raise ValueError("Unknown user type")

# Step 4: Client Code
if __name__ == "__main__":
    users = [
        UserFactory.create_user("customer"),
        UserFactory.create_user("delivery"),
        UserFactory.create_user("restaurant"),
    ]

    for user in users:
        print(user.get_role())
