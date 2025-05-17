

# import random
# from datetime import datetime, timedelta
# from faker import Faker
# from db_config import get_connection
# import mysql.connector

# fake = Faker()
# conn = get_connection()
# cursor = conn.cursor()

# # ========================
# # Utility Functions
# # ========================

# def execute_query(query, params=None):
#     try:
#         if params:
#             cursor.execute(query, params)
#         else:
#             cursor.execute(query)
#         conn.commit()
#         return True
#     except mysql.connector.Error as err:
#         if err.errno == 1062:  # Duplicate entry error
#             return False  # Silently ignore duplicates
#         print(f"Error executing query: {err}")
#         conn.rollback()
#         return False

# def get_random_ids(table, count):
#     cursor.execute(f"SELECT id FROM {table}")
#     return [row[0] for row in cursor.fetchall()][:count]

# # ========================
# # Account Generation
# # ========================

# def create_accounts():
#     accounts = []
    
#     # Special accounts with proper data (15 total)
#     proper_accounts = [
#         ("admin@clean.com", "Admin", "User", "admin", "admin123", "user_admin"),
#         ("alice@clean.com", "Alice", "Smith", "alice", "clean123", "cleaner"),
#         ("bob@clean.com", "Bob", "Johnson", "bob", "clean123", "cleaner"),
#         ("clara@clean.com", "Clara", "Williams", "clara", "clean123", "cleaner"),
#         ("dave@clean.com", "Dave", "Brown", "dave", "clean123", "cleaner"),
#         ("emma@clean.com", "Emma", "Davis", "emma", "clean123", "cleaner"),
#         ("home1@user.com", "John", "Doe", "john", "home123", "homeowner"),
#         ("home2@user.com", "Jane", "Miller", "jane", "home123", "homeowner"),
#         ("home3@user.com", "Mike", "Wilson", "mike", "home123", "homeowner"),
#         ("home4@user.com", "Sarah", "Moore", "sarah", "home123", "homeowner"),
#         ("home5@user.com", "Tom", "Taylor", "tom", "home123", "homeowner"),
#         ("pm1@manager.com", "Manager", "One", "pm1", "pm123", "platform_manager"),
#         ("pm2@manager.com", "Manager", "Two", "pm2", "pm123", "platform_manager"),
#         ("pm3@manager.com", "Manager", "Three", "pm3", "pm123", "platform_manager"),
#         ("pm4@manager.com", "Manager", "Four", "pm4", "pm123", "platform_manager"),
#     ]
    
#     # Generate remaining accounts with generic data (85 total)
#     # 25 Cleaners
#     for i in range(1, 26):
#         accounts.append((
#             f"cleaner{i}@test.com",
#             f"Cleaner{i}",
#             "Generic",
#             f"cleaner{i}",
#             "password123",
#             "cleaner"
#         ))
    
#     # 60 Homeowners
#     for i in range(1, 61):
#         accounts.append((
#             f"homeowner{i}@test.com",
#             f"Homeowner{i}",
#             "Generic",
#             f"homeowner{i}",
#             "password123",
#             "homeowner"
#         ))
    
#     # Insert all accounts
#     all_accounts = proper_accounts + accounts
#     for acc in all_accounts:
#         execute_query(
#             "INSERT INTO accounts (email, first_name, last_name, username, password) "
#             "VALUES (%s, %s, %s, %s, %s)",
#             (acc[0], acc[1], acc[2], acc[3], acc[4])
#         )
        
#         # Create profile
#         account_id = cursor.lastrowid
#         execute_query(
#             "INSERT INTO profiles (account_id, role) VALUES (%s, %s)",
#             (account_id, acc[5])
#         )

# def create_categories():
#     platform_manager_ids = get_random_ids("profiles WHERE role = 'platform_manager'", 4)
    
#     # Proper categories (10)
#     proper_categories = [
#         ("House Cleaning", "Full home cleaning service"),
#         ("Deep Cleaning", "Intensive cleaning for entire property"),
#         ("Office Cleaning", "Commercial space cleaning"),
#         ("Carpet Cleaning", "Specialized carpet maintenance"),
#         ("Window Cleaning", "Interior/exterior window washing"),
#         ("Post-Construction", "Cleaning after renovation work"),
#         ("Move In/Out", "Cleaning for property transitions"),
#         ("Green Cleaning", "Eco-friendly cleaning solutions"),
#         ("Disinfection", "Antiviral/antibacterial treatment"),
#         ("Commercial", "Large-scale business cleaning")
#     ]
    
