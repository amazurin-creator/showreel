"""Собирает index.html и en.html (перевод — en.py). Запуск: python3 build.py"""
import html

e = html.escape


def fmt(n):
    return f'{n:,}'.replace(',', ' ')


# id, название, что это, инструменты, стоимость генерации
BEST = [  # (тип, id, название, метрики, пояснение)
    ('v', 'mistake-m', 'Ролик «#1 mistake»', ['установка дешевле в 2,5 раза', '47% смотрят дольше 3 секунд', 'больше всего установок в кампании'], 'Лучший креатив кампании по цене установки.'),
    ('i', 'm-goal', 'Баннер «Tap your goal weight»', ['CTR 3%', 'втрое выше рынка', 'больше всего кликов'], 'Главная статика: больше всего показов и кликов.'),
    ('v', 'mistake-w', 'Ролик «#1 mistake», женская версия', ['CTR 3,2%', '46% смотрят дольше 3 секунд'], 'Самый высокий CTR среди роликов.'),
    ('i', 'm-plate', 'Баннер «Snap your plate. Efi finds the grams»', ['CTR 2%', 'вдвое выше рынка'], 'Вторая по силе статика.'),
]
TOP = [
    ('lag-stewardess', 'Бортпроводница', 'Реклама приложения по авиационному английскому. Персонаж, сцена и голос сгенерированы.', 'ИИ-видео · голос · локализация'),
    ('gang', '«Банда холодильника»', 'Мультфильм на 52 секунды: еда в холодильнике плетёт заговор против приложения. Четыре говорящих персонажа, свои голоса, живые экраны приложения.', 'Nano Banana · Veo 3.1 · Kling Avatar · ElevenLabs · ≈ $13'),
    ('knees', '«Колени» для 45+', 'Pixar-драма: врач, дочь с тростью, свадьба. Героиня меняется без подписи «до/после» — по правилам Meta.', 'Nano Banana · Kling · lip-sync · ElevenLabs · ≈ $10'),
    ('w-pizza', 'Эфи и пицца', 'Персонаж говорит в камеру с синхроном губ, дальше настоящее приложение в телефоне.', 'Nano Banana · Kling · lip-sync · ElevenLabs · ≈ $2'),
    ('cafe-w', 'Скетч в фитнес-кафе', 'Диалог двух персонажей, одни лица во всех сценах, POV-скан витрины.', 'Nano Banana · Kling · ElevenLabs · ≈ $3,5'),
    ('lag-pilot', 'Пилот', 'Кабина, техническая документация, крупные планы. Версии на ES, PT, TR.', 'ИИ-видео · голос · локализация'),
    ('lag-it', 'IT-специалист', 'Офис, коллега через плечо, хук про технический английский.', 'ИИ-видео · голос · локализация'),
    ('lag-maritime', 'Моряк', '«Он знает, что делать, но не может сказать». Индустриальная сцена, эмоция крупным планом.', 'ИИ-видео · голос · локализация'),
]

LAG = [
    ('lag-mechanic', 'Авиатехник', 'Ангар, турбина, сигнальный жилет.'),
    ('lag-teacher', 'Учитель', 'Класс, доска с формулами.'),
    ('lag-online-teacher', 'Онлайн-преподаватель', 'Гарнитура, нервный урок по видеосвязи.'),
    ('lag-transport', 'Логистика', 'Склад, инструкции на английском.'),
    ('lag-duolingo', '«Как Duolingo, но для профи»', 'Финансовый английский, экран приложения в кадре.'),
    ('lag-notime', '«Нет времени учиться»', 'Утро с кофе, урок с телефона.'),
    ('lag-jp-notime', 'Япония · врач', '«10 минут в день». Японская версия для медицинского английского.'),
    ('lag-jp-doctor', 'Япония · палата', 'Разговор с пациентом-иностранцем.'),
]

