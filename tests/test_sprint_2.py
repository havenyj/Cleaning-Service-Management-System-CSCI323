import pytest
from controller.cleaner.create_service_controller import CreateServiceController
from controller.cleaner.view_service_controller import ViewCleanerServicesController
from controller.cleaner.update_service_controller import UpdateServiceController
from controller.cleaner.delete_service_controller import DeleteServiceController
from controller.cleaner.search_service_controller import SearchServiceController
from controller.user_login_controller import UserLoginController
from entity.service import Service
from entity.user_account import UserAccount
from support_functions import support_functions

# --- MOCK CLASSES ---

class MockService:
    @staticmethod
    def create_service(title, price, cleaner_id):
        if float(price) < 0:
            return None  # Simulate failure on invalid price
        if title and price and cleaner_id:
            return 101
        return None

    @staticmethod
    def get_service_with_category(service_id):
        if service_id == 101:
            return {"id": 101, "title": "Mock Service", "cleaner_id": 1}
        return None

    @staticmethod
    def update_service(service_id, title, price):
        return service_id == 1 and title == "Updated Title" and price == "100"

    @staticmethod
    def delete_by_id(service_id):
        return service_id == 1

    @staticmethod
    def search_services_by_cleaner(cleaner_id, query):
        if cleaner_id == 1 and query.lower() in "cleaning":
            return [{"id": 1, "title": "Cleaning Service"}]
        return []

class MockAccount:
    @staticmethod
    def authenticate(username, password):
        return {"id": 1, "role": "cleaner"} if username == "testuser" and password == "password123" else None

# --- TESTS ---

def test_create_service_success(monkeypatch):
    controller = CreateServiceController()
    monkeypatch.setattr(Service, "create_service", MockService.create_service)
    monkeypatch.setattr(support_functions, "associate_with_category", lambda service_id, category_id: True)
    result = controller.create_service("Test Title", "50", 1, 5)
    assert result == 101

def test_create_service_failure(monkeypatch):
    controller = CreateServiceController()
    monkeypatch.setattr(Service, "create_service", MockService.create_service)
    monkeypatch.setattr(support_functions, "associate_with_category", lambda service_id, category_id: True)
    
    result = controller.create_service("Test Title", "-50", 1, 5)
    assert result is None  # Expect failure (None) for negative price

def test_view_services(monkeypatch):
    controller = ViewCleanerServicesController()
    monkeypatch.setattr(Service, "get_service_with_category", MockService.get_service_with_category)
    result = controller.get_service_details(service_id=101, cleaner_id=1)
    assert isinstance(result, dict)
    assert result["title"] == "Mock Service"

def test_update_service_success(monkeypatch):
    controller = UpdateServiceController()
    monkeypatch.setattr(Service, "update_service", MockService.update_service)
    result = controller.update(service_id=1, title="Updated Title", price="100")
    assert result is True

def test_update_service_failure(monkeypatch):
    controller = UpdateServiceController()
    monkeypatch.setattr(Service, "update_service", MockService.update_service)
    result = controller.update(service_id=999, title="Wrong", price="-90")
    assert result is False

def test_delete_service(monkeypatch):
    controller = DeleteServiceController()
    monkeypatch.setattr(Service, "delete_by_id", MockService.delete_by_id)
    controller.delete_service(service_id=1)  # Should run without error

def test_search_services(monkeypatch):
    controller = SearchServiceController()
    monkeypatch.setattr(Service, "search_services_by_cleaner", MockService.search_services_by_cleaner)
    result = controller.search_services(cleaner_id=1, query="Cleaning")
    assert isinstance(result, list)
    assert result[0]["title"] == "Cleaning Service"

def test_login_success(monkeypatch):
    controller = UserLoginController()
    monkeypatch.setattr(UserAccount, "authenticate", MockAccount.authenticate)
    result = controller.authenticate("testuser", "password123")
    assert result["id"] == 1
    assert result["role"] == "cleaner"

def test_login_failure(monkeypatch):
    controller = UserLoginController()
    monkeypatch.setattr(UserAccount, "authenticate", MockAccount.authenticate)
    result = controller.authenticate("wronguser", "wrongpass")
    assert result is None
