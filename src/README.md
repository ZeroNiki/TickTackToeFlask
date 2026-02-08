# TickTackToe с алгоритмом MiniMax

## PreInstall
### Зависимости
- `venv`
- `flask`
- `flasgger`

## Install
### Скрипт
```sh
chmod +x *.sh
```

```
./start.sh
```

### В ручную
```
python3 -m venv venv
```

```
source ./venv/bin/activate
```

```
pip3 install -r requirements.txt
```

```
python3 ./app/app.py
```

## Структура проекта
```
[ Клиент / Web API ]
       |
       | JSON / HTTP (REST)
       v
[ Web Layer ]  <-- mapper dto <-> domain
   - route/route.py
   - model/game.py
   - mapper/mapper.py
   - module/module.py
       |
       v
[ Domain Layer ]  <-- бизнес-логика
   - model/game.py
   - model/board.py
   - service/minimax.py
   - service/game_service.py
       |
       v
[ DI Layer ] (dependency injection)
   - di/container.py  # создаёт singleton репозиторий + сервис
       |
       v
[ Datasource Layer ]
   - model/entity.py
   - mapper/mapper.py
   - repository/repository.py
```

<br>

![pic](pic/structure.png)

<br>

Или так:
```
Client (Browser / Postman)
    │
    ▼
 Web Layer
(routes, mapper, DTO)
    │
    ▼
 Domain Layer
(Game, GameBoard, MiniMax)
    │
    ▼
 Datasource Layer
(Repository, Entity, Mapper)
    ▲
    │
 DI Layer
(Container: singleton, репозиторий, сервис)
```

### Как работает логика?
- Игрок делает ход (отправляет в web слой).
- web слой вызывает `domain.service.get_next_move()`.

- Сервис:
    - Проверяет, не нарушены ли правила (`validate_board`).
    - Ставит ход игрока на поле (`game.board`).
    - Рассчитывает ход компьютера через minimax.
    - Возвращает обновлённое поле.
    - web слой возвращает JSON клиенту.
    - datasource сохраняет текущее состояние игры, чтобы потом можно было получить по UUID.

### *Domain*
- *Domain* = бизнес-логика (игровое поле, проверка победы, алгоритм Минимакс).

Состоит из:
- *model* - Game с UUID + GameBoard .
- *service* - Интерфейс + Minimax алго.

#### model/board.py - GameBoard
- Хранит текущее состояние поля (матрица 3x3 с 0,1,2).
Методы:
    - `get_possible_moves()` — возвращает список пустых клеток.
    - `check_game_over()` — проверяет, есть ли победитель или ничья.
    - `validate_board(prev, player)` — проверяет, что игрок не подменил прошлые ходы.

Пример:
```json
{
    [1, 0, 0],
    [0, 2, 0],
    [0, 0, 0]
}
```

#### model/game.py - Game
Представляет текущую игру, включая:
- UUID игры (id) — уникальный идентификатор каждой игры.
- Объект GameBoard (board) — состояние игрового поля.
- Текущий игрок (по очереди ходит 1 или 2).

#### service/minimax.py - MiniMax
- Интерфейс сервиса, который описывает, что сервис может делать
- Сервис не хранит игры и не отвечает за сохранение данных - этим занимается `datasource`

- domain — это чистая логика игры. Она не знает ничего о Flask, JSON или HTML, но умеет делать ходы, проверять победителя и правила игры.

#### Minimax
*Minimax* — это алгоритм для игр с двумя игроками, где один игрок пытается максимизировать свой выигрыш, а другой — минимизировать этот выигрыш.

- Один игрок — MAX (обычно компьютер).
- Второй игрок — MIN (обычно человек).

И как же это работает?
А вот как друг мой:
1. Берём текущее состояние поля.
2. Проверяем: игра окончена?
    - Да - возвращаем оценку:
        - Победа MAX - +1
        - Победа MIN - -1
        - Ничья - 0
3. Генерируем все возможные ходы.
4. Для каждого хода:
    - Ставим игрока на поле.
    - Рекурсивно вызываем Minimax для следующего игрока.
    - Отменяем ход (backtracking).
5. MAX выбирает ход с максимальным значением, MIN выбирает ход с минимальным значением.

### *Datasource*
Хранение и управление данными игры.

- Содержит классы-хранилища (Repository) и сущности (Entity).
- Entity = модель данных (например, game_id + board).
- Repository = потокобезопасное хранилище (dict + Lock) с методами:
    - save(entity) — сохранить игру
    - get(game_id) — получить игру
- Часто используются мапперы (Mapper) для перевода между domain и datasource.

Domain не знает, как именно хранятся данные, datasource обеспечивает чистый доступ к данным.

### *Web*
Взаимодействие с клиентом через HTTP (REST API).

- Модели (web/model) — структуры данных для клиента (DTO).
- Мапперы (web/mapper) — перевод между *domain* и *web* (DTO <-> Domain).
- Модули / сервисы (web/module) — обертка над domain-сервисами для работы с клиентом.
- Роуты (web/route) — Flask-контроллеры, которые принимают запросы, вызывают сервисы и возвращают JSON.

Особенности:

- RESTful endpoints (`POST /game`, `GET /game/<id>`, `POST /game/<id>`).
- Формат ответа — JSON, можно улучшить визуально (`board_ascii`, структурированные поля).
- Может быть интеграция с **Swagger** для документации API.
- Обрабатывает ошибки (game not found, invalid move, board tampering).

Domain не знает про HTTP, web слой только **принимает запросы - вызывает domain - возвращает ответ клиенту**.

### *DI* aka Dependency Injection
Управлять зависимостями между объектами, чтобы их не приходилось создавать вручную в каждом месте.

- Контейнер (di/container.py) — основной класс, где создаются и хранятся singleton-экземпляры объектов:
  - Репозиторий (`Repository`) — для доступа к datasource.
  - Сервис (`GameService` / `MiniMax`) — для бизнес-логики игры.
  - (В будущем — другие сервисы, если проект расширится).
- Singleton — объект создаётся один раз и используется везде, где нужен.
- Использование: слои web и domain не создают сервисы и репозитории напрямую, а берут их из контейнера:

```python
service = Container.get_service()
repo = Container.get_repository()
```

Плюсы:
- Упрощает тестирование (можно подставлять mock).
- Централизованное управление зависимостями.
- Избегает повторного создания объектов.

DI слой — это как фабрика и "хранилище" объектов, которые нужны проекту.