EFAGA = [
    ('after30', '«After 30»', 'Хук с ИИ-героиней у кирпичной стены на теле рабочего ролика.', 'Veo 3 · ≈ $0,5'),
    ('w-mistake-efi', '«#1 mistake» от лица Эфи', 'Говорящий персонаж и план с датой в приложении.', 'Kling · lip-sync · ≈ $2'),
    ('ny-january', '«Why wait for January?»', 'Новогодняя серия, версии на EN и ES.', 'Kling · lip-sync · ≈ $2'),
    ('react', 'Реакция на вирусный рилс', 'Героиня с синхроном губ отвечает блогеру. 1,3 тыс. просмотров за сутки на аккаунте с 5 подписчиками.', '≈ $1,5'),
    ('find-m', '«And now I find this?» — мужская', 'A/B-версия под мужскую аудиторию.', '≈ $0,7'),
    ('cafe-m', 'Скетч в кафе — мужская', 'Те же сцены с другим героем.', '≈ $3,5'),
    ('find-w', '«And now I find this?»', 'Шок-хук за 3 секунды, потом три фичи приложения.', '≈ $0,7'),
    ('review-e05', 'Эфи разбирает рецепт', 'Серия: героиня в окошке смотрит чужой рецепт, приложение его считает.', '≈ $1,7'),
    ('review-e01', 'Эфи разбирает рецепт — эпизод 1', 'Полный формат с записью экрана.', '≈ $1,7'),
    ('one-tap', 'Моушн «one tap»', 'Маскоты, анимация в коде, два голоса.', '$0'),
    ('store-preview', 'Превью для App Store', 'Запись экрана в рамке телефона.', '$0'),
    ('whole-day', '«My whole day»', 'Органика на реальной еде.', '$0'),
    ('pizza-recipe', 'Рецепт пиццы', 'Органика с закадровым голосом.', '$0'),
    ('cheesecake', '«It fits»', 'Короткая органика.', '$0'),
    ('guess', '«Which one has more calories?»', 'Угадайка с отсчётом.', '$0'),
]

CHAR_TOP = [
    ('c-efi2-sheet', 'Лист персонажа: пять ракурсов одного человека. От него строятся все сцены', 'wide', '≈ $0,9 за весь лист'),
]
CHAR_SMALL = [
    ('c-efi2-face', 'Мастер-кадр лица', '≈ $0,04'),
    ('c-efi-kitchen', 'Кадр под синхрон губ', '≈ $0,06'),
    ('c-hero-shock-w', 'Герой хука', '≈ $0,06'),
    ('c-hero-shock-m', 'Мужская версия', '≈ $0,06'),
    ('c-mistake-w1', 'Примерочная', '≈ $0,06'),
    ('c-mistake-m1', 'Зал', '≈ $0,06'),
]
CHAR_MORE = [
    ('c-cafe-storyboard', 'Раскадровка: одни и те же лица в трёх сценах', 'wide', ''),
    ('c-mistake-storyboard', 'Раскадровка для двух аудиторий', 'wide', ''),
    ('c-efi1-sheet', 'Первая версия персонажа', 'wide', ''),
    ('c-stickers', '99 наклеек еды для интерфейса, ≈ $0,1 за штуку', 'wide', ''),
]

