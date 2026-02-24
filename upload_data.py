import os
import openpyxl as oxl
from pathlib import Path
from django import setup

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

setup()

from products.models import Product
from orders.models import PickupPoint

pickup_points_dump_path = Path('./data/Пункты выдачи_import.xlsx')
#products_dump_path = Path()

pickup_points_workbook = oxl.load_workbook(filename=pickup_points_dump_path)
# products_workbook = oxl.load_workbook(filename='')


for row in pickup_points_workbook['Лист1']:
    value = str(row[0].value)
    if value:
        PickupPoint.objects.create(address=value.strip())


