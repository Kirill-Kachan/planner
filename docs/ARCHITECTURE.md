# ARCHITECTURE

## Схема
Пользователь (iPhone, PWA) → `index.html` (UI + логика) → `localStorage['pln6']`
Выкладка: Claude → GitHub (`Kirill-Kachan/planner`, ветка `main`) → Netlify (автодеплой 30–60 с) → https://planner-go.netlify.app/

## Стек
| Слой | Решение |
|---|---|
| Фронтенд | Один файл `index.html`, ванильный JS, без сборки |
| Стили | CSS-переменные на `body`, 6 тем через `data-theme` и `data-wall` |
| Бэкенд / БД | Нет. `localStorage`, ключ `pln6` (pln1–5 читаются, только если `pln6` нет) |
| Офлайн | Файл `sw.js` (кэш `pln-v5`): страница — сеть до 3,5 с, иначе кэш; остальное — кэш + фоновое обновление |
| Иконка/манифест | PNG и manifest как data URI внутри файла |
| Деплой | GitHub → Netlify (непрерывный деплой из `main`) |
| Внешнее | погода (Open-Meteo), город (BigDataCloud) |

## Структура репозитория
```
index.html   всё приложение
sw.js        service worker (офлайн)
README.md
CLAUDE.md    инструкции для Claude
docs/        PRD, ARCHITECTURE, RULES, DESIGN, TASKS, MEMORY
```

## Ключевые функции в index.html
- Состояние: объект `A`; `loadState` / `saveState` / миграции.
- Рендер: `render`, `renderNav`, `pgTasks`, `pgWorkouts`, `pgAuto`, `pgMemos`, `pgPay`, `pgReport`, `pgSettings`. В начале каждого `render()` — `chSyncAll()` и `exMigrate()`.
- Тренировки: `openWorkoutForm`, `saveWorkout`, `groupExs`, `totalReps`, `fmtEx`, `fmtExPrev`, `exVol`, `wVol`.
- Резерв: `exportBackup`, `importBackup`, `addOldWorkouts` (только добавляет).
- Даты: `today()`, `addDays(n, база?)`, `getWeekDates()`, `getMondayOf()` — только локальное время.
- Форма тренировки: блок = упражнение + список подходов `{r,w}`; `exToBlock` / `blockToEx` переводят в форматы хранения (одна запись на упражнение, даже при разных повторах и весе).
- Долгое нажатие: атрибуты `data-del="тип:id"` + `data-grp`; удаление и перетаскивание (`LP_MOVE`).
- Перенос в цепочку: `lpMerge`; свайпы и выделение — `lpSwipeBegin`, `lpSelect`, `lpClear`.
- Доска цепочек (`#chv`): `chLayout`, `chRender`, `chBind`, `chBar`, `chEdge`, `chCarryEnd`, `chLinkTap` («Связь»), `chFin` («Готово»).
- «Жду ответа» ⇄ доска: `chSyncAll`, `wtToSteps`, `stepToWt`; спор решает метка времени `u`.
- База упражнений: `allExNames`, `exKey`, `exCanon`, `exMigrate`; «барабан» — `exWhOpen/Fill/Scr/Ok/Close`.
- Свёрнутая тренировка: `updateWkPill` (`#wkPill`), `wkCommit`, `closeWorkoutForm`; черновик в `pln6_draft`.
- Платежи: `payDate`, `payOcc`, `payRepTxt`, `payRepUi`, `payPanel`, лента `#ptrack` — `payGo`, `payTr`; `fmtMoney`.
- Метрики: `wkStats`, `ringHtml`, `metricRow`.
- Мышцы: `muscleOf(название)` по ключевым словам + ручная привязка `A.exMuscle`.

## Данные (`A`)
`tasks`, `workouts`, `reminders`, `cats`, `theme`, `autoTasks`, `autoService`, `workoutTypes`, `memos`, `payments` (платежи с повтором и отметками оплаты), `waits` («Жду ответа», этапы), `exMuscle` (ручное назначение мышцы упражнению), `exBase` (упражнения, добавленные вручную), `ui` (прозрачность/размытие).

Все эти поля входят и в `saveState`, и в резервную копию (`exportBackup` / `importBackup`). Новое поле добавлять во все места сразу: `loadState`, `saveState`, `exportBackup`, `importBackup`.

Шаг цепочки `task.ch[]`: `id`, `x` текст, `d` дата, `p` родитель (0 — задача), `q[]` дополнительные стрелки, `n` заметка, `f` завершён, `w` id записи «Жду ответа», `nw` не создавать запись заново, `ox/oy` смещение, `u` время правки.
Запись `waits[]`: `id`, `who`, `what`, `stage`, `since`, `done`, `log`, `auto` (создана доской), `u`.
Платёж `payments[]`: `title`, `amount`, `date`, `rep` (none/day/week/month/year/custom), `rn` + `ru` (число и единица своего периода), `end` (повторять до, включительно), `note`, отметки оплаты. С 01.01.2027 `paid[дата]` — сумма оплаты числом (`true` у старых записей), `off` — повтор остановлен.

Отдельные ключи localStorage (в копию не входят): `pln6_draft` (черновик тренировки), `pln6_memodraft` (черновик заметки), `pln6_wx` (погода и место), `pln6_broken` (нечитаемое сохранение, если такое случилось), `pln6_bk` и `pln6_bks` (последняя копия и отсрочка напоминания, `bkRemind`), флаги разовых миграций `pln6_oct26`, `pln6_oct26c`, `pln6_exnorm1`.

Форматы упражнения:
- `{n,s,r,w}` — обычное
- `{n,s,r:[...],w,mixed:true}` — разные повторы
- `{n,s,sets:[{r,w}],mixedW:true}` — разный вес
- `{n:'Велотренажер',s,r,w}` — `r` минуты, `w` уровень сложности (`isBike`, `bikeTxt`, `bikeMigrate`); в тоннаж и повторы не входит
- `{n,ladder:N,w:0}` — лесенка (объём N×(N+1))

## Важно
- Данные PWA с домашнего экрана **отделены** от Safari. Удаление ярлыка удаляет данные.
- Вспомогательные функции — только в глобальной области (иначе «Can't find variable»).

## Сохранение (проверено 30.12.2026)
- Каждое изменение → `saveState()` → `localStorage['pln6']` на телефоне. Нет места — сообщение, а не молчание.
- Копия: «Настройки → Резервная копия → Скачать копию» → файл `planner-backup-ГГГГММДД.json`; возврат — «Восстановить из файла», старые копии подходят.
- Notion удалён полностью: код, ключ и настройки. Копию старого вида с полем `notion` приложение читает, поле пропускает.
- Служебные ключи: `pln6_bk` последняя копия, `pln6_bk0` отметка первого запуска, `pln6_bks` отложено до, `pln6_bkoff` напоминание выключено.
- Тема: `A.theme` = `w1…w4 | night | day | auto`, `A.ui` = `{glass, blur, last}`. Незнакомая тема → `w1` (светлая → `day`).