AUTO = [  # (название, что делает, стек, статус)
    ('Загрузка рекламы в Meta', 'Медиабайер выбирает ролик в Google Drive и группу объявлений, инструмент сам создаёт объявление на паузе: копирует тексты и настройки шаблона, перекодирует неподходящее видео. Раньше это было «скачать, залить в Ads Manager, перепечатать тексты».', 'Meta Marketing API · Google Drive API · Firebase', 'каждый день у команды закупки'),
    ('SEO на автопилоте: 80 страниц за 3 недели', 'Веду SEO сайтов приложений с 23 ноября. Ключи подбираются автоматически: темы из каталога курсов, частотность, очередь. Статья делается одной командой: факты из первоисточников, черновик, проверка агентом-редактором, обложка, вёрстка, pull request. Дальше Search Console и скрипт, который меряет путь «показ → клик → переход в стор». Без шаблонного спама: в каждой статье живые примеры из приложения.', 'Claude Code · агенты · Search Console API · BigQuery', '80 страниц на 7 языках'),
    ('Мастерская: конвейер ИИ-блогеров', 'Продюсер кидает ссылку на чужой вирусный ролик. Claude разбирает его и пишет ТЗ: сценарий под приложение и аватара, озвучку с тегами ElevenLabs, лимит 40 секунд под рекламу. Дальше задача идёт по этапам: озвучка, монтаж, готово.', 'Claude API · Apify · Firebase', 'в работе у продюсеров'),
    ('ИИ-проверка учебных карточек', 'Пользователи жалуются на ошибки в карточках. ИИ группирует жалобы, предлагает правку с обоснованием, человек одобряет, правка уходит в базу и переозвучивается. Около 1 400 карточек по 3 800 жалобам за ≈ $40, ни одной вредной правки.', 'OpenAI API · Firestore · TTS', 'три приложения обработаны'),
    ('ИИгорь: агент поддержки', 'Читает обращения в поддержку, собирает данные пользователя из всех систем (аккаунт, оплаты, подписка) и готовит ответ по базе знаний. Оператор проверяет и отправляет.', 'Claude · Gmail API · Paddle API', 'в работе у поддержки'),
    ('Локализация роликов CapCut', 'Дизайнер собирает ролик один раз. Приложение копирует проект CapCut на 20–40 языков, переводит титры с сохранением стилей и подгоняет шрифт, чтобы строки не рвались.', 'Electron · OpenAI API', 'у дизайнеров'),
]
AUTO_MORE = [
    ('Поиск блогеров и CRM', 'Apify выгружает профили по хэштегам и нишам, фильтр отсеивает агрегаторы и ИИ-каналы. CRM в Google Таблице сама считает траты, стоимость просмотров и конверсию каждой партии поиска. 300+ первых касаний, 45 сделок.', 'Apify · Google Sheets API · Python', 'веду сам'),
    ('Плагины Figma для локализации', 'Перевод баннеров и скриншотов App Store на 40+ языков прямо в Figma, с подгонкой длины текста под макет.', 'Figma Plugin API · OpenAI API', 'у дизайнеров'),
    ('Corkboard: отчёты по ссылке', 'Внутренний хостинг HTML-страниц. Claude публикует отчёт или план одной командой, коллеги открывают по ссылке под рабочим аккаунтом.', 'Firebase · Google Sign-In', 'в работе у команды'),
    ('Мониторинг релизов', 'GitHub Actions следят за выходом новых версий в App Store, ИИ пишет понятный changelog из коммитов и отправляет в Telegram.', 'GitHub Actions · OpenAI API · Telegram', 'работает по расписанию'),
    ('Kerdo: своя ИИ-студия рекламы', 'Генерация рекламных видео и картинок на Veo, Kling, Runway, Seedance через один шлюз: все форматы площадок, кредиты, оплата, API для разработчиков.', 'React · Firebase · fal.ai', 'свой продукт, готовлю запуск'),
]


STATIC_TOP = ['s-goal', 's-duel', 's-plate', 's-onetap', 's-ban', 's-guess']
STATIC_MORE = ['s-split', 's-duo', 's-chat', 's-car1', 's-car2', 's-car3']
NATIVE = ['n-goal', 'n-guess', 'n-notes', 'n-pov', 'n-split', 'n-wieiad']
STORE = [f'st-frame-{i}' for i in range(1, 8)]

# код поста, просмотры, цена €, язык и ниша
IG = [
    ('DfQMmitMlbF', 223254, 150, 'PT-BR · авиация'),
    ('DfPYcqEo-Nv', 114363, 200, 'TR · медицина'),
    ('DgNpikqJl_d', 101382, 300, 'TR · штурман балкера'),
    ('DeSF3hyMRhw', 84027, 300, 'ES · кардиология'),
    ('DflF2IURa2F', 82892, 100, 'PT-BR · бортпроводница'),
    ('DfkVs-oBaAE', 75064, 150, 'ES · пилот'),
    ('DdWT43WNS6-', 65843, 65, 'TR · медсестра'),
    ('DfjpVJUBe8r', 63137, 100, 'JP · студентка-медик'),
    ('De9xNg9tFNK', 43233, 300, 'PL · операционная'),
]
REST = [
    ('DfjxKI3SBAv', 35710, 150, 'PT-BR'), ('DfIRMbWN5ZK', 30885, 130, 'FR'),
    ('DfpnuXxxUPR', 30104, 400, 'PL'), ('Df9Ma_UC_wO', 25083, 150, 'PL'),
    ('DepF-27sY1A', 22409, 90, 'DE'), ('DelakpRhP97', 19592, 250, 'DE'),
    ('DfStal9gpwn', 18982, 150, 'ES'), ('DdfQgXItmYH', 18778, 150, 'ES'),
    ('DezhdocBi8x', 18335, 300, 'DE'), ('DepIxk1OgKU', 14284, 100, 'FR'),
    ('DfHsWukhlvz', 13798, 150, 'PT-BR'), ('DfH5shsONEi', 13201, 190, 'TR'),
    ('DfrnUIajJtF', 13080, 250, 'EN · KR'), ('DgQgypcz4Sd', 12378, 100, 'ES · PA'),
    ('Df6t0PXzMwX', 7430, 200, 'EN'), ('DfScvYHgAnc', 7333, 200, 'ES · NL'),
    ('DfXADvMq7q3', 7139, 100, 'PL'), ('DfO-E_NtBBv', 5963, 100, 'DE'),
    ('DgnGjNnyBFH', 2353, 150, 'PT-BR'),
]
ALL = IG + REST
VIEWS = sum(v for _, v, _, _ in ALL)
SPEND = sum(p for _, _, p, _ in ALL)
CPM = SPEND / VIEWS * 1000


