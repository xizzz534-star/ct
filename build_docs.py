import os, io
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(ROOT, "screenshots")
OUT = os.path.join(ROOT, "по_урокам")
os.makedirs(OUT, exist_ok=True)

MAX_IMG = 8
MAX_H_CM = 17.0
W_CM = 16.0

LESSONS = [
    {
        "file": "Урок_02_КофеТочка.docx",
        "title": "Урок 2. Повторение облачных, вычислительных и сетевых технологий",
        "intro": "Урок теоретический: ресурсы в облаке не создаются, скриншоты настроек не требуются.",
        "items": [
            ("Что выполнено",
             "Повторены понятия: виртуализация, IaaS/PaaS/SaaS, регионы и зоны доступности, IP-адресация, порты, SSH-ключи. "
             "Применительно к проекту «КофеТочка» (сеть из 6 кофеен): сайт и API размещаются в зоне ru-central1-d, доступ по SSH-ключу."),
        ],
        "shots": [],
    },
    {
        "file": "Урок_03_КофеТочка.docx",
        "title": "Урок 3. Проектирование информационной системы и облачной архитектуры",
        "intro": "Проектное задание без создания реальных ресурсов. Документ проекта: Практика_28_КофеТочка.md.",
        "items": [
            ("Проект", "Предприятие «КофеТочка»: 6 кофеен, заказ через сайт, программа лояльности, закупки."),
            ("Сеть", "coffee-vpc 10.60.0.0/16: подсеть app 10.60.10.0/24 (ВМ), подсеть db 10.60.20.0/24 (БД)."),
            ("Сервисы", "Compute Cloud (сайт и API), Managed PostgreSQL, Object Storage, Cloud Functions, DataLens, мониторинг, Lockbox."),
            ("Порты", "SSH 22 с доверенного адреса; Nginx 80; приложение 8000; БД 6432 только из группы приложения."),
        ],
        "shots": [],
    },
    {
        "file": "Урок_04_КофеТочка.docx",
        "title": "Урок 4. Организационная основа облака: каталог, IAM, квоты, Billing",
        "intro": "Облако cloud-chinook-348, каталог default. Баланс на момент работы около 4 000 ₽ (бюджет проекта 4 000 ₽).",
        "items": [
            ("Что показано", "Дашборд каталога и квоты облака. Расходы контролируются по Billing: ВМ ≈ 52 ₽/сутки."),
            ("Важно", "Прочие ресурсы каталога (сеть default, сервисный аккаунт, группа безопасности default) не изменялись."),
        ],
        "shots": [
            ("13_folder_dashboard.jpg", "Рис. 1. Дашборд каталога default в облаке cloud-chinook-348"),
            ("14_cloud_quotas.jpg", "Рис. 2. Квоты облака (SSD в зоне ru-central1-d ограничен 10 ГБ)"),
        ],
    },
    {
        "file": "Урок_05_КофеТочка.docx",
        "title": "Урок 5. Virtual Private Cloud: сеть и подсети",
        "intro": "Создана сеть coffee-vpc и две подсети в зоне ru-central1-d.",
        "items": [
            ("Сеть", "coffee-vpc."),
            ("Подсети", "coffee-app-d 10.60.10.0/24 (для ВМ приложения); coffee-db-d 10.60.20.0/24 (для базы данных)."),
        ],
        "shots": [
            ("08_vpc_networks.jpg", "Рис. 1. Список облачных сетей: coffee-vpc"),
            ("09_vpc_subnets.jpg", "Рис. 2. Подсети coffee-app-d и coffee-db-d (фильтр по «coffee»)"),
        ],
    },
    {
        "file": "Урок_06_КофеТочка.docx",
        "title": "Урок 6. Сетевая безопасность: группы безопасности",
        "intro": "Созданы две группы безопасности в сети coffee-vpc.",
        "items": [
            ("coffee-app-sg", "Вход: TCP 22, 80, 8000 только с адреса администратора (/32). Исход: любой."),
            ("coffee-db-sg", "Вход: TCP 6432 только из группы coffee-app-sg. Из интернета доступ к БД закрыт."),
        ],
        "shots": [
            ("10_security_groups_list.jpg", "Рис. 1. Список групп безопасности"),
            ("04_security_group_rules.jpg", "Рис. 2. Правила группы coffee-app-sg"),
        ],
    },
    {
        "file": "Урок_07_КофеТочка.docx",
        "title": "Урок 7. Compute Cloud: виртуальная машина Ubuntu",
        "intro": "Создана ВМ coffee-app-vm. Подключение по SSH-ключу ed25519, вход по паролю не используется.",
        "items": [
            ("Образ и ресурсы", "Ubuntu 24.04 LTS, Intel Ice Lake, 2 vCPU (20%), 2 ГиБ RAM."),
            ("Диск", "Сетевой SSD 10 ГиБ (ограничение квоты SSD в зоне)."),
            ("Сеть", "coffee-vpc / coffee-app-d, внутренний IP 10.60.10.12, публичный IP 51.250.47.35 (статический), группа coffee-app-sg."),
            ("Стоимость", "Около 1 557 ₽ в месяц (≈ 52 ₽ в сутки), резервное копирование и DDoS Protection выключены."),
            ("Проверка", "По SSH: nginx и coffee-api в состоянии active, cloud-init завершён."),
        ],
        "shots": [
            ("07_vm_list.jpg", "Рис. 1. Список виртуальных машин: coffee-app-vm, Running"),
            ("01_vm_overview.jpg", "Рис. 2. Обзор ВМ: ресурсы, сеть, группа безопасности, стоимость"),
            ("12_vm_disks.jpg", "Рис. 3. Диски ВМ"),
            ("11_vm_network_disks.jpg", "Рис. 4. Нижняя часть страницы обзора ВМ"),
        ],
    },
    {
        "file": "Итоговое_задание_ВМ_и_2_приложения.docx",
        "title": "Итоговое задание: виртуальная машина и 2 приложения",
        "intro": "ВМ coffee-app-vm, публичный адрес 51.250.47.35. Данные хранятся в JSON-файле на машине. Гладкий современный дизайн: округлые кнопки, мягкие переходы, интерактивность, красный акцент.",
        "items": [
            ("Приложение 1: Nginx", "Сайт сети кофеен на порту 80: http://51.250.47.35/ с гладким современным дизайном (скруглённые кнопки, мягкие тени, интерактивные элементы, красный акцент #c85a3a). Меню (20 позиций) и адреса (6 кофеен) подгружаются из приложения 2 через REST API (/api/menu, /api/shops)."),
            ("Приложение 2: FastAPI", "REST API на порту 8000 под управлением systemd (service coffee-api). Маршруты: /menu, /shops, /health. Документация Swagger: http://51.250.47.35:8000/docs."),
            ("Данные", "JSON-файл /opt/coffee/data.json содержит меню, адреса кофеен, заказы, систему лояльности (3 уровня: Новичок, Постоянный, VIP) и поставщиков."),
            ("Установка", "Первичная установка через cloud-init (user-data), затем файлы и данные обновлены по SSH."),
        ],
        "shots": [
            ("25_site_smooth_hero.jpg", "Рис. 1. Гладкий дизайн: заголовок и интерактивные кнопки с hover эффектом"),
            ("26_site_smooth_menu.jpg", "Рис. 2. Меню с кликабельными карточками (меню раскрывается при клике)"),
            ("27_site_smooth_loyalty.jpg", "Рис. 3. Программа лояльности с галочками (3 уровня: Новичок, Постоянный, VIP)"),
            ("04_security_group_rules.jpg", "Рис. 4. Правила coffee-app-sg: открыты порты 22, 80, 8000"),
        ],
    },
]


