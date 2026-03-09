# Prometheus и Grafana: Лабораторная работа

## Описание проекта
Установка и настройка Prometheus + Grafana с тестовыми Python скриптами для генерации метрик.

## Структура проекта
- `ansible/` - Ansible playbook для автоматической установки
- `python_scripts/` - Тестовые скрипты на Python
- `configs/` - Конфигурационные файлы Prometheus
- `screenshots/` - Скриншоты выполнения

## Скриншоты выполнения

### 1. Веб-интерфейс Prometheus (запрос random_value)
![Prometheus Table](screenshots/prometheus_table.png)

### 2. График в Prometheus
![Prometheus Graph](screenshots/prometheus_graph.png)

### 3. Дашборд Grafana
![Grafana Dashboard](screenshots/grafana_dashboard.png)

### 4. Страница метрик /metrics
![Metrics Page](screenshots/metrics_page.png)

### 5. Терминалы с Python-скриптами
![Terminals](screenshots/terminals.png)

### 6. Метрики gauge
![Gauge](screenshots/gauge.png)

### 7. Метрики histogram
![Histogram](screenshots/histogram.png)

### 8. Метрики request
![Request](screenshots/request.png)

## Инструкция по запуску
1. Установка Prometheus и Grafana через Ansible:
   ```bash
   cd ansible
   ansible-playbook -i localhost, -c local prometheus_install2.yml