#     # Generate 10 generic categories
#     generic_categories = [
#         (f"Category {i}", f"Description for category {i}") 
#         for i in range(11, 21)
#     ]
    
#     categories = proper_categories + generic_categories
    
#     # Assign 5 categories to each platform manager (4 managers × 5 = 20)
#     for idx, category in enumerate(categories):
#         pm_index = idx // 5  # 0-4,5-9,10-14,15-19
#         pm_id = platform_manager_ids[pm_index]
        
#         execute_query(
#             "INSERT INTO categories (name, description) VALUES (%s, %s)",
#             (category[0], category[1])
#         )

# def create_services():
#     # Get 25 cleaners (100 services ÷ 4 services per cleaner)
#     cleaner_ids = get_random_ids("profiles WHERE role = 'cleaner'", 25)
    
#     # Proper services (10)
#     proper_services = [
#         ("Standard Home Cleaning", 80.00),
#         ("Deep Kitchen Cleaning", 120.00),
#         ("Bathroom Disinfection", 65.00),
#         ("Office Deep Clean", 200.00),
#         ("Carpet Steam Cleaning", 150.00),
#         ("Window Washing Service", 90.00),
#         ("Post-Renovation Cleanup", 300.00),
#         ("Move-Out Cleaning", 250.00),
#         ("Eco-Friendly Cleaning", 100.00),
#         ("Commercial Floor Care", 180.00)
#     ]
    
#     # Generate 90 generic services
#     services = proper_services.copy()
#     for i in range(11, 101):
#         services.append(
#             (f"Service {i}", round(random.uniform(50, 300), 2))
#         )
    
#     # Distribute 4 services to each cleaner (25 cleaners × 4 = 100)
#     service_index = 0
#     for cleaner_id in cleaner_ids:
#         for _ in range(4):
#             title, price = services[service_index]
#             # Generate random view count between 10-25
#             view_count = random.randint(10, 25)
#             execute_query(
#                 "INSERT INTO services (title, price, cleaner_id, view_count) VALUES (%s, %s, %s, %s)",
#                 (title, price, cleaner_id, view_count)
#             )
#             service_index += 1

# def create_mappings():
#     # Get all categories and services
#     cursor.execute("SELECT id FROM categories ORDER BY id")
#     category_ids = [row[0] for row in cursor.fetchall()]  # 20 categories
    
#     cursor.execute("SELECT id FROM services ORDER BY id")
#     service_ids = [row[0] for row in cursor.fetchall()]   # 100 services
    
#     # Assign 5 services per category (20 × 5 = 100)
#     services_per_category = 5
#     for category_id in category_ids:
#         # Take next 5 services
#         selected_services = service_ids[:services_per_category]
#         service_ids = service_ids[services_per_category:]
        
#         for service_id in selected_services:
#             execute_query(
#                 "INSERT INTO category_service_mapping (category_id, service_id) VALUES (%s, %s)",
#                 (category_id, service_id)
#             )

# def create_shortlists():
#     homeowner_ids = get_random_ids("profiles WHERE role = 'homeowner'", 65)
#     cleaner_ids = get_random_ids("profiles WHERE role = 'cleaner'", 30)
#     service_ids = get_random_ids("services", 100)
    
#     # Shortlisted Cleaners (100 entries)
#     created = 0
#     attempts = 0
#     max_attempts = 200  # Prevent infinite loops
    
#     while created < 100 and attempts < max_attempts:
#         homeowner = random.choice(homeowner_ids)
#         cleaner = random.choice(cleaner_ids)
        
#         # Check if pairing already exists
#         cursor.execute(
#             "SELECT 1 FROM shortlisted_cleaners WHERE homeowner_id = %s AND cleaner_id = %s",
#             (homeowner, cleaner)
#         )
#         if not cursor.fetchone():
#             if execute_query(
#                 "INSERT INTO shortlisted_cleaners (homeowner_id, cleaner_id) VALUES (%s, %s)",
#                 (homeowner, cleaner)
#             ):
#                 created += 1
#         attempts += 1
    
#     print(f"Created {created} shortlisted cleaner entries")
    
#     # Shortlisted Services (100 entries)
#     created = 0
#     attempts = 0
    
#     while created < 100 and attempts < max_attempts:
#         homeowner = random.choice(homeowner_ids)
#         service = random.choice(service_ids)
        
#         # Check if pairing already exists
#         cursor.execute(
#             "SELECT 1 FROM shortlisted_services WHERE homeowner_id = %s AND service_id = %s",
#             (homeowner, service)
#         )
#         if not cursor.fetchone():
#             if execute_query(
#                 "INSERT INTO shortlisted_services (homeowner_id, service_id) VALUES (%s, %s)",
#                 (homeowner, service)
#             ):
#                 created += 1
#         attempts += 1
    
