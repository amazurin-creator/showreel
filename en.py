"""Английская версия: build.py пишет index.html, этот словарь переводит его в en.html.
Новая строка на сайте → пара сюда, иначе build.py упадёт на кириллице."""
import re

T = {
    # шапка
    'lang="ru"': 'lang="en"',
    '<a class="lang" href="en.html">EN</a>': '<a class="lang" href="./">RU</a>',
    'Артём Мазурин — ИИ-видео и креативы': 'Artem Mazurin — AI video and ad creatives',
    'ИИ-ролики, генерация персонажей, статика и инфлюенс-маркетинг под ключ.': 'AI ad videos, character generation, static ads and end-to-end influencer marketing.',
    'Портфолио': 'Portfolio',
    'Делаю рекламу<br>с&nbsp;<span>ИИ</span>: ролики, персонажей, статику': 'I make ads<br>with&nbsp;<span>AI</span>: videos, characters, statics',
    'Артём Мазурин. Сценарий, генерация героев и сцен, анимация, голос, монтаж. И блогеры под ключ: от первого сообщения до опубликованного рилса.':
        'Artem Mazurin. Script, characters and scenes, animation, voice, editing. Plus creator partnerships end to end: from the first message to the published reel.',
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
    'Напишите, обсудим: ролики, статика, персонажи или запуск блогеров.': 'Get in touch: videos, statics, characters or a creator campaign.',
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
    'AWIO · реклама для LAG': 'AWIO · ads for LAG',
    '2025, работал дизайнером креативов. Цифр по этим кампаниям у меня нет, поэтому здесь только сами ролики. Реклама приложения по профессиональному английскому: каждая профессия — свой персонаж и своя боль. Каждый ролик локализован на испанский, португальский и турецкий, часть — на японский.':
        '2025, as a creative designer. I don’t have the numbers for these campaigns, so only the videos are here. Ads for an app teaching English for professionals: each profession gets its own character and its own pain point. Every video is localized into Spanish, Portuguese and Turkish, some into Japanese.',
    'AWIO · бортпроводница': 'AWIO · flight attendant',
    'Реклама приложения по авиационному английскому. Персонаж, сцена и голос сгенерированы.': 'Ad for an aviation English app. Character, scene and voice are all generated.',
    'ИИ-видео · голос · локализация': 'AI video · voice · localization',
    'AWIO · пилот': 'AWIO · pilot',
    'Кабина, техническая документация, крупные планы. Версии на ES, PT, TR.': 'Cockpit, technical documentation, close-ups. ES, PT, TR versions.',
    'AWIO · IT-специалист': 'AWIO · IT specialist',
    'Офис, коллега через плечо, хук про технический английский.': 'Office, a colleague over the shoulder, a hook about technical English.',
    'AWIO · моряк': 'AWIO · seafarer',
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
    'Efaga · «Банда холодильника»': 'Efaga · “The Fridge Gang”',
    'Мультфильм на 52 секунды: еда в холодильнике плетёт заговор против приложения. Четыре говорящих персонажа, свои голоса, живые экраны приложения.':
        'A 52-second cartoon: the food in the fridge plots against the app. Four talking characters, each with its own voice, real app screens.',
    'Efaga · «Колени» для 45+': 'Efaga · “Knees” for 45+',
    'Pixar-драма: врач, дочь с тростью, свадьба. Героиня меняется без подписи «до/после» — по правилам Meta.':
        'A Pixar-style drama: the doctor, a daughter with a cane, a wedding. The heroine changes without a before/after caption, per Meta’s rules.',
    'Efaga · Эфи и пицца': 'Efaga · Efi and the pizza',
    'Персонаж говорит в камеру с синхроном губ, дальше настоящее приложение в телефоне.': 'The character talks to camera with lip-sync, then the real app on a phone.',
    'Efaga · скетч в фитнес-кафе': 'Efaga · fitness café sketch',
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
    'Рилс блогера': 'Creator reel', 'просмотров': 'views', 'за 1000': 'per 1,000',
    'авиация': 'aviation', 'медицина': 'medicine', 'штурман балкера': 'bulk carrier navigator', 'кардиология': 'cardiology',
    'бортпроводница': 'flight attendant', 'пилот': 'pilot', 'медсестра': 'nurse', 'студентка-медик': 'medical student', 'операционная': 'OR nurse',
    # общее
    'Смотреть: ': 'Watch: ', 'Артём Мазурин': 'Artem Mazurin',
    'за штуку': 'each', 'Закрыть': 'Close',
}


def to_en(ru):
    s = ru
    for k in sorted(T, key=len, reverse=True):
        s = s.replace(k, T[k])
    s = s.replace('«', '“').replace('»', '”')
    s = re.sub(r'Ещё (\d+) роликов', r'\1 more videos', s)
    s = re.sub(r'(\d),(\d{1,2})(?!\d)', r'\1.\2', s)           # 2,3% → 2.3%
    s = re.sub(r'(\d)[ \u00a0\u202f](\d{3})(?!\d)', r'\1,\2', s)  # 223 254 → 223,254
    s = re.sub(r'(\d),(\d\d)\dK<', r'\1.\2M<', s)                     # 1,170K → 1.17M
    left = sorted(set(re.findall(r'[А-Яа-яЁё][^<>"]{0,40}', s)))
    if left:
        raise SystemExit('Нет перевода:\n' + '\n'.join(left))
    return s
