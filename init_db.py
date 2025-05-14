from db_config import get_connection
import mysql.connector
import os

os.makedirs("logs", exist_ok=True)  

# def create_accounts_table():
#     conn = get_connection()
#     cursor = conn.cursor()
#     try:
#         create_table_query = """
#         CREATE TABLE IF NOT EXISTS accounts (
#             id INT AUTO_INCREMENT PRIMARY KEY,
#             email VARCHAR(255),
#             first_name VARCHAR(255),
#             last_name VARCHAR(255),
#             username VARCHAR(255) NOT NULL,
#             password VARCHAR(255) NOT NULL
#         )
#         """
#         cursor.execute(create_table_query)
#         conn.commit()
#         print("Table 'accounts' created or already exists.")
#     except mysql.connector.Error as err:
#         print(f"Error creating accounts table: {err}")
#     finally:
#         cursor.close()
#         conn.close()

def create_accounts_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # Create accounts table with status column
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id INT AUTO_INCREMENT PRIMARY KEY,
            email VARCHAR(255),
            first_name VARCHAR(255),
            last_name VARCHAR(255),
            username VARCHAR(255) NOT NULL,
            password VARCHAR(255) NOT NULL,
            status VARCHAR(20) DEFAULT 'active'
        )
        """)
        
        # Add status column if not exists
        cursor.execute("SHOW COLUMNS FROM accounts LIKE 'status'")
        if not cursor.fetchone():
            cursor.execute("ALTER TABLE accounts ADD COLUMN status VARCHAR(20) DEFAULT 'active'")
        
        conn.commit()
    except Exception as e:
        print(f"Error creating accounts table: {str(e)}")
    finally:
        cursor.close()
        conn.close()

def create_categories_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        create_table_query = """
        CREATE TABLE IF NOT EXISTS categories (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            description TEXT,
            status VARCHAR(20) DEFAULT 'active'
        )
        """
        cursor.execute(create_table_query)
        conn.commit()
        print("Table 'categories' created or already exists.")
    except mysql.connector.Error as err:
        print(f"Error creating categories table: {err}")
    finally:
        cursor.close()
        conn.close()

def create_services_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # Create services table
        create_table_query = """
            CREATE TABLE IF NOT EXISTS services (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                price DECIMAL(10,2),
                cleaner_id INT,
                view_count INT DEFAULT 0,
                shortlist_count INT DEFAULT 0,
                status VARCHAR(20) DEFAULT 'active',
                FOREIGN KEY (cleaner_id) REFERENCES accounts(id)
            )
        """
        cursor.execute(create_table_query)
        
        # Check and remove legacy category_id column if exists
        cursor.execute("SHOW COLUMNS FROM services LIKE 'category_id'")
        if cursor.fetchone():
            cursor.execute("ALTER TABLE services DROP COLUMN category_id")
            print("Dropped legacy category_id column from services table")
        
        conn.commit()
        print("Table 'services' created/updated successfully.")
    except mysql.connector.Error as err:
        print(f"Error creating services table: {err}")
    finally:
        cursor.close()
        conn.close()

def create_shortlisted_cleaners_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS shortlisted_cleaners (
            id INT AUTO_INCREMENT PRIMARY KEY,
            homeowner_id INT NOT NULL,
            cleaner_id INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (homeowner_id) REFERENCES accounts(id),
            FOREIGN KEY (cleaner_id) REFERENCES accounts(id),
            UNIQUE KEY unique_shortlist (homeowner_id, cleaner_id)
        )
        """)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def create_shortlisted_services_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS shortlisted_services (
            id INT AUTO_INCREMENT PRIMARY KEY,
            homeowner_id INT NOT NULL,
            service_id INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (homeowner_id) REFERENCES accounts(id),
            FOREIGN KEY (service_id) REFERENCES services(id),
            UNIQUE KEY unique_shortlist (homeowner_id, service_id)
        )
        """)
        conn.commit()
        print("Table 'shortlisted_services' created successfully.")
    except mysql.connector.Error as err:
        print(f"Error creating shortlisted_services table: {err}")
    finally:
        cursor.close()
        conn.close()

#Gautam 
def create_catogory_service_mapping_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            CREATE TABLE `cleaning_service`.`category_service_mapping` (
                `id` INT AUTO_INCREMENT,
                `category_id` INT NOT NULL,
                `service_id` INT NOT NULL,
                PRIMARY KEY (`id`),
                CONSTRAINT `fk_category`
                    FOREIGN KEY (`category_id`)
                    REFERENCES `cleaning_service`.`categories` (`id`)
                    ON DELETE NO ACTION
                    ON UPDATE NO ACTION,
                CONSTRAINT `fk_service`
                    FOREIGN KEY (`service_id`)
                    REFERENCES `cleaning_service`.`services` (`id`)
                    ON DELETE NO ACTION
                    ON UPDATE NO ACTION
                )
        """)
        conn.commit()
        print("Table 'category_service_mapping' created successfully.")
    except mysql.connector.Error as err:
        print(f"Error creating category_service_mapping table: {err}")
    finally:
        cursor.close()
        conn.close()

def create_profiles_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
        id INT AUTO_INCREMENT PRIMARY KEY,
        account_id INT NOT NULL,
        role VARCHAR(50) NOT NULL,
        description TEXT,
        status VARCHAR(20) DEFAULT 'active',
        FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
        )
        """)
        conn.commit()
        print("Table 'profiles' created successfully.")
    except mysql.connector.Error as err:
        print(f"Error creating profiles table: {err}")
    finally:
        cursor.close()
        conn.close()
 

def create_service_history_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS service_history (
            id INT AUTO_INCREMENT PRIMARY KEY,
            service_id INT NOT NULL,
            cleaner_id INT NOT NULL,
            homeowner_id INT NOT NULL,
            booking_date DATETIME NOT NULL,
            status VARCHAR(50) DEFAULT 'completed',
            FOREIGN KEY (service_id) REFERENCES services(id),
            FOREIGN KEY (cleaner_id) REFERENCES accounts(id),
            FOREIGN KEY (homeowner_id) REFERENCES accounts(id)
        )
        """)
        conn.commit()
        print("Service history table is ready")
    except Exception as e:
        print(f"Error creating service history table: {e}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    # Create tables in proper order
    create_accounts_table()
    create_profiles_table()
    create_categories_table()
    create_services_table()
    create_shortlisted_cleaners_table()
    create_shortlisted_services_table()
    create_catogory_service_mapping_table()
    create_service_history_table()