#     print(f"Created {created} shortlisted service entries")

# def update_shortlist_counts():
#     # Update shortlist counts based on actual shortlisted_services entries
#     cursor.execute("""
#         UPDATE services s
#         SET shortlist_count = (
#             SELECT COUNT(*) 
#             FROM shortlisted_services ss 
#             WHERE ss.service_id = s.id
#         )
#     """)
#     conn.commit()
#     print(f"Updated shortlist counts for {cursor.rowcount} services")

# def create_service_history():
#     service_ids = get_random_ids("services", 100)
#     homeowner_ids = get_random_ids("profiles WHERE role = 'homeowner'", 65)
    
#     for service_id in service_ids:
#         # Get cleaner from service
#         cursor.execute("SELECT cleaner_id FROM services WHERE id = %s", (service_id,))
#         cleaner_id = cursor.fetchone()[0]
        
#         # Generate random date in 2025
#         start_date = datetime(2025, 1, 1)
#         end_date = datetime(2025, 12, 31)
#         booking_date = start_date + timedelta(
#             seconds=random.randint(0, int((end_date - start_date).total_seconds()))
#         )
        
#         execute_query(
#             "INSERT INTO service_history (service_id, cleaner_id, homeowner_id, booking_date, status) "
#             "VALUES (%s, %s, %s, %s, %s)",
#             (
#                 service_id,
#                 cleaner_id,
#                 random.choice(homeowner_ids),
#                 booking_date,
#                 random.choice(["completed", "pending", "cancelled"])
#             )
#         )

# # ========================
# # Main Execution
# # ========================

# if __name__ == "__main__":
#     print("Creating accounts and profiles...")
#     create_accounts()
    
#     print("Creating categories...")
#     create_categories()
    
#     print("Creating services...")
#     create_services()
    
#     print("Creating category-service mappings...")
#     create_mappings()
    
#     print("Creating shortlisted entries...")
#     create_shortlists()
    
#     print("Updating service shortlist counts...")
#     update_shortlist_counts()
    
#     print("Creating service history...")
#     create_service_history()
    
#     print("\nTest data generation complete!")
#     cursor.close()
#     conn.close()

import random
from datetime import datetime, timedelta
from faker import Faker
from db_config import get_connection
import mysql.connector

fake = Faker()
conn = get_connection()
cursor = conn.cursor()

# ========================
# Utility Functions
# ========================

def execute_query(query, params=None):
    try:
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        conn.commit()
        return True
    except mysql.connector.Error as err:
        if err.errno == 1062:  # Duplicate entry error
            return False  # Silently ignore duplicates
        print(f"Error executing query: {err}")
        conn.rollback()
        return False

def get_random_ids(table, count):
    cursor.execute(f"SELECT id FROM {table}")
    return [row[0] for row in cursor.fetchall()][:count]

def truncate_tables():
    """Truncate all tables that will be populated with test data"""
    tables = [
        'service_history',
        'shortlisted_services',
        'shortlisted_cleaners',
        'category_service_mapping',
        'services',
        'categories',
        'profiles',
        'accounts'
    ]
    
    # Disable foreign key checks temporarily
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
    
    for table in tables:
        try:
            cursor.execute(f"TRUNCATE TABLE {table}")
            print(f"Truncated table: {table}")
        except mysql.connector.Error as err:
            print(f"Error truncating {table}: {err}")
            conn.rollback()
    
    # Re-enable foreign key checks
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
    conn.commit()

# ========================
# Account Generation
# ========================

