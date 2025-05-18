
from db_config import get_connection
import mysql.connector
import logging

logger = logging.getLogger(__name__)

class CategoryMapping:
    def __init__(self, id=None, name=None, description=None, status='active'):
        self.id = id
        self.name = name
        self.description = description
        self.status = status

    @staticmethod
    def associate_with_category(service_id, category_id):
        
        logging.info(f"associate_with_category called for service_id: {service_id} ::: category_id : {category_id}")

        conn = get_connection()
        cursor = conn.cursor()
        try:
            #query = "UPDATE services SET category_id = %s WHERE id = %s"
            query = "INSERT into category_service_mapping(category_id, service_id) values (%s,%s)"
            cursor.execute(query, (category_id, service_id))
            conn.commit()
        except Exception as e:
            print(f"Error associating service: {e}")
        finally:
            cursor.close()
            conn.close()
             
   
    @staticmethod
    def get_services_by_category(category_id, status=None):
        logging.info("get_services_by_category called")

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
           SELECT 
                map.category_id,
                cat.name AS category_name,
                map.service_id,
                srv.title AS service_name
            FROM 
                cleaning_service.categories cat
            JOIN 
                cleaning_service.catogory_service_mapping map 
                ON  map.category_id = cat.id 
            JOIN 
                cleaning_service.services srv 
                ON map.service_id = srv.id
            WHERE 
                cat.id =  = %s
        """

        if status:
            query += " and cat.status= %s "
            cursor.execute(query, (category_id,status ))
        else:
            cursor.execute(query, (category_id))
        

        
        services = cursor.fetchall()
        cursor.close()
        conn.close()
        return services
    
    
         
 
     