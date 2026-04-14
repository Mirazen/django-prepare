import os
import csv
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from orders.models import PickupPoint, Order
from accounts.models import CustomUser
from products.models import Product, Provider, Manufacturer, Category


def run_import():
    print("Импорт: Пункты выдачи")
    with open('data/Пункты выдачи_import.csv', 'r', encoding='utf-8-sig') as file:
        reader = csv.reader(file, delimiter=';')
        for row in reader:
            if row:
                PickupPoint.objects.create(address=row[0].strip())
                print(f"Пункт выдачи добавлен: {row[0].strip()}")

    print("\nИмпорт: Пользователи")
    with open('data/user_import.csv', 'r', encoding='utf-8-sig') as file:
        reader = csv.reader(file, delimiter=';')
        next(reader)
        for row in reader:

            role_map = {
                "Администратор": "admin",
                "Менеджер": "manager",
                "Авторизированный клиент": "customer"
            }
            if row:
                user = CustomUser.objects.create(
                    role=role_map.get(row[0].strip(), "customer"),
                    full_name=row[1].strip(),
                    email=row[2].strip()
                )
            user.set_password(row[3].strip())
            user.save()
            print(f"Пользователь добавлен: {user.full_name}")

    print("\nИмпорт: Товары")
    with open('data/Tovar.csv', 'r', encoding='utf-8-sig') as file:
        reader = csv.reader(file, delimiter=';')
        next(reader)
        for row in reader:            
            provider_obj, _ = Provider.objects.get_or_create(name=row[4].strip())
            manufacturer_obj, _ = Manufacturer.objects.get_or_create(name=row[5].strip())
            category_obj, _ = Category.objects.get_or_create(name=row[6].strip())

            Product.objects.create(
                article=row[0].strip(),
                name=row[1].strip(),
                price=float(row[3].replace(',', '.')),
                provider=provider_obj,
                manufacturer=manufacturer_obj,
                category=category_obj,
                discount=int(row[7].strip() or 0),
                stock_quantity=int(row[8].strip() or 0),
                description=row[9].strip(),
                image=row[10].strip() if len(row) > 10 else ""
            )
            print(f"Товар добавлен: {row[0].strip()}")

    print("\nИмпорт: Заказы")
    with open('data/Заказ_import.csv', 'r', encoding='utf-8-sig') as file:
        reader = csv.reader(file, delimiter=';')
        next(reader)
        for row in reader:
            
            d1 = row[2].strip().split('.')
            order_date = f"{d1[2]}-{d1[1]}-{d1[0]}"
            
            d2 = row[3].strip().split('.')
            delivery_date = f"{d2[2]}-{d2[1]}-{d2[0]}"

            status_csv = row[7].strip()
            status_map = {
                "Новый": "new",
                "Завершен": "complete",
                "Отменен": "cancelled"
            }

            pickup_point = PickupPoint.objects.filter(id=int(row[4].strip())).first()
            customer = CustomUser.objects.filter(full_name=row[5].strip()).first()

            Order.objects.create(
                order_number=int(row[0].strip()),
                order_date=order_date,
                delivery_date=delivery_date,
                pickup_point=pickup_point,
                customer=customer,
                pickup_code=int(row[6].strip()),
                articles=row[1].strip(),
                status=status_map.get(status_csv, "new")
            )
            print(f"Заказ добавлен: {row[0].strip()}")

if __name__ == '__main__':
    run_import()