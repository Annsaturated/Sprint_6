from dataclasses import dataclass

@dataclass
class CustomerInfo:
    name: str
    surname: str
    address: str
    phone: str

@dataclass
class RentalInfo:
    delivery_date: str = None  # Если None - используется текущая дата
    rental_period: str = "сутки"
    color: str = "чёрный жемчуг"
    comment: str = "скорее"

@dataclass
class OrderData:
    customer: CustomerInfo
    rental: RentalInfo

# Наборы данных для заказа
ORDER_DATA_SETS = [
    OrderData(
        customer=CustomerInfo(
            name="Коля",
            surname="Лев",
            address="г. Москва, ул. Ленина, д. 220",
            phone="+79131234560"
        ),
        rental=RentalInfo(
            rental_period="трое суток",
            color="серая безысходность",
            comment="Зарядите самокат"
        )
    ),
    OrderData(
        customer=CustomerInfo(
            name="Анна",
            surname="Солнечная",
            address="пр. Строителей, д. 214, кв. 2155",
            phone="+71997752328"
        ),
        rental=RentalInfo(
            rental_period="двое суток",
            color="чёрный жемчуг",
            comment="Позвоните перед доставкой"
        )
    )
]