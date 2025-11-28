# Task Kanban Bot 🤖

Телеграм-бот для управления сервисными заявками и формирования Базы Знаний (Knowledge Base) в Notion. Разработан для техников, обслуживающих линию/станки Prima Power.

## 🚀 Возможности

- **Умный парсинг:** Автоматически извлекает из сообщения название оборудования, код ошибки и описание проблемы.
- **Система приоритетов:** Распознает ключевые слова (например, "Line Stop") и автоматически выставляет уровень срочности (Critical/Medium/Low).
- **Интеграция с Notion:** Создает аккуратные карточки в Kanban-board с правильными тегами и статусами.
- **Работа с фото:** Принимает фотографии поломок/ошибок, загружает их на хостинг (ImgBB) и прикрепляет превью прямо в карточку Notion.
- **Docker:** Проект полностью упакован и готов к развертыванию на любом сервере.

## 🛠 Стек технологий

- Python 3.11
- aiogram 3.x (Асинхронный Telegram API)
- notion-client (Официальный клиент Notion)
- aiohttp
- Docker & Docker Compose

## ⚙️ Установка и запуск

### 1. Клонирование репозитория

```bash
git clone [https://github.com/Seliaev/task_kanban_bot.git](https://github.com/Seliaev/task_kanban_bot.git)
cd task_kanban_bot
```

### 2. Настройка переменных окружения

В корне проекта переименуйте файл `.env.example` в `.env` и заполните его своими ключами:

```ini
TG_TOKEN=ваш_телеграм_токен
NOTION_TOKEN=ваш_токен_интеграции_notion
DATABASE_ID=id_вашей_базы_notion
IMGBB_KEY=ваш_api_ключ_imgbb
ADMIN_ID=ваш_id_в_телеграм
```

### 3. Запуск через Docker (Рекомендуется)

Сборка и запуск контейнера в фоновом режиме:

```bash
docker build -t task-kanban-bot .
docker run -d --restart=always --env-file .env --name task-kanban-bot-container task-kanban-bot
```

### 4. Запуск вручную (без Docker)

```bash
# Создание виртуального окружения
python -m venv .venv

# Активация (Windows)
.venv\Scripts\activate

# Активация (Linux/macOS)
source .venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt

# Запуск
python main.py
```

## 📝 Формат заявок

Бот принимает сообщения строго по шаблону (текстом или в подписи к фото). 

**Шаблон:**
> **Machine:** [Название станка]\
> **Error:** [Код ошибки]\
> **Problem:** [Описание проблемы]\
> **What checked:** [Что уже проверили]\
> **Urgency:** [Line Stop / Medium / Low]

**Пример:**
> **Machine:** Shear Genius\
> **Error:** ALARM 62 "Turret door open"\
> **Problem:** The alarm is not reset\
> **What checked:**  I pressed the button, turned the key on the control panel\
> **Urgency:** Line Stop

## 🔒 Безопасность

Файл `.env` содержит секретные ключи и **не должен** попадать в репозиторий.\
Он добавлен в `.gitignore`.\
Для репозитория используется файл-заглушка `.env.example`.