def cpm(v, p):
    return f'€{p / v * 1000:.1f}'.replace('.', ',')


def vcard(i, t, n, g, big=False):
    cls = 'vcard big' if big else 'vcard'
    return (f'<figure class="{cls}"><button class="play" data-src="v/{i}.mp4" aria-label="Смотреть: {e(t)}">'
            f'<img src="v/{i}.jpg" alt="" loading="lazy"><span class="pbtn">▶</span></button>'
            f'<figcaption><b>{e(t)}</b><span>{e(n)}</span>{f"<em>{e(g)}</em>" if g else ""}</figcaption></figure>')


def more(label, inner):
    return f'<details class="more"><summary>{e(label)}</summary>{inner}</details>'


def bcard(kind, i, t, metrics, note):
    chips = ''.join(f'<span class="chip">{e(m)}</span>' for m in metrics)
    if kind == 'v':
        media = f'<button class="play" data-src="v/{i}.mp4" aria-label="Смотреть: {e(t)}"><img src="v/{i}.jpg" alt="" loading="lazy"><span class="pbtn">▶</span></button>'
    else:
        media = f'<div class="still"><img src="img/{i}.jpg" alt="{e(t)}" loading="lazy"></div>'
    return f'<figure class="vcard best">{media}<figcaption><b>{e(t)}</b><span>{e(note)}</span><div class="chips">{chips}</div></figcaption></figure>'


best = ''.join(bcard(*x) for x in BEST)
lag_top = ''.join(vcard(*x, big=True) for x in TOP if x[0].startswith('lag'))
efaga_top = ''.join(vcard(*x) for x in TOP if not x[0].startswith('lag'))
lag = ''.join(vcard(i, t, n, '') for i, t, n in LAG)
efaga = ''.join(vcard(i, t, n, g) for i, t, n, g in EFAGA)


def fig(i, t, cls, cost):
    c = f' <i>{e(cost)}</i>' if cost else ''
    return f'<figure class="{cls}"><img src="img/{i}.jpg" alt="{e(t)}" loading="lazy"><figcaption>{e(t)}{c}</figcaption></figure>'


chars = ''.join(fig(*x) for x in CHAR_TOP) + ''.join(fig(i, t, '', c) for i, t, c in CHAR_SMALL)
chars_more = ''.join(fig(*x) for x in CHAR_MORE)
imgs = lambda ids, alt: ''.join(f'<img src="img/{i}.jpg" alt="{alt}" loading="lazy">' for i in ids)
ig = ''.join(
    f'<figure class="ig"><div class="igwrap"><iframe src="https://www.instagram.com/p/{c}/embed/" loading="lazy" title="Рилс блогера" allowtransparency="true"></iframe></div>'
    f'<figcaption><b>{fmt(v)}</b> · €{p} · {cpm(v, p)} за 1000 просмотров<br><span>{e(l)}</span></figcaption></figure>'
    for c, v, p, l in IG)
parts = [x + '</figure>' for x in ig.split('</figure>') if x]
ig_top, ig_more = ''.join(parts[:6]), ''.join(parts[6:])
rest = ''.join(
    f'<li><a href="https://www.instagram.com/p/{c}/" target="_blank" rel="noopener">{fmt(v)}<span>€{p} · {e(l)}</span></a></li>'
    for c, v, p, l in REST)

REEL = [('gang', 'Банда холодильника'), ('lag-stewardess', 'Бортпроводница'), ('knees', 'Колени')]
reel = ''.join(
    f'<button class="play tile" data-src="v/{i}.mp4" aria-label="Смотреть: {e(t)}">'
    f'<video src="v/p/{i}.mp4" poster="v/p/{i}.jpg" muted autoplay loop playsinline preload="auto"></video><span class="pbtn">▶</span></button>'
    for i, t in REEL)
