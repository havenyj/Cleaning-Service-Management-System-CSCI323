from entity.category import Category
from entity.service import Service

def associate_with_category(service_id, category_id):
        Service.associate_with_category(service_id, category_id)

def get_all_categories():
        return Category.get_all_categories(status='active')

def get_services_by_cleaner(self, cleaner_id):
        return Service.get_services_by_cleaner_id(cleaner_id)

#PLATFORM MANAGERS
def get_category(category_id):
        return Category.get_by_id(category_id)

def get_suspended_categories_with_counts():
    categories = Category.get_all_categories(status='suspended')
    for cat in categories:
        cat.service_count = Category.count_services(cat.id)
    return categories


def get_services_by_cleaner(cleaner_id):
    return Service.get_services_by_cleaner_id(cleaner_id)