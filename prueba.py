from abc import abstractmethod, ABC


class UserRepository(ABC):
    @abstractmethod

    def save_user(self, user):
        pass

    @abstractmethod
    
    def get_user(self, user_id):
        pass


class ProductRepository(ABC):
    @abstractmethod
    def save_product(self, product):
        pass


    @abstractmethod
    def get_product(self, product_id):
        pass


class RepositoryFactory(ABC):
    @abstractmethod
    def create_user_repository(self) -> UserRepository:
        pass


    def create_product_repository(self) -> ProductRepository:
        pass


class SQLliteUserRepository(UserRepository):
    
    def save_user(self, user):
        print(f"saving {user} in SQL Lite Databases")

    
    def get_user(self, user_id):
        print(f"retrieving {user_id} in SQL Lite Databases")


class SQLLiteProductRepository(ProductRepository):

    def save_product(self, product):
        print(f"Saving {product} in SQL Lite  Databases")

    def get_product(self, product_id):
        print(f"Retreving {product_id} in SQL Lite Databases")


class SQLLiteRepositoryFactory(RepositoryFactory):
    
    def create_user_repository(self) -> ProductRepository:
        return SQLliteUserRepository()
    
    def create_product_repository(self) -> ProductRepository:
        return SQLLiteProductRepository()
    


class MongoDBUserRepository(UserRepository):

    def save_user(self, user):
        print(f"saving {user} in MongoDB Databases")

    def get_user(self, user_id):
        print(f"Retreving {user_id} in MongoDB Databases")

    
