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

### *Domain*
### *Datasource*
### *Web*
### *DI*
