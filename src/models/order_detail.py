import os
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
#//from datetime import date


@dataclass
class OrderDetail:
    orderID: int
    productID: int
    price: Decimal
    quantity: int
    
    def __post_init__(self) -> None:
        self.orderID = int(self.orderID)
        self.productID = int(self.productID)
        self.price = Decimal(str(self.price))
        self.quantity = int(self.quantity)

'''def _to_order_detail(row: dict) -> OrderDetail:
    return Order(
        order_id=row["orderID"],
        employeeID=row["employeeID"],
        order_date=row["order_date"],
    )'''


def main() -> None:
    datos = {"description": "Coca", "price": 20, "productID": 1, "stock": 0}
    #//a1 = _to_order(datos)
    #//print(a1)
    #//print(type(a1))  # order

    a2 = OrderDetail(2, 1, Decimal("20.00"), 5)
    print(a2)

    a3 = OrderDetail(1, 2, Decimal("15.00"), 3)

    print(a3 == a2)  # False
    print(a2 == a3)  # True


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")
    