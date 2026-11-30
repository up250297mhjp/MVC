import os
import sys
import pandas as pd
from pathlib import Path

# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.models.product import Product
from src.config import get_db_config
from src.repositories.database import Database

COLUMNS = "productID, description, price, stock"


class ProductRepository:
    def __init__(self, database: Database) -> None:
        self.db = database

    # 1. Insertar
    def insert(self, product: Product) -> int:
        sql = """
            INSERT INTO products (description, price, stock) 
            VALUES (%s, %s, %s)
        """
        _, new_id = self.db.execute_abc(
            sql, (product.description, product.price, product.stock)
        )
        return new_id

    # 2. Eliminar
    def delete(self, id: int | str) -> int:
        sql = "DELETE FROM products WHERE productID = %s"
        conteo, _ = self.db.execute_abc(sql, (int(id),))
        return conteo

    # 3. Actualizar
    def update(self, product: Product) -> int:
        sql = """
            UPDATE products
               SET description = %s, price = %s, stock = %s
            WHERE productID = %s
        """
        parametros = (
            product.description,
            product.price,
            product.stock,
            product.product_id,
        )
        conteo, _ = self.db.execute_abc(sql, parametros)
        return conteo

    # 4. Mostrar uno
    def show(self, id: int | str = 0) -> Product | None:
        sql = f"SELECT {COLUMNS} FROM products WHERE productID = %s"
        rows = self.db.execute_select(sql, (int(id),))
        return self._to_product(rows[0]) if rows else None

    # 5. Listar todos
    def list_all(self) -> list[Product]:
        sql = f"SELECT {COLUMNS} FROM products"
        rows = self.db.execute_select(sql)
        return [self._to_product(row) for row in rows]

    # 6. Buscar con Pandas
    def pdbuscar(self, busqueda: int | str) -> pd.DataFrame:
        sql = f"""
            SELECT {COLUMNS}
            FROM products
            WHERE description LIKE %s
        """
        patron = f"%{busqueda}%"
        rows = self.db.execute_select(sql, (patron,))
        return pd.DataFrame(rows)

    @staticmethod
    def _to_product(row: dict) -> Product:
        return Product(
            productID=row["productID"],
            description=row["description"],
            price=row["price"],
            stock=row["stock"],
        )


def main() -> None:
    db = None
    try:
        db = Database(get_db_config())
        repository = ProductRepository(db)

        product = repository.show(9)
        print(product)

        print()
        df = repository.pdbuscar("Queso")
        print(df)

    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")