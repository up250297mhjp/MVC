import os, sys
import pandas as pd

from pathlib import Path
# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.order_detail import OrderDetail
from src.config import get_db_config
from src.repositories.database import Database

COLUMNS = "orderID, productID, price, quantity"

class OrderDetailRepository:
    def __init__(self, database: Database) -> None:
        self.db = database

    #1
    def insert(self, order_detail: OrderDetail) -> int:
        sql = """
            INSERT INTO order_details (orderID, productID, price, quantity)
            VALUES (%s, %s, %s, %s)
        """
        _, new_id = self.db.execute_abc(sql, (order_detail.orderID, order_detail.productID, order_detail.price, order_detail.quantity))
        return new_id
    
    #2
    def delete(self, id: int | str) -> int:
        sql = "DELETE FROM order_details WHERE orderID = %s"
        conteo, _ = self.db.execute_abc(sql, (int(id),))
        return conteo

    #3 largo
    def update(self, order_detail: OrderDetail) -> int:
        sql = """
            UPDATE order_details
                SET productID = %s, price = %s, quantity = %s
            WHERE orderID = %s
        """
        parametros = (order_detail.productID, order_detail.price, order_detail.quantity, order_detail.orderID)
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor()
        try:
            cursor.execute(sql, parametros) 
            self.db.connection.commit()
            return cursor.rowcount
        except Exception:
            self.db.connection.rollback()
            raise
        finally:
            cursor.close()

    #todo Metodo para mostrar los datos de un detalle de orden 
    def show(self, id: int | str = 0) -> OrderDetail | None:
        sql = f"""SELECT {COLUMNS} FROM orders WHERE orderID = %s """
        self.db._asegurar_conexion()
        cursor = self.db.connection.cursor(dictionary=True)
        try:
            cursor.execute(sql, (int(id),))
            row = cursor.fetchone()    # si son varios fetchall()
        finally:
            cursor.close()
        if row is None:
            return None
        #//return self._to_employee(row) # No importa el orden 
        return OrderDetail(
            orderID=row["orderID"],
            productID=row["productID"],
            price=row["price"],
            quantity=row["quantity"]
        ) #! El orden en base al Model

    #TODO 5 Metodo para listar todas las ordenes existentes dentro de la base de datos
    def list_all(self) -> list[OrderDetail]:   #! funciona con la validacion
        sql = f"SELECT {COLUMNS} FROM orders"
        #//sql = f"SELECT {COLUMNS} FROM employees where year(hire_date) = %s"
        rows = self.db.execute_select(sql)
        #//rows = self.db.execute_select(sql, (1992,))
        return [self._to_orde(row) for row in rows]        

    #6
    def pdbuscar(self, busqueda: int | str) -> pd.DataFrame:
        sql = f"""
SELECT {COLUMNS}
FROM order_details
WHERE orderID = %s
        """
        patron = f"%{busqueda}%"
        rows = self.db.execute_select(sql,(patron,))
        return pd.DataFrame(rows)


    @staticmethod
    def _to_order_detail(row: dict) -> OrderDetail:
        return OrderDetail(        #! No importa el orden de los atributos
            orderID=row["orderID"],
            productID=row["productID"],
            price=row["price"],
            quantity=row["quantity"]
        )


def main() -> None:
    db = None
    try:
        db = Database(get_db_config())
        repository = OrderDetailRepository(db)

        product = repository.show(9)            
        print(product)

        '''
        print()
        lista = repository.list_all()
        print(" ID  Last_Name    first_name     Fecha_Nac    Fecha_Contratacion")
        for emp in lista:
            print(f"{emp.employeeID:>3} {emp.last_name:<20}")
        ''' 
        
        print()
        df = repository.pdbuscar('Queso')
        print(df)

    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    os.system("cls")
    main()
    print("\n. . . H e c h o")