def fit_image(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    ratio_h = (MAX_H_CM / W_CM)
    max_h_px = int(w * ratio_h)
    if h > max_h_px:
        im = im.crop((0, 0, w, max_h_px))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=88)
    buf.seek(0)
    return buf


def build(lesson):
    shots = lesson["shots"][:MAX_IMG]
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    doc.add_heading(lesson["title"], level=1)
    p = doc.add_paragraph("Проект: «КофеТочка» (сеть из 6 кофеен)")
    p.runs[0].italic = True
    doc.add_paragraph(lesson["intro"])
    for head, text in lesson["items"]:
        para = doc.add_paragraph()
        r = para.add_run(head + ": ")
        r.bold = True
        para.add_run(text)
    if shots:
        doc.add_heading("Скриншоты", level=2)
    for fname, cap in shots:
        path = os.path.join(SHOTS, fname)
        if not os.path.exists(path):
            raise SystemExit("нет файла " + path)
        doc.add_picture(fit_image(path), width=Cm(W_CM))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        c = doc.add_paragraph(cap)
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.runs[0].italic = True
    out = os.path.join(OUT, lesson["file"])
    doc.save(out)
    return out, len(shots)


for l in LESSONS:
    o, n = build(l)
    print(n, "картинок:", os.path.basename(o))
