# КофеТочка: виртуальная машина и 2 приложения (Yandex Cloud)

Задание: создать виртуальную машину и 2 приложения на ней, приложить скриншоты настроек.

## Виртуальная машина `coffee-app-vm`
| Параметр | Значение |
|---|---|
| ОС | Ubuntu 24.04 LTS |
| Зона | ru-central1-d |
| Ресурсы | Shared-core, 2 vCPU (20%), 2 ГиБ RAM |
| Диск | SSD 10 ГиБ |
| Сеть / подсеть | `coffee-vpc` / `coffee-app-d` (10.60.10.0/24) |
| IP | внутренний 10.60.10.12, публичный 51.250.47.35 (статический) |
| Группа безопасности | `coffee-app-sg`: вход TCP 22, 80, 8000 только с 152.89.133.97/32 |
| Доступ | пользователь `coffee`, SSH-ключ ed25519 |
| Стоимость | около 1 557 ₽/мес (~52 ₽/сутки) |

Также создана `coffee-db-sg` (вход TCP 6432 только из `coffee-app-sg`) и подсеть `coffee-db-d` для будущей БД.

## Приложение 1: Nginx
Сайт сети кофеен (editorial-дизайн): http://51.250.47.35/
Меню и адреса подгружаются из приложения 2 через прокси `/api/`.

## Приложение 2: FastAPI (uvicorn под systemd)
API: http://51.250.47.35:8000/ (`/menu`, `/shops`, `/health`, `/docs`)
Через Nginx: http://51.250.47.35/api/menu

Начальная установка обоих приложений выполнена через cloud-init (`source/user-data_initial.yaml`),
затем сайт и API обновлены до финальных версий (`source/`).

## Структура папки
- `screenshots/01_vm_overview.jpg`: настройки ВМ
- `screenshots/02_app1_nginx.jpg`: приложение 1 (первая версия)
- `screenshots/03_app2_fastapi_docs.jpg`: приложение 2 (Swagger)
- `screenshots/04_security_group_rules.jpg`: правила группы безопасности
- `screenshots/05_site_new_design.jpg`: промежуточный дизайн сайта
- `screenshots/06_site_editorial_design.jpg`: итоговый сайт
- `source/`: cloud-init, итоговые `nginx_index.html`, `fastapi_main.py`, `nginx_coffee.conf`
- `proof/`: проверка работы сервисов с сервера (`proof_apps.txt`, `menu_response.json`)

## После сдачи
Остановить или удалить ВМ, освободить статический IP (платный и при остановленной ВМ).

## Скриншоты

![01_vm_overview.jpg](screenshots/01_vm_overview.jpg)

![02_app1_nginx.jpg](screenshots/02_app1_nginx.jpg)

![03_app2_fastapi_docs.jpg](screenshots/03_app2_fastapi_docs.jpg)

![04_security_group_rules.jpg](screenshots/04_security_group_rules.jpg)

![05_site_new_design.jpg](screenshots/05_site_new_design.jpg)

![06_site_editorial_design.jpg](screenshots/06_site_editorial_design.jpg)

![07_vm_list.jpg](screenshots/07_vm_list.jpg)

![08_vpc_networks.jpg](screenshots/08_vpc_networks.jpg)

![09_vpc_subnets.jpg](screenshots/09_vpc_subnets.jpg)

![10_security_groups_list.jpg](screenshots/10_security_groups_list.jpg)

![11_vm_network_disks.jpg](screenshots/11_vm_network_disks.jpg)

![12_vm_disks.jpg](screenshots/12_vm_disks.jpg)

![13_folder_dashboard.jpg](screenshots/13_folder_dashboard.jpg)

![14_cloud_quotas.jpg](screenshots/14_cloud_quotas.jpg)
