# Adaptive Combat Optics (ACO)

Две пользовательские прицельные сетки War Thunder (`.blk`) с общей геометрией и общим визуальным языком.

| Файл | Профиль | Для чего |
|---|---|---|
| [`sights/ACO_Minimal.blk`](sights/ACO_Minimal.blk) | **ACO Minimal** | Современная техника. Точка, разорванный крест, тонкая мил-шкала. Баллистической шкалы нет. |
| [`sights/ACO_Field.blk`](sights/ACO_Field.blk) | **ACO Field** | Техника холодной войны. База Minimal + автоматическая шкала дальности для *выбранного* снаряда, дальномерный клин (стадиа), точки вертикального выноса. |

> [!WARNING]
> **Статус: в игре НЕ проверялось.** Файлы прошли статическую валидацию синтаксиса и схемы параметров (`tools/validate_blk.py`, юнит-тесты), но это не гарантирует, что игра отрисует их как задумано. Пока не пройден [план тестирования](docs/TEST_PLAN.md), считай их кандидатами.

## Установка

Пути взяты из официальной вики ([cdk/creation_sight](https://wiki.warthunder.ru/cdk/creation_sight), актуально с обновления 2.53):

| ОС | Папка |
|---|---|
| Windows | `C:\Users\<user>\Documents\My Games\WarThunder\Saves\<ID профиля>\production\UserSights\` |
| Linux | `$HOME/.config/WarThunder/Saves/<ID профиля>/production/UserSights/` |
| macOS | `Users/<user>/My Games/WarThunder/Saves/<ID профиля>/production/UserSights/` |

1. Если папки `UserSights` нет — создай её. ID профиля (GameID) виден на странице профиля в магазине Gaijin.
2. Создай внутри подпапку `all_tanks` (прицелы универсальные и работают на любой технике) либо положи файл в папку конкретного танка (например `UserSights/ussr_t_72a/`).
3. Скопируй `ACO_Minimal.blk` и/или `ACO_Field.blk` в `UserSights/all_tanks/`.
4. Перезапусти клиент.
5. **Настройки → Основные параметры → Танковые боевые настройки → «Настройки прицелов»** → выбери сетку в «Прицельная сетка» → «Сохранить».

Итерации без перезапуска: пробный выезд + `Alt+F9` перечитывает игровые данные (по вики).

## Структура

```
sights/               готовые .blk (генерируются, руками не править)
tools/aco/config.py   ВСЕ числа геометрии, цвета, размеры
tools/aco/geometry.py общие элементы (точка, крест, шкала, шевроны, пипсы, стадиа)
tools/aco/blk.py      сериализатор BLK
tools/build_sights.py сборка обоих профилей
tools/validate_blk.py независимый парсер + проверка по схеме подтверждённых параметров
tools/preview_png.py  статическое превью мил-геометрии (не замена игре)
tools/extract_ballistics.py  bulletType/speed из датамайна для таблицы профилей
tests/                юнит-тесты валидатора и генератора
docs/                 параметры, геометрия, баллистика, тест-план, опыт
```

## Сборка и проверка

```bash
python3 tools/build_sights.py
python3 tools/validate_blk.py sights/*.blk                 # строгий режим: только параметры из вики
python3 tools/validate_blk.py --allow-tier-b sights/*.blk  # допускает параметры из стоковых сеток игры
python3 -m unittest discover -s tests -v
```

Строгий режим для `ACO_Field.blk` выдаёт **одну ожидаемую ошибку**: `distancePos` на верхнем уровне (tier B). Почему он оставлен и как его убрать — см. [PARAMETERS.md](docs/PARAMETERS.md#tier-b).

## Документация

- [docs/GEOMETRY.md](docs/GEOMETRY.md) — геометрия и дизайн-решения.
- [docs/PARAMETERS.md](docs/PARAMETERS.md) — каждый использованный параметр, его источник и значение.
- [docs/BALLISTICS.md](docs/BALLISTICS.md) — таблица техники и баллистических профилей (`bulletType`, `speed`).
- [docs/TEST_PLAN.md](docs/TEST_PLAN.md) — план проверки в игре и формат скриншотов для правок.
- [docs/EXPERIENCE.md](docs/EXPERIENCE.md) — накопленные уроки.

## Ограничения

- Только штатный механизм пользовательских прицелов. Никаких оверлеев, инжекторов, записи в память.
- В файлах нет ни одного `bulletType`/`speed`: шкала дальности в Field строится игрой для выбранного снаряда.
- Дальномерный клин Field предполагает высоту цели 2.5 м — это допущение, а не игровые данные.
