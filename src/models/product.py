import os
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass
class Product:
    description: str
    price: Decimal
    stock: int = 0
    product_id: int | None = None  # None = todavía no se guarda en la base de datos

    def __init__(
        self,
        description: str,
        price: Decimal | float | int,
        stock: int = 0,
        productID: int | None = None,
        product_id: int | None = None,
    ) -> None:
        # Acepta tanto productID (de la BD) como product_id (de Python)
        self.product_id = product_id if product_id is not None else productID
        self.description = description
        self.price = price
        self.stock = stock
        self.__post_init__()

    def __post_init__(self) -> None:
        self.description = str(self.description).strip()
        if not self.description:
            raise ValueError("La descripción es obligatoria")

        if not isinstance(self.price, Decimal):
            try:
                self.price = Decimal(str(self.price))
            except InvalidOperation as exc:
                raise ValueError("El precio debe ser un número válido") from exc

        if self.price < 0:
            raise ValueError("El precio no puede ser negativo")

        try:
            self.stock = int(self.stock)
        except (TypeError, ValueError) as exc:
            raise ValueError("El stock debe ser un número entero válido") from exc

        if self.stock < 0:
            raise ValueError("El stock no puede ser negativo")


def _to_product(row: dict) -> Product:
    return Product(
        productID=row["productID"],
        description=row["description"],
        price=row["price"],
        stock=row["stock"],
    )


def main() -> None:
    datos = {"description": "Coca", "price": 20, "productID": 1, "stock": 0}
    a1 = _to_product(datos)
    print(a1)
    print(type(a1))  # Product

    a2 = Product("Pepsi", 18, 0, 2)
    print(a2)

    a3 = Product("Coca", 20, 0, 1)

    print(a1 == a2)  # False
    print(a1 == a3)  # True


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")