from pathlib import Path
import csv
import openpyxl
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent.parent
out = Path(__file__).resolve().parent
files = ['base_case_wA.xlsx'] + [f'case_{i}_wA.xlsx' for i in range(1, 5)]
records = []
for path in files:
    sheet = openpyxl.load_workbook(root / path, read_only=True, data_only=True).worksheets[4]
    records.append([path] + [sheet.cell(row, 2).value for row in (3, 4, 7, 8, 9)])
with (out / 'aggregate-economics.csv').open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['file', 'sales_rub', 'purchases_rub', 'utility_purchases_rub', 'utility_sales_rub', 'inventory_change_rub'])
    writer.writerows(records)

font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 19)
small = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 16)
im = Image.new('RGB', (1100, 410), 'white')
d = ImageDraw.Draw(im)
d.text((25, 16), 'Доступность исходных данных по пяти сценариям', font=font, fill='black')
columns = ['Файлы\nобщих отчётов', 'Файлы потоков\nпо производствам', 'Статус решения\nи ограничения', 'Оценка внутренних\nпередач']
xs = [240, 445, 650, 855]
for x, label in zip(xs, columns): d.multiline_text((x, 65), label, font=small, fill='black', align='center')
for i, rec in enumerate(records):
    y = 125 + 45 * i
    d.text((25, y + 4), 'База' if i == 0 else f'Кейс {i}', font=font, fill='black')
    exists = (root / (['BC_wA.XLSX'] + [f'C{j}_wA.XLSX' for j in range(1, 5)])[i]).exists()
    for j, state in enumerate([True, exists, None, None]):
        color, label = ('#d6f1dc', 'Файл есть') if state else (('#f7e3bb', 'Не подтверждено') if state is None else ('#f8cccc', 'Нет'))
        d.rounded_rectangle((xs[j], y, xs[j] + 175, y + 36), radius=4, fill=color)
        d.text((xs[j]+7, y+7), label, font=small, fill='black')
d.text((25, 370), 'Наличие файла не означает пригодность наблюдения для АСФ.', font=small, fill='#333333')
im.save(out / 'availability.png')
print('Saved aggregate-economics.csv and availability.png')