mln = f'{VIEWS / 1e6:.1f}'.replace('.', ',')

def acard(t, d, st, status):
    return f'<li><b>{e(t)}</b><span>{e(d)}</span><em>{e(st)}</em><i>{e(status)}</i></li>'


auto = ''.join(acard(*x) for x in AUTO)
auto_more = ''.join(acard(*x) for x in AUTO_MORE)

doc = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Артём Мазурин — ИИ-реклама, автоматизации и продукты</title>
<meta name="description" content="ИИ-реклама, автоматизации маркетинга и контента, свои продукты, блогеры под ключ.">
<meta property="og:title" content="Артём Мазурин — ИИ-реклама, автоматизации и продукты"><meta property="og:image" content="img/c-efi2-sheet.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Onest:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=10"></head><body>
<header class="hero"><div class="wrap hgrid">
<div class="htext">
<p class="kicker">Портфолио · обновлено в декабре 2026</p>
<h1>Делаю рекламу, автоматизации и&nbsp;продукты с&nbsp;<span>ИИ</span></h1>
<p class="lead">Артём Мазурин. Был креативным продюсером и вёл команду: от идеи и брифа до готового ролика. Сам генерирую героев и сцены, анимирую, озвучиваю и монтирую. Строю ИИ-инструменты для маркетинга, SEO, контента и поддержки, запускаю свои продукты. Блогеры — под ключ, от первого сообщения до опубликованного рилса.</p>
<div class="cta"><a class="btn" href="https://t.me/Artemeyone" target="_blank" rel="noopener">Написать в Telegram</a><a class="btn ghost" href="mailto:Artemeyone@icloud.com">Artemeyone@icloud.com</a></div>
</div>
<div class="reel">{reel}</div>
<ul class="stats"><li><b>40+</b>ИИ-роликов, включая локализации</li><li><b>2,3%</b>CTR моих креативов в Meta, рынок около 1%</li><li><b>{mln}&nbsp;млн</b>просмотров у рилсов блогеров</li><li><b>от $0,5</b>генерация одного ролика</li><li><b>{len(AUTO) + len(AUTO_MORE)}</b>автоматизаций и ИИ-инструментов</li></ul>
<nav><a href="#best">Результаты</a><a href="#efaga">Efaga</a><a href="#auto">Автоматизации</a><a href="#influence">Блогеры</a><a href="#chars">Персонажи</a><a href="#static">Статика</a><a href="#lag">AWIO, 2025</a><a class="lang" href="en.html">EN</a></nav>
</div></header>
<main class="wrap">
<section id="best"><h2>Что лучше всего отработало в рекламе</h2><p class="sub">Креативы с лучшими цифрами в Meta Ads: Facebook и Instagram, iOS, США, Канада и Великобритания, оптимизация на установки.</p>
<div class="vgrid best">{best}</div>
<ul class="res"><li><b>2,3%</b><span>средний CTR по ссылке у всех моих креативов</span><i>типичный CTR в Meta около 1%</i></li>
<li><b>47%</b><span>досматривают первые 3 секунды лучшего ролика</span><i>хорошим считается 25–30%</i></li>
<li><b>×2,5</b><span>дешевле установка с ролика, чем со статики</span><i>в одной кампании</i></li>
<li><b>€0,7</b><span>за 1000 просмотров у лучшего рилса блогера</span><i>223 тыс. просмотров за €150</i></li></ul>
<p class="note">Реклама — ноябрь 2026, Meta Ads Manager, абсолютные цифры не раскрываю. Блогеры — просмотры на 10 декабря 2026.</p></section>

<section id="efaga"><h2>Efaga · реклама счётчика калорий</h2><p class="sub">Платная реклама для Meta Ads и органика для Instagram. Полный цикл: сценарий, генерация кадров, анимация, голос, синхрон губ, монтаж. Под каждым роликом — сколько стоила генерация.</p>
<div class="vgrid">{efaga_top}</div>
{more(f'Ещё {len(EFAGA)} роликов', f'<div class="vgrid">{efaga}</div>')}</section>