def create_accounts():
    accounts = []
    
    # Special accounts with proper data (15 total)
    proper_accounts = [
        ("admin@clean.com", "Admin", "User", "admin", "admin123", "user_admin"),
        ("alice@clean.com", "Alice", "Smith", "alice", "clean123", "cleaner"),
        ("bob@clean.com", "Bob", "Johnson", "bob", "clean123", "cleaner"),
        ("clara@clean.com", "Clara", "Williams", "clara", "clean123", "cleaner"),
        ("dave@clean.com", "Dave", "Brown", "dave", "clean123", "cleaner"),
        ("emma@clean.com", "Emma", "Davis", "emma", "clean123", "cleaner"),
        ("home1@user.com", "John", "Doe", "john", "home123", "homeowner"),
        ("home2@user.com", "Jane", "Miller", "jane", "home123", "homeowner"),
        ("home3@user.com", "Mike", "Wilson", "mike", "home123", "homeowner"),
        ("home4@user.com", "Sarah", "Moore", "sarah", "home123", "homeowner"),
        ("home5@user.com", "Tom", "Taylor", "tom", "home123", "homeowner"),
        ("pm1@manager.com", "Manager", "One", "pm1", "pm123", "platform_manager"),
        ("pm2@manager.com", "Manager", "Two", "pm2", "pm123", "platform_manager"),
        ("pm3@manager.com", "Manager", "Three", "pm3", "pm123", "platform_manager"),
        ("pm4@manager.com", "Manager", "Four", "pm4", "pm123", "platform_manager"),
    ]
    
    # Generate remaining accounts with generic data (85 total)
    # 25 Cleaners
    for i in range(1, 26):
        accounts.append((
            f"cleaner{i}@test.com",
            f"Cleaner{i}",
            "Generic",
            f"cleaner{i}",
            "password123",
            "cleaner"
        ))
    
    # 60 Homeowners
    for i in range(1, 61):
        accounts.append((
            f"homeowner{i}@test.com",
            f"Homeowner{i}",
            "Generic",
            f"homeowner{i}",
            "password123",
            "homeowner"
        ))
    
    # Insert all accounts
    all_accounts = proper_accounts + accounts
    for acc in all_accounts:
        execute_query(
            "INSERT INTO accounts (email, first_name, last_name, username, password) "
            "VALUES (%s, %s, %s, %s, %s)",
            (acc[0], acc[1], acc[2], acc[3], acc[4])
        )
        
        # Create profile
        account_id = cursor.lastrowid
        execute_query(
            "INSERT INTO profiles (account_id, role) VALUES (%s, %s)",
            (account_id, acc[5])
        )

def create_categories():
    platform_manager_ids = get_random_ids("profiles WHERE role = 'platform_manager'", 4)
    
    # Proper categories (10)
    proper_categories = [
        ("House Cleaning", "Full home cleaning service"),
        ("Deep Cleaning", "Intensive cleaning for entire property"),
        ("Office Cleaning", "Commercial space cleaning"),
        ("Carpet Cleaning", "Specialized carpet maintenance"),
        ("Window Cleaning", "Interior/exterior window washing"),
        ("Post-Construction", "Cleaning after renovation work"),
        ("Move In/Out", "Cleaning for property transitions"),
        ("Green Cleaning", "Eco-friendly cleaning solutions"),
        ("Disinfection", "Antiviral/antibacterial treatment"),
        ("Commercial", "Large-scale business cleaning")
    ]
    
    # Generate 10 generic categories
    generic_categories = [
        (f"Category {i}", f"Description for category {i}") 
        for i in range(11, 21)
    ]
    
    categories = proper_categories + generic_categories
    
    # Assign 5 categories to each platform manager (4 managers × 5 = 20)
    for idx, category in enumerate(categories):
        pm_index = idx // 5  # 0-4,5-9,10-14,15-19
        pm_id = platform_manager_ids[pm_index]
        
        execute_query(
            "INSERT INTO categories (name, description) VALUES (%s, %s)",
            (category[0], category[1])
        )

def create_services():
    # Get 25 cleaners (100 services ÷ 4 services per cleaner)
    cleaner_ids = get_random_ids("profiles WHERE role = 'cleaner'", 25)
    
    # Proper services (10)
    proper_services = [
        ("Standard Home Cleaning", 80.00),
        ("Deep Kitchen Cleaning", 120.00),
        ("Bathroom Disinfection", 65.00),
        ("Office Deep Clean", 200.00),
        ("Carpet Steam Cleaning", 150.00),
        ("Window Washing Service", 90.00),
        ("Post-Renovation Cleanup", 300.00),
        ("Move-Out Cleaning", 250.00),
        ("Eco-Friendly Cleaning", 100.00),
        ("Commercial Floor Care", 180.00)
    ]
    
    # Generate 90 generic services
    services = proper_services.copy()
    for i in range(11, 101):
        services.append(
            (f"Service {i}", round(random.uniform(50, 300), 2))
        )
    
    # Distribute 4 services to each cleaner (25 cleaners × 4 = 100)
    service_index = 0
    for cleaner_id in cleaner_ids:
        for _ in range(4):
            title, price = services[service_index]
            # Generate random view count between 10-25
            view_count = random.randint(10, 25)
            execute_query(
                "INSERT INTO services (title, price, cleaner_id, view_count) VALUES (%s, %s, %s, %s)",
                (title, price, cleaner_id, view_count)
            )
            service_index += 1

