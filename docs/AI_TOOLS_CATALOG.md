# Каталог AI- и design-инструментов NULLARCH

**Проверено:** 2026-12-14  
**Область:** NULLARCH Android launcher и Nullarch_market (React/Vite storefront + admin, Medusa backend).

Каталог — реестр кандидатов, а не список уже установленных зависимостей. Перед добавлением runtime-пакета проверяем конкретный сценарий, размер бандла, совместимость и мобильную производительность. Не устанавливать все инструменты пакетом.

## Приоритет внедрения

| Приоритет | Инструмент | Роль | Решение |
|---|---|---|---|
| P0 | [Impeccable](https://github.com/pbakaus/impeccable) | Дизайн-навыки для coding agents: polish, critique, audit | Первый кандидат для аудита интерфейса магазина и админки |
| P0 | [Hallmark](https://github.com/nutlope/hallmark) | Skill для получения более осмысленного UI вместо шаблонного AI-дизайна | Использовать при следующем редизайне storefront; проверить сетевые функции и инструкции skill |
| P1 | [Anthropic Skills](https://github.com/anthropics/skills) | Примеры и спецификации skills для агентов: код, дизайн, документы | Библиотека образцов; выбирать отдельные skills, не подключать весь набор вслепую |
| P1 | [Diagram Design](https://github.com/cathrynlavery/diagram-design) | Генерация брендированных SVG/HTML-диаграмм | Использовать для архитектурных схем, потоков заказов и документации |
| P1 | [Penpot](https://github.com/penpot/penpot) | Open-source дизайн-платформа и handoff через MCP | Кандидат для редактируемых макетов; доступен hosted Penpot MCP |
| P2 | [Motion](https://github.com/motiondivision/motion) | Анимации React/JS/Vue; преемник Framer Motion | Подходит React storefront/admin, только для конкретных переходов и микровзаимодействий |
| P2 | [Anime.js](https://github.com/juliangarnier/anime) | Анимация CSS/SVG/DOM/Canvas/WebGL, есть визуальный редактор | Кандидат для точечной анимации WebGL/Three.js и графики; сравнить с текущими средствами |
| P2 | [Lenis](https://github.com/darkroomengineering/lenis) | Плавная прокрутка поверх нативного scroll | Только для длинной прокручиваемой editorial-страницы; не включать глобально в мобильный интерфейс |
| P3 | [HyperFrames](https://github.com/heygen-com/hyperframes) | HTML-сцены → детерминированный MP4, workflow для AI-агентов | Отдельный инструмент для рекламных/демо-роликов; не runtime-зависимость сайта или приложения |

## Совместимость с текущими репозиториями

### NULLARCH — Android launcher

Текущая основа: Android Gradle Plugin + Kotlin, центральная 3D-сцена находится в локальном HTML/Three.js внутри WebView.

- **Impeccable / Hallmark / Anthropic Skills:** применимы на этапе разработки интерфейса как инструкции coding agent; не попадают в APK.
- **Diagram Design:** подходит для схем архитектуры, состояний ядра и жестов; результат — отдельный HTML/SVG-файл.
- **Anime.js:** потенциально применим к DOM/SVG/Canvas и WebGL-объектам; проверять на реальном Android WebView и не дублировать Three.js-анимационный цикл.
- **Motion:** не является библиотекой для нативных Kotlin View; имеет смысл только в отдельном React/JS интерфейсе, которого в текущем Android Gradle модуле не обнаружено.
- **Lenis:** не подходит к полноэкранной интерактивной сцене с отключённым нативным scroll; не внедрять в launcher.
- **Penpot:** подходит для проектирования интерфейса и дизайн-токенов, не является runtime-библиотекой.
- **HyperFrames:** подходит для демонстрационных видео, не для рендеринга сцены внутри APK.

### Nullarch_market — интернет-магазин одного владельца

Проверенная основа: React 18 + Vite в storefront и admin; backend — Medusa 2.x с остаточной Mercur-зависимостью, которую планируется удалить.

- **Impeccable + Hallmark:** наиболее прямое соответствие React-интерфейсу; использовать как design-review workflow, не как production dependencies.
- **Motion:** совместим с React по модели интеграции; рассматривать после определения конкретных переходов и проверки React 18 / bundle impact.
- **Lenis:** технически применим к storefront, но не включать по умолчанию; сохранить нативную прокрутку, доступность, якоря и поведение мобильных браузеров.
- **Anime.js:** может применяться к SVG/DOM-иллюстрациям и отдельным интерактивным элементам; не использовать одновременно с Motion для одних и тех же элементов.
- **Diagram Design:** генерировать схемы backend, checkout, order lifecycle и deployment.
- **Penpot:** подходит для макетов storefront/admin и handoff. Старый отдельный репозиторий penpot/penpot-mcp архивирован; использовать актуальную MCP-документацию внутри основного репозитория Penpot.
- **Anthropic Skills:** использовать выборочно для повторяемых задач; skills — инструкции и ресурсы для агента, не замена тестам и ревью кода.
- **HyperFrames:** вынести в отдельный workflow производства промо-роликов и коротких демонстраций.

## Важные уточнения после проверки источников

1. Старый репозиторий [penpot/penpot-mcp](https://github.com/penpot/penpot-mcp) архивирован. Актуальная документация MCP находится в [основном репозитории Penpot](https://github.com/penpot/penpot/tree/develop/mcp); для hosted-сценария описан remote endpoint /mcp/stream.
2. Motion — актуальное имя библиотеки, ранее известной как Framer Motion. Для React импортируется из motion/react, для vanilla JS — из motion.
3. Anime.js — репозиторий автора juliangarnier/anime; текущая ветка содержит редактор анимаций. Не путать с форками и сторонними зеркалами.
4. HyperFrames требует Node.js 22.19+ и FFmpeg для CLI-сценария. Это не часть текущего Android/магазинного runtime.
5. Визуальные счётчики звёзд со скриншотов не фиксируются как критерий качества: они меняются и не доказывают пригодность инструмента.

## Правила внедрения

- Сначала определить один конкретный экран/задачу, затем выбрать один инструмент.
- Skills проверять по содержимому, разрешениям, сетевым вызовам и файлам, которые они изменяют.
- Runtime-библиотеки добавлять только в соответствующий workspace и фиксировать точную версию в lock-файле.
- Для NULLARCH проверять APK на Android WebView и целевом GPU; учитывать ограниченный бюджет кадров/памяти.
- Для Nullarch_market запускать typecheck, lint и production build после изменений.
- Не подключать Motion и Anime.js одновременно для одной и той же анимации без измеримой причины.
- Не использовать Lenis для глобального перехвата touch-scroll в мобильном магазине или launcher.
- После каждого внедрения записывать экран, причину, размер/влияние на bundle, результат теста и способ отката.


## Ранее собранные кандидаты (сохранённый backlog)

Эти позиции были зафиксированы в предыдущих исследованиях и сохраняются в каталоге. Их текущие версии и совместимость в рамках этой проверки заново не подтверждались.

| Направление | Инструменты | Роль / статус |
|---|---|---|
| Постоянный AI-помощник | Hermes Agent | Приоритетный кандидат для памяти и повторного использования skills |
| AI-команда / агент-разработчик | Argus, Goose, Crush | Кандидаты на агентные рабочие процессы; Goose и Crush частично пересекаются |
| Планирование изменений | Plandex | Планирование многофайловых изменений |
| Проверка и исследование | AutoResearch, Multi | Кандидаты для исследовательских и проверочных циклов; связка Argus + AutoResearch ранее отмечалась как концепция, а не готовая интеграция |
| UI/UX и визуальный аудит | Taste Skill, UI/UX Pro Max | Предыдущие кандидаты для дизайн-процесса |
| Браузерная автоматизация | Stagehand | Автоматизация действий и проверки веб-интерфейсов |
| Работа с кодовой базой | GitIngest, MCP-Use, GitButler | Анализ репозитория, MCP-интеграции и управление изменениями |
| Инференс / модели | SGLang, FreeToken | Кандидаты для изучения serving/inference |
| Графика и интерактив | Laya | Кандидат для интерактивной графики |
| Перенос интерфейсов | AI Website Cloner | Кандидат для исследования переноса/референсного воспроизведения сайтов |

Новые инструменты из текущей подборки добавлены выше. Все позиции остаются кандидатами до проверки исходного кода, лицензии, активной поддержки, безопасности и конкретного сценария применения.

## Источники

- HyperFrames: https://github.com/heygen-com/hyperframes
- Penpot MCP: https://github.com/penpot/penpot/tree/develop/mcp
- Anthropic Skills: https://github.com/anthropics/skills
- Hallmark: https://github.com/nutlope/hallmark
- Impeccable: https://github.com/pbakaus/impeccable
- Diagram Design: https://github.com/cathrynlavery/diagram-design
- Motion: https://github.com/motiondivision/motion
- Lenis: https://github.com/darkroomengineering/lenis
- Anime.js: https://github.com/juliangarnier/anime