<section id="auto"><h2>Автоматизации</h2><p class="sub">Инструменты, которые я сделал для маркетинга, SEO, контента и поддержки. Каждый заменил ручную работу, которую раньше делали люди. От идеи до продакшена делаю сам: интервью с командой, код, запуск и поддержка.</p>
<ul class="auto">{auto}</ul>
{more(f'Ещё {len(AUTO_MORE)} инструментов', f'<ul class="auto">{auto_more}</ul>')}</section>

<section id="influence"><h2>Блогеры под ключ</h2><p class="sub">Рилсы для EdTech-приложений по медицинскому и авиационному английскому. Весь цикл на мне: поиск и отбор авторов, первый контакт и вся переписка, переговоры о цене и правах, идея ролика под аудиторию блогера, план и бриф, сценарий, ревью черновиков, правки и монтаж, публикация в коллаборации, оплата и аналитика.</p>
<ul class="stats small"><li><b>{len(ALL)}</b>опубликованных рилсов</li><li><b>8</b>языков</li><li><b>€{fmt(SPEND)}</b>бюджет</li><li><b>{mln}&nbsp;млн</b>просмотров</li></ul>
<div class="iggrid">{ig_top}</div>
{more('Ещё интеграции', f'<div class="iggrid">{ig_more}</div><ul class="rest">{rest}</ul>')}</section>
<section id="chars"><h2>Генерация персонажей</h2><p class="sub">Главное в ИИ-видео — чтобы герой оставался одним человеком во всех кадрах. Сначала лист персонажа, потом от него каждая сцена.</p>
<div class="cgrid">{chars}</div>{more('Раскадровки и наклейки', f'<div class="cgrid">{chars_more}</div>')}</section>

<section id="static"><h2>Статика</h2><p class="sub">Баннеры для Meta Ads в форматах 4:5 и 9:16. Маскот, иллюстрации еды, реальные экраны приложения. Свёрстаны в коде, поэтому новая версия или язык стоят $0.</p>
<div class="sgrid">{imgs(STATIC_TOP, "Рекламный баннер")}</div>
{more('Ещё баннеры, нативные форматы и App Store', f'<div class="sgrid">{imgs(STATIC_MORE, "Рекламный баннер")}</div><h3>Нативные форматы</h3><div class="sgrid">{imgs(NATIVE, "Нативный баннер")}</div><h3>Страница в App Store</h3><div class="sgrid store">{imgs(STORE, "Скриншот App Store")}</div>')}</section>

<section id="lag"><h2>Архив 2025 · AWIO, реклама для LAG</h2><p class="sub">2025, работал дизайнером креативов. Цифр по этим кампаниям у меня нет, поэтому здесь только сами ролики. Реклама приложения по профессиональному английскому: каждая профессия — свой персонаж и своя боль. Каждый ролик локализован на испанский, португальский и турецкий, часть — на японский.</p>
<div class="vgrid top">{lag_top}</div>
{more(f'Ещё {len(LAG)} роликов', f'<div class="vgrid">{lag}</div>')}</section>

</main>
<footer class="wrap"><h2>Есть задача?</h2><p class="sub">Напишите, обсудим: реклама с ИИ, автоматизация, продукт или запуск блогеров.</p>
<div class="cta"><a class="btn" href="https://t.me/Artemeyone" target="_blank" rel="noopener">Написать в Telegram</a><a class="btn ghost" href="mailto:Artemeyone@icloud.com">Artemeyone@icloud.com</a></div>
<p class="copy">Артём Мазурин · 2026</p></footer>
<a class="fab" href="https://t.me/Artemeyone" target="_blank" rel="noopener">Написать</a>
<dialog id="player"><button class="close" aria-label="Закрыть">✕</button><video controls playsinline></video></dialog>
<script>
const d=document.getElementById('player'),v=d.querySelector('video');
document.querySelectorAll('.play').forEach(b=>b.addEventListener('click',()=>{{v.src=b.dataset.src;d.showModal();v.play().catch(()=>{{}});}}));
const shut=()=>{{v.pause();v.removeAttribute('src');v.load();d.close();}};
d.querySelector('.close').onclick=shut;d.addEventListener('click',e=>{{if(e.target===d)shut();}});d.addEventListener('cancel',e=>{{e.preventDefault();shut();}});
</script></body></html>'''
open('index.html', 'w').write(doc)
from en import to_en
open('en.html', 'w').write(to_en(doc))
print(f'views {VIEWS} spend {SPEND} cpm {CPM:.2f}')
