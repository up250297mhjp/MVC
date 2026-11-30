import os
import sys
from dataclasses import replace
from pathlib import Path
import questionary

# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.config import get_db_config
from src.repositories.database import Database
from src.models.product import Product
from src.repositories.product_repository import ProductRepository
from src.views.product_view import ProductView
from src.controllers.base_controller import BaseController


class ProductController(BaseController):
    def __init__(self, repository: ProductRepository, view: ProductView) -> None:
        self.repository = repository
        self.view = view
        self.actions = {
            "1": self.insert,
            "2": self.delete,
            "3": self.update,
            "4": self.show,
            "5": self.list_all,
            "6": self.pdbuscar,
        }

    def insert(self) -> None:  # 1
        try:
            product = self.view.insert()
            if not isinstance(product, Product):
                product = Product(**product)
        except ValueError as error:
            self.view.show_error(str(error))
            return
        new_id = self.repository.insert(product)
        self.view.show_message(f"Producto con ID {new_id}: dado de Alta")

    def delete(self) -> None:  # 2
        product = self._find_product()
        if product:
            opcion = questionary.select(
                "¿Deseas Eliminarlo?", choices=["Si", "No"]
            ).ask()
            if opcion == "Si":
                self.repository.delete(product.product_id)
                self.view.show_message(f"Producto ID: {product.product_id} dado de baja")

    def update(self) -> None:  # 3
        product = self._find_product()
        if product is None:
            return
        self.view.show(product)
        try:
            updated_data = self.view.update(product)
            if isinstance(updated_data, Product):
                updated_product = updated_data
            else:
                updated_product = replace(product, **updated_data)
        except ValueError as error:
            self.view.show_error(str(error))
            return

        self.repository.update(updated_product)
        self.view.show_message(f"Producto ID: {updated_product.product_id} Modificado")

    def show(self) -> None:  # 4
        product = self._find_product()
        if product:
            self.view.show(product)

    def list_all(self) -> None:  # 5
        lista = self.repository.list_all()
        self.view.list_all(lista)

    def pdbuscar(self) -> None:  # 6
        self.view.show_message("Búsqueda de Productos")
        busqueda = input("Ingrese descripción a buscar: ")
        df = self.repository.pdbuscar(busqueda)
        if df.empty:
            self.view.show_error(f"No se encontraron productos con '{busqueda}'")
        else:
            print(df)

    def _find_product(self) -> Product | None:
        """Pide un ID y busca el producto. Si no existe, avisa y devuelve None."""
        id_prod = input("Ingrese el ID del producto: ")
        try:
            product = self.repository.show(id_prod)
        except ValueError:
            self.view.show_error("El ID debe ser un número válido")
            return None

        if product is None:
            self.view.show_error(f"El producto {id_prod} no existe")
        return product


def main() -> None:
    db = Database(get_db_config())
    repository = ProductRepository(db)
    view = ProductView()
    controller = ProductController(repository, view)

    controller.list_all()


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")