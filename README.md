## Теоретические вопрос
#1. Этапы цикла

1. Issue: постановка задач
2. Ветка: создание ветки от мейна под конкретную задачу
3. Код: написание решения, коммит и отправка на сервер
4. PR: запрос на вливание рабочей ветки в main со ссылкой на Issue
5. Ревью: проверка кода и правки при необходимости
6. Merge: слияние одобренного pr в main
7. Sync: локальный переход на main, загрузка обновлений и удаление старой локальной ветки.

#2. Роли и действия

Автор: берёт задачу, создаёт ветку, пишет и тестирует код, исправляет замечания и делает финальный merge и sync.
Ревьюер: сверяет код с задачей, ищет ошибки и слабые места, оставляет комментарии и ставит статус (request changes или approve).



#### Чек-лист выполнения

| # | Шаг цикла | Где выполнять | Отметка | Ссылка / данные |
|---|-----------|---------------|:------:|-----------------|
| 1 | Создать issue, Assignee = себя, метка `enhancement` | GitHub → Issues → New issue | [x] | issue № 1 |
| 2 | Перенести карточку issue в **In Progress** | GitHub Projects (Board) | [x] | — |
| 3 | Создать ветку `feature/guess-game` из `main` | VS Code (клик по ветке внизу) | [x] | имя ветки: feature/guess-game |
| 4 | Написать `guess.py`, проверить `print(guess_game(50, 30))`, `print(guess_game(50, 70))`, `print(guess_game(50, 50))` | VS Code + Run ▶ | [x] | имя файла: guess.py |
| 5 | Stage (`+`), Commit (`✓`, сообщение «feat: add guess_game»), Publish Branch | VS Code → Source Control | [x] | сообщение: feat: add guess_game |
| 6 | Pull Request на GitHub с `Closes #N` | GitHub → Compare & pull request | [x] | PR № 2 |
| 7 | **Approve** + **Merge pull request** | GitHub → PR | [x] | кем approved: Werst453 |
| 8 | Карточка в **Done**; переключение на `main` + **Sync Changes** | GitHub Projects + VS Code | [x] | — |