def create_mappings():
    # Get all categories and services
    cursor.execute("SELECT id FROM categories ORDER BY id")
    category_ids = [row[0] for row in cursor.fetchall()]  # 20 categories
    
    cursor.execute("SELECT id FROM services ORDER BY id")
    service_ids = [row[0] for row in cursor.fetchall()]   # 100 services
    
    # Assign 5 services per category (20 × 5 = 100)
    services_per_category = 5
    for category_id in category_ids:
        # Take next 5 services
        selected_services = service_ids[:services_per_category]
        service_ids = service_ids[services_per_category:]
        
        for service_id in selected_services:
            execute_query(
                "INSERT INTO category_service_mapping (category_id, service_id) VALUES (%s, %s)",
                (category_id, service_id)
            )

def create_shortlists():
    homeowner_ids = get_random_ids("profiles WHERE role = 'homeowner'", 65)
    cleaner_ids = get_random_ids("profiles WHERE role = 'cleaner'", 30)
    service_ids = get_random_ids("services", 100)
    
    # Shortlisted Cleaners (100 entries)
    created = 0
    attempts = 0
    max_attempts = 200  # Prevent infinite loops
    
    while created < 100 and attempts < max_attempts:
        homeowner = random.choice(homeowner_ids)
        cleaner = random.choice(cleaner_ids)
        
        # Check if pairing already exists
        cursor.execute(
            "SELECT 1 FROM shortlisted_cleaners WHERE homeowner_id = %s AND cleaner_id = %s",
            (homeowner, cleaner)
        )
        if not cursor.fetchone():
            if execute_query(
                "INSERT INTO shortlisted_cleaners (homeowner_id, cleaner_id) VALUES (%s, %s)",
                (homeowner, cleaner)
            ):
                created += 1
        attempts += 1
    
    print(f"Created {created} shortlisted cleaner entries")
    
    # Shortlisted Services (100 entries)
    created = 0
    attempts = 0
    
    while created < 100 and attempts < max_attempts:
        homeowner = random.choice(homeowner_ids)
        service = random.choice(service_ids)
        
        # Check if pairing already exists
        cursor.execute(
            "SELECT 1 FROM shortlisted_services WHERE homeowner_id = %s AND service_id = %s",
            (homeowner, service)
        )
        if not cursor.fetchone():
            if execute_query(
                "INSERT INTO shortlisted_services (homeowner_id, service_id) VALUES (%s, %s)",
                (homeowner, service)
            ):
                created += 1
        attempts += 1
    
    print(f"Created {created} shortlisted service entries")

def update_shortlist_counts():
    # Update shortlist counts based on actual shortlisted_services entries
    cursor.execute("""
        UPDATE services s
        SET shortlist_count = (
            SELECT COUNT(*) 
            FROM shortlisted_services ss 
            WHERE ss.service_id = s.id
        )
    """)
    conn.commit()
    print(f"Updated shortlist counts for {cursor.rowcount} services")

def create_service_history():
    service_ids = get_random_ids("services", 100)
    homeowner_ids = get_random_ids("profiles WHERE role = 'homeowner'", 65)
    
    for service_id in service_ids:
        # Get cleaner from service
        cursor.execute("SELECT cleaner_id FROM services WHERE id = %s", (service_id,))
        cleaner_id = cursor.fetchone()[0]
        
        # Generate random date in 2025
        start_date = datetime(2025, 1, 1)
        end_date = datetime(2025, 12, 31)
        booking_date = start_date + timedelta(
            seconds=random.randint(0, int((end_date - start_date).total_seconds()))
        )
        
        execute_query(
            "INSERT INTO service_history (service_id, cleaner_id, homeowner_id, booking_date, status) "
            "VALUES (%s, %s, %s, %s, %s)",
            (
                service_id,
                cleaner_id,
                random.choice(homeowner_ids),
                booking_date,
                random.choice(["completed", "pending", "cancelled"])
            )
        )

# ========================
# Main Execution
# ========================

if __name__ == "__main__":
    print("Truncating existing test data...")
    truncate_tables()
    
    print("\nCreating accounts and profiles...")
    create_accounts()
    
    print("\nCreating categories...")
    create_categories()
    
    print("\nCreating services...")
    create_services()
    
    print("\nCreating category-service mappings...")
    create_mappings()
    
    print("\nCreating shortlisted entries...")
    create_shortlists()
    
    print("\nUpdating service shortlist counts...")
    update_shortlist_counts()
    
    print("\nCreating service history...")
    create_service_history()
    
    print("\nTest data generation complete!")
    cursor.close()
    conn.close()