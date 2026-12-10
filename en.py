"""Английская версия: build.py пишет index.html, этот словарь переводит его в en.html.
Новая строка на сайте → пара сюда, иначе build.py упадёт на кириллице."""
import re

T = {
    # шапка
    'lang="ru"': 'lang="en"',
    '<a class="lang" href="en.html">EN</a>': '<a class="lang" href="./">RU</a>',
    'Портфолио': 'Portfolio',
    'обновлено в декабре 2026': 'updated December 2026',
    'Артём Мазурин — ИИ-реклама, автоматизации и продукты': 'Artem Mazurin — AI ads, automation and products',
    'ИИ-реклама, автоматизации маркетинга, SEO и поддержки, блогеры под ключ.': 'AI ads, automation for marketing, SEO and support, end-to-end creator partnerships.',
    'Делаю рекламу, автоматизации и&nbsp;продукты с&nbsp;<span>ИИ</span>': 'I build ads, automations and&nbsp;products with&nbsp;<span>AI</span>',
    'Артём Мазурин. Был креативным продюсером и вёл команду: от идеи и брифа до готового ролика. Сам генерирую героев и сцены, анимирую, озвучиваю и монтирую. Строю ИИ-инструменты для маркетинга, SEO, контента и поддержки. Блогеры — под ключ, от первого сообщения до опубликованного рилса.':
        'Artem Mazurin. I worked as a creative producer and led the team from idea and brief to the finished video. I generate characters and scenes, animate, voice and edit myself. I build AI tools for marketing, SEO, content and support. Creator partnerships end to end, from the first message to the published reel.',
    'ИИ-роликов, включая локализации': 'AI videos, including localized versions',
    'от $0,7': 'from $0.7',
    'генерация одного ролика': 'to generate one video',
    '&nbsp;тыс.</b>просмотров у рилсов блогеров': 'K</b>views on creator reels',
    'за 1000 просмотров у блогеров': 'per 1,000 views on creator reels',
    '>Результаты<': '>Results<', '>Персонажи<': '>Characters<', '>Статика<': '>Statics<', '>Блогеры<': '>Creators<',
    'Написать в Telegram': 'Message me on Telegram',
    'CTR моих креативов в Meta, рынок около 1%': 'CTR on my Meta creatives, market is about 1%',
    'от $0,5': 'from $0.5',
    '&nbsp;млн</b>просмотров у рилсов блогеров': 'M</b>views on creator reels',
    '&nbsp;млн</b>просмотров': 'M</b>views',
    'Банда холодильника': 'The Fridge Gang', 'Колени': 'Knees',
    'Есть задача?': 'Have a project?',
    'Напишите, обсудим: реклама с ИИ, автоматизация, продукт или запуск блогеров.': 'Get in touch: AI ads, automation, a product or a creator campaign.',
    '>Написать<': '>Message me<',
    # результаты
    'Что лучше всего отработало в рекламе': 'What performed best in paid ads',
    'Креативы с лучшими цифрами в Meta Ads: Facebook и Instagram, iOS, США, Канада и Великобритания, оптимизация на установки.':
        'Creatives with the best numbers in Meta Ads: Facebook and Instagram, iOS, US, Canada and UK, optimized for installs.',
    'Ролик «#1 mistake», женская версия': 'Video “#1 mistake”, women’s version',
    'Ролик «#1 mistake»': 'Video “#1 mistake”',
    'установка дешевле в 2,5 раза': '2.5× cheaper install',
    '47% смотрят дольше 3 секунд': '47% watch past 3 seconds',
    '46% смотрят дольше 3 секунд': '46% watch past 3 seconds',
    'больше всего установок в кампании': 'most installs in the campaign',
    'Лучший креатив кампании по цене установки.': 'The campaign’s best creative by cost per install.',
    'Баннер «Tap your goal weight»': 'Banner “Tap your goal weight”',
    'Баннер «Snap your plate. Efi finds the grams»': 'Banner “Snap your plate. Efi finds the grams”',
    'втрое выше рынка': '3× the market average', 'вдвое выше рынка': '2× the market average',
    'больше всего кликов': 'most clicks',
    'Главная статика: больше всего показов и кликов.': 'The lead static: most impressions and clicks.',
    'Самый высокий CTR среди роликов.': 'Highest CTR among the videos.',
    'Вторая по силе статика.': 'The second-strongest static.',
    'средний CTR по ссылке у всех моих креативов': 'average link CTR across all my creatives',
    'типичный CTR в Meta около 1%': 'a typical Meta CTR is about 1%',
    'досматривают первые 3 секунды лучшего ролика': 'watch past the first 3 seconds of the best video',
    'хорошим считается 25–30%': '25–30% is considered good',
    'дешевле установка с ролика, чем со статики': 'cheaper install from video than from static',
    'в одной кампании': 'in the same campaign',
    'за 1000 просмотров у лучшего рилса блогера': 'per 1,000 views on the best creator reel',
    ' тыс. просмотров за': 'K views for',
    'Реклама — ноябрь 2026, Meta Ads Manager, абсолютные цифры не раскрываю. Блогеры — просмотры на 10 декабря 2026.':
        'Ads: November 2026, Meta Ads Manager; absolute numbers are confidential. Creators: views as of December 10, 2026.',
    # AWIO
    'Архив 2025 · AWIO, реклама для LAG': 'Archive 2025 · AWIO, ads for LAG', 'AWIO, 2025': 'AWIO, 2025',
    '2025, работал дизайнером креативов. Цифр по этим кампаниям у меня нет, поэтому здесь только сами ролики. Реклама приложения по профессиональному английскому: каждая профессия — свой персонаж и своя боль. Каждый ролик локализован на испанский, португальский и турецкий, часть — на японский.':
        '2025, as a creative designer. I don’t have the numbers for these campaigns, so only the videos are here. Ads for an app teaching English for professionals: each profession gets its own character and its own pain point. Every video is localized into Spanish, Portuguese and Turkish, some into Japanese.',
    'Бортпроводница': 'Flight attendant',
    'Реклама приложения по авиационному английскому. Персонаж, сцена и голос сгенерированы.': 'Ad for an aviation English app. Character, scene and voice are all generated.',
    'ИИ-видео · голос · локализация': 'AI video · voice · localization',
    'Пилот': 'Pilot',
    'Кабина, техническая документация, крупные планы. Версии на ES, PT, TR.': 'Cockpit, technical documentation, close-ups. ES, PT, TR versions.',
    'IT-специалист': 'IT specialist',
    'Офис, коллега через плечо, хук про технический английский.': 'Office, a colleague over the shoulder, a hook about technical English.',
    'Моряк': 'Seafarer',
    '«Он знает, что делать, но не может сказать». Индустриальная сцена, эмоция крупным планом.': '“He knows what to do but can’t say it.” Industrial scene, emotion in close-up.',
    'Авиатехник': 'Aircraft mechanic', 'Ангар, турбина, сигнальный жилет.': 'Hangar, turbine, hi-vis vest.',
    'Учитель': 'Teacher', 'Класс, доска с формулами.': 'Classroom, a board full of formulas.',
    'Онлайн-преподаватель': 'Online tutor', 'Гарнитура, нервный урок по видеосвязи.': 'Headset, a nervous lesson over video call.',
    'Логистика': 'Logistics', 'Склад, инструкции на английском.': 'Warehouse, instructions in English.',
    '«Как Duolingo, но для профи»': '“Like Duolingo, but for pros”',
    'Финансовый английский, экран приложения в кадре.': 'Financial English, the app screen in frame.',
    '«Нет времени учиться»': '“No time to study”', 'Утро с кофе, урок с телефона.': 'Morning coffee, a lesson on the phone.',
    'Япония · врач': 'Japan · doctor', '«10 минут в день». Японская версия для медицинского английского.': '“10 minutes a day.” Japanese version for medical English.',
    'Япония · палата': 'Japan · hospital ward', 'Разговор с пациентом-иностранцем.': 'Talking to a foreign patient.',
    # Efaga
    'Efaga · реклама счётчика калорий': 'Efaga · ads for a calorie tracker',
    'Платная реклама для Meta Ads и органика для Instagram. Полный цикл: сценарий, генерация кадров, анимация, голос, синхрон губ, монтаж. Под каждым роликом — сколько стоила генерация.':
        'Paid ads for Meta and organic for Instagram. The full cycle: script, frame generation, animation, voice, lip-sync, editing. Each video shows what its generation cost.',
    '«Банда холодильника»': '“The Fridge Gang”',
    'Мультфильм на 52 секунды: еда в холодильнике плетёт заговор против приложения. Четыре говорящих персонажа, свои голоса, живые экраны приложения.':
        'A 52-second cartoon: the food in the fridge plots against the app. Four talking characters, each with its own voice, real app screens.',
    '«Колени» для 45+': '“Knees” for 45+',
    'Pixar-драма: врач, дочь с тростью, свадьба. Героиня меняется без подписи «до/после» — по правилам Meta.':
        'A Pixar-style drama: the doctor, a daughter with a cane, a wedding. The heroine changes without a before/after caption, per Meta’s rules.',
    'Эфи и пицца': 'Efi and the pizza',
    'Персонаж говорит в камеру с синхроном губ, дальше настоящее приложение в телефоне.': 'The character talks to camera with lip-sync, then the real app on a phone.',
    'Скетч в фитнес-кафе': 'Fitness café sketch',
    'Диалог двух персонажей, одни лица во всех сценах, POV-скан витрины.': 'A dialogue between two characters, consistent faces across scenes, a POV scan of the counter.',
    'Хук с ИИ-героиней у кирпичной стены на теле рабочего ролика.': 'A hook with an AI heroine at a brick wall, on the body of a proven ad.',
    '«#1 mistake» от лица Эфи': '“#1 mistake” told by Efi',
    'Говорящий персонаж и план с датой в приложении.': 'A talking character and the dated plan in the app.',
    'Новогодняя серия, версии на EN и ES.': 'New Year series, EN and ES versions.',
    'Реакция на вирусный рилс': 'Reaction to a viral reel',
    'Героиня с синхроном губ отвечает блогеру. 1,3 тыс. просмотров за сутки на аккаунте с 5 подписчиками.':
        'A lip-synced heroine replies to a creator. 1.3K views in a day on an account with 5 followers.',
    '«And now I find this?» — мужская': '“And now I find this?” — men’s',
    'A/B-версия под мужскую аудиторию.': 'A/B version for a male audience.',
    'Скетч в кафе — мужская': 'Café sketch — men’s', 'Те же сцены с другим героем.': 'The same scenes with a different lead.',
    'Шок-хук за 3 секунды, потом три фичи приложения.': 'A 3-second shock hook, then three app features.',
    'Эфи разбирает рецепт — эпизод 1': 'Efi reviews a recipe — episode 1',
    'Эфи разбирает рецепт': 'Efi reviews a recipe',
    'Серия: героиня в окошке смотрит чужой рецепт, приложение его считает.': 'A series: the heroine in a picture-in-picture watches someone’s recipe, the app counts it.',
    'Полный формат с записью экрана.': 'Full format with a screen recording.',
    'Моушн «one tap»': 'Motion “one tap”', 'Маскоты, анимация в коде, два голоса.': 'Mascots, animation in code, two voices.',
    'Превью для App Store': 'App Store preview', 'Запись экрана в рамке телефона.': 'Screen recording in a phone frame.',
    'Органика на реальной еде.': 'Organic, shot on real food.',
    'Рецепт пиццы': 'Pizza recipe', 'Органика с закадровым голосом.': 'Organic with voice-over.',
    'Короткая органика.': 'Short organic.', 'Угадайка с отсчётом.': 'A guessing game with a countdown.',
    # автоматизации
    '>Автоматизации<': '>Automation<', 'Автоматизации': 'Automation',
    'SEO-страниц на 7 языках за 3 недели': 'SEO pages in 7 languages in 3 weeks',
    'Главное из того, что я построил с ИИ: SEO, производство креативов, поддержка и контент. От идеи до продакшена делаю сам: интервью с командой, код, запуск и поддержка.':
        'The biggest things I’ve built with AI: SEO, creative production, support and content. I take them from idea to production myself: team interviews, code, launch and maintenance.',
    'Загрузка рекламы в Meta': 'Meta ad uploader',
    'Медиабайер выбирает ролик в Google Drive и группу объявлений, инструмент сам создаёт объявление на паузе: копирует тексты и настройки шаблона, перекодирует неподходящее видео. Раньше это было «скачать, залить в Ads Manager, перепечатать тексты».':
        'A media buyer picks a video in Google Drive and an ad set; the tool creates a paused ad on its own, copying the template’s copy and settings and transcoding incompatible video. It replaced “download, upload to Ads Manager, retype the copy”.',
    'каждый день у команды закупки': 'used daily by the UA team',
    'Мастерская: конвейер ИИ-блогеров': 'Atelier: an AI-creator pipeline',
    'Продюсер кидает ссылку на чужой вирусный ролик. Claude разбирает его и пишет ТЗ: сценарий под приложение и аватара, озвучку с тегами ElevenLabs, лимит 40 секунд под рекламу. Дальше задача идёт по этапам: озвучка, монтаж, готово.':
        'A producer drops a link to someone else’s viral video. Claude breaks it down and writes the brief: a script for our app and avatar, a voice-over with ElevenLabs tags, a 40-second cap for ads. The task then moves through stages: voice, edit, done.',
    'в работе у продюсеров': 'used by the producers',
    'ИИ-разбор жалоб на учебный контент': 'AI triage of learning-content reports',
    'Контекст: в приложениях профессионального английского и немецкого учат по карточкам. Карточка — фраза из реальной работы врача или пилота с пропуском, переводами на 35+ языков и озвучкой. Боль: пользователи жалуются на ошибки в карточках, жалобы копились тысячами, а вручную проверить каждую на десятках языков некому. Неисправленная ошибка бьёт по доверию к платному курсу. Решение: ИИ собирает все жалобы по одной карточке, разбирается, кто прав, и предлагает правку с обоснованием. Человек одобряет, правка уходит в базу, озвучка перегенерируется. Итог: около 1 400 карточек по 3 800 жалобам за ≈ $40, ни одной вредной правки.':
        'Context: the professional English and German apps teach with cards. A card is a phrase from a doctor’s or pilot’s real work with a gap to fill, translations into 35+ languages and audio. The pain: users report mistakes in cards, the reports piled up in the thousands, and nobody could check each one by hand across dozens of languages. An unfixed mistake undermines trust in a paid course. The fix: AI gathers all reports for a card, works out who is right and proposes an edit with reasoning. A human approves it, the edit goes into the database and the audio is regenerated. Result: about 1,400 cards from 3,800 reports for ≈ $40, with zero harmful edits.',
    'Пользователи жалуются на ошибки в карточках. ИИ группирует жалобы, предлагает правку с обоснованием, человек одобряет, правка уходит в базу и переозвучивается. Около 1 400 карточек по 3 800 жалобам за ≈ $40, ни одной вредной правки.':
        'Users report mistakes in learning cards. AI groups the reports, proposes a fix with reasoning, a human approves it, and the fix goes into the database with fresh audio. About 1,400 cards from 3,800 reports for ≈ $40, with zero harmful edits.',
    'три приложения обработаны': 'done for three apps',
    'ИИгорь: ИИ-поддержка приложений по подписке': 'AI support for subscription apps',
    'Вертикаль — EdTech: три приложения профессионального английского и немецкого по подписке, пользователи по всему миру. Боль: письма шли в три ящика на разных языках, а чтобы ответить про оплату или доступ, оператор вручную искал человека в четырёх системах: аккаунт, подписки App Store и Google Play, Stripe, Paddle. Теперь ИИгорь каждый час забирает новые письма, сам находит пользователя везде, ставит диагноз и пишет ответ на языке клиента с переводом на русский. Простые случаи вроде отмены подписки и возврата закрывает сам, остальное оператор проверяет в панели и отправляет одной кнопкой.':
        'Vertical: EdTech, three subscription apps for professional English and German with users worldwide. The pain: emails landed in three inboxes in many languages, and to answer a billing or access question the operator had to look the user up by hand in four systems: the account, App Store and Google Play subscriptions, Stripe, Paddle. Now the agent pulls new emails every hour, finds the user everywhere on its own, diagnoses the issue and drafts a reply in the customer’s language with a Russian translation. Simple cases like a cancellation or a refund it closes itself; the rest the operator reviews in a panel and sends with one click.',
    'Читает обращения в поддержку, собирает данные пользователя из всех систем (аккаунт, оплаты, подписка) и готовит ответ по базе знаний. Оператор проверяет и отправляет.':
        'Reads support requests, pulls the user’s data from every system (account, payments, subscription) and drafts a reply from the knowledge base. An operator checks it and sends.',
    'в работе у поддержки': 'used by the support team',
    'Локализация роликов CapCut': 'CapCut video localizer',
    'Дизайнер собирает ролик один раз. Приложение копирует проект CapCut на 20–40 языков, переводит титры с сохранением стилей и подгоняет шрифт, чтобы строки не рвались.':
        'A designer builds a video once. The app copies the CapCut project into 20–40 languages, translates captions while keeping their styles, and fits the font so lines don’t break.',
    'у дизайнеров': 'used by the designers',
    'Поиск блогеров и CRM': 'Creator search and CRM',
    'Apify выгружает профили по хэштегам и нишам, фильтр отсеивает агрегаторы и ИИ-каналы. CRM в Google Таблице сама считает траты, стоимость просмотров и конверсию каждой партии поиска. 300+ первых касаний, 45 сделок.':
        'Apify pulls profiles by hashtag and niche; a filter drops aggregators and AI channels. A Google Sheets CRM tracks spend, cost per view and the conversion of every search batch on its own. 300+ first contacts, 45 deals.',
    'веду сам': 'run by me',
    'Плагины Figma для локализации': 'Figma localization plugins',
    'Перевод баннеров и скриншотов App Store на 40+ языков прямо в Figma, с подгонкой длины текста под макет.':
        'Translates banners and App Store screenshots into 40+ languages right inside Figma, fitting text length to the layout.',
    'SEO на автопилоте: 80 страниц за 3 недели': 'SEO on autopilot: 80 pages in 3 weeks',
    'Веду SEO сайтов приложений с 23 ноября. Ключи подбираются автоматически: темы из каталога курсов, частотность, очередь. Статья делается одной командой: факты из первоисточников, черновик, проверка агентом-редактором, обложка, вёрстка, pull request. Дальше Search Console и скрипт, который меряет путь «показ → клик → переход в стор». Без шаблонного спама: в каждой статье живые примеры из приложения.':
        'I’ve run SEO for the app websites since November 23. Keywords are picked automatically: topics from the course catalog, search volume, a queue. An article takes one command: facts from primary sources, draft, review by an editor agent, cover, layout, pull request. Then Search Console and a script that measures the path “impression → click → store visit”. No templated spam: every article has real examples from the app.',
    'Search Console API': 'Search Console API', '80 страниц на 7 языках': '80 pages in 7 languages',
    'Одна команда: тема из очереди, факты из первоисточников, черновик, проверка отдельным агентом-редактором, вёрстка, pull request. Без шаблонного спама: в каждой статье примеры из приложения.':
        'One command: topic from the queue, facts from primary sources, draft, review by a separate editor agent, layout, pull request. No templated spam: every article has real examples from the app.',
    'агенты': 'agents', 'с ноября 2026': 'since November 2026',
    'Corkboard: отчёты по ссылке': 'Corkboard: reports as links',
    'Внутренний хостинг HTML-страниц. Claude публикует отчёт или план одной командой, коллеги открывают по ссылке под рабочим аккаунтом.':
        'Internal hosting for HTML pages. Claude publishes a report or plan with one command; colleagues open it by link with their work account.',
    'в работе у команды': 'used by the team',
    'Мониторинг релизов': 'Release monitoring',
    'GitHub Actions следят за выходом новых версий в App Store, ИИ пишет понятный changelog из коммитов и отправляет в Telegram.':
        'GitHub Actions watch for new App Store versions; AI writes a readable changelog from the commits and posts it to Telegram.',
    'работает по расписанию': 'runs on a schedule',
    # персонажи
    'Генерация персонажей': 'Character generation',
    'Главное в ИИ-видео — чтобы герой оставался одним человеком во всех кадрах. Сначала лист персонажа, потом от него каждая сцена.':
        'The key to AI video is keeping the character the same person in every shot. First a character sheet, then every scene is built from it.',
    'Лист персонажа: пять ракурсов одного человека. От него строятся все сцены': 'Character sheet: five angles of one person. Every scene is built from it',
    'за весь лист': 'for the whole sheet',
    'Мастер-кадр лица': 'Master face shot', 'Кадр под синхрон губ': 'Frame for lip-sync',
    'Герой хука': 'Hook hero', 'Мужская версия': 'Men’s version', 'Примерочная': 'Fitting room', 'Зал': 'Gym',
    'Раскадровки и наклейки': 'Storyboards and stickers',
    'Раскадровка: одни и те же лица в трёх сценах': 'Storyboard: the same faces across three scenes',
    'Раскадровка для двух аудиторий': 'Storyboard for two audiences',
    'Первая версия персонажа': 'First version of the character',
    '99 наклеек еды для интерфейса, ≈ $0,1 за штуку': '99 food stickers for the UI, ≈ $0.1 each',
    # статика
    'Баннеры для Meta Ads в форматах 4:5 и 9:16. Маскот, иллюстрации еды, реальные экраны приложения. Свёрстаны в коде, поэтому новая версия или язык стоят $0.':
        'Banners for Meta Ads in 4:5 and 9:16. Mascot, food illustrations, real app screens. Built in code, so a new version or language costs $0.',
    'Ещё баннеры, нативные форматы и App Store': 'More banners, native formats and App Store',
    'Нативные форматы': 'Native formats', 'Страница в App Store': 'App Store page',
    'Рекламный баннер': 'Ad banner', 'Нативный баннер': 'Native banner', 'Скриншот App Store': 'App Store screenshot',
    # блогеры
    'Блогеры под ключ': 'Creator partnerships, end to end',
    'Рилсы для EdTech-приложений по медицинскому и авиационному английскому. Весь цикл на мне: поиск и отбор авторов, первый контакт и вся переписка, переговоры о цене и правах, идея ролика под аудиторию блогера, план и бриф, сценарий, ревью черновиков, правки и монтаж, публикация в коллаборации, оплата и аналитика.':
        'Reels for EdTech apps teaching medical and aviation English. I own the whole cycle: finding and vetting creators, first contact and all communication, negotiating price and usage rights, the video idea for the creator’s audience, plan and brief, script, draft reviews, revisions and editing, collab publishing, payment and analytics.',
    'опубликованных рилсов': 'published reels', 'языков': 'languages', 'бюджет': 'budget',
    '&nbsp;тыс.</b>просмотров': 'K</b>views',
    'Ещё интеграции': 'More integrations',
    'Рилс блогера': 'Creator reel', 'просмотров': 'views', 'за 1000 просмотров': 'per 1,000 views', 'за 1000': 'per 1,000',
    'авиация': 'aviation', 'медицина': 'medicine', 'штурман балкера': 'bulk carrier navigator', 'кардиология': 'cardiology',
    'бортпроводница': 'flight attendant', 'пилот': 'pilot', 'медсестра': 'nurse', 'студентка-медик': 'medical student', 'операционная': 'OR nurse',
    # общее
    'Смотреть: ': 'Watch: ', 'Артём Мазурин': 'Artem Mazurin',
    'за штуку': 'each', 'Закрыть': 'Close', 'Почта скопирована ✓': 'Email copied ✓',
}


def to_en(ru):
    s = ru
    for k in sorted(T, key=len, reverse=True):
        s = s.replace(k, T[k])
    s = s.replace('«', '“').replace('»', '”')
    s = re.sub(r'Ещё (\d+) роликов', r'\1 more videos', s)
    s = re.sub(r'Ещё (\d+) инструментов', r'\1 more tools', s)
    s = re.sub(r'(\d),(\d{1,2})(?!\d)', r'\1.\2', s)           # 2,3% → 2.3%
    s = re.sub(r'(\d)[ \u00a0\u202f](\d{3})(?!\d)', r'\1,\2', s)  # 223 254 → 223,254
    s = re.sub(r'(\d),(\d\d)\dK<', r'\1.\2M<', s)                     # 1,170K → 1.17M
    left = sorted(set(re.findall(r'[А-Яа-яЁё][^<>"]{0,40}', s)))
    if left:
        raise SystemExit('Нет перевода:\n' + '\n'.join(left))
    return s
