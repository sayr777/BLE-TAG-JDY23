from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


OUT = r"C:\T1_GIT\ble-tag-jdy23\research\lora-transport-monitoring-cases.pdf"
FONT = r"C:\Windows\Fonts\arial.ttf"

pdfmetrics.registerFont(TTFont("ArialCustom", FONT))

styles = getSampleStyleSheet()
styles.add(
    ParagraphStyle(
        name="BodyRu",
        parent=styles["BodyText"],
        fontName="ArialCustom",
        fontSize=9.5,
        leading=13,
        alignment=TA_LEFT,
        spaceAfter=4,
    )
)
styles.add(
    ParagraphStyle(
        name="TitleRu",
        parent=styles["Title"],
        fontName="ArialCustom",
        fontSize=18,
        leading=22,
        alignment=TA_CENTER,
        spaceAfter=10,
    )
)
styles.add(
    ParagraphStyle(
        name="H1Ru",
        parent=styles["Heading1"],
        fontName="ArialCustom",
        fontSize=14,
        leading=18,
        spaceBefore=8,
        spaceAfter=6,
    )
)
styles.add(
    ParagraphStyle(
        name="H2Ru",
        parent=styles["Heading2"],
        fontName="ArialCustom",
        fontSize=11.5,
        leading=15,
        spaceBefore=6,
        spaceAfter=4,
    )
)
styles.add(
    ParagraphStyle(
        name="SmallRu",
        parent=styles["BodyText"],
        fontName="ArialCustom",
        fontSize=8.5,
        leading=11,
        spaceAfter=3,
    )
)


def p(text, style="BodyRu"):
    return Paragraph(text, styles[style])


story = []
story.append(p("Проекты мониторинга транспорта с помощью LoRa / LoRaWAN", "TitleRu"))
story.append(p("Дата подготовки: 2026-04-13", "SmallRu"))
story.append(
    p(
        "Обзор сфокусирован на реальных проектах и пилотах, где LoRa или LoRaWAN использовались для мониторинга транспорта, транспортной инфраструктуры, железнодорожных активов или специальных подвижных объектов. "
        "В России публичных кейсов меньше, чем за рубежом, поэтому часть российского раздела опирается на отраслевые презентации и пилотные материалы.",
        "BodyRu",
    )
)

story.append(p("Короткий вывод", "H1Ru"))
story.append(
    p(
        "LoRaWAN сильнее всего проявляет себя там, где важны автономность, умеренный объем телеметрии и низкая стоимость владения: в железной дороге, на вокзалах, в транспортной инфраструктуре и на закрытых или полу-закрытых площадках. "
        "Для классического массового онлайн-трекинга городских автобусов технология используется реже, чем GPS плюс cellular, но в частных сетях и пилотах выглядит вполне жизнеспособно.",
        "BodyRu",
    )
)

story.append(p("Сводная таблица", "H1Ru"))
table_data = [
    ["Кейс", "Технология", "Где и когда", "Масштаб", "Ключевой результат"],
    ["Москва, инфраструктура", "LoRaWAN + городская IIoT-сеть", "Москва, 2019", "пилот", "успешное тестирование дорожной и тоннельной инфраструктуры"],
    ["Ростов-Главный", "LoRaWAN + датчики + dashboard/API", "Ростов-на-Дону, 2 пол. 2018", "пилот на вокзале", "онлайн-мониторинг энергопотребления и парковки"],
    ["5000 вагонов", "LoRaWAN + трекеры + датчики пломб", "Россия, публично описан к 2019", "5000 вагонов", "сокращение вагонооборота и рост сохранности груза"],
    ["SNCF", "private LoRaWAN + onboard gateways", "Франция, 2016-2018+", "14 000 поездов в день", "успешность около 99% для индустриализации"],
    ["Volvo Blainville", "private LoRaWAN + GPS trackers", "Франция, кейс опубликован 7 сентября", "около 250 грузовиков", "экономия более сотен тысяч евро в год"],
    ["Saltillo smart bus tracking", "GPS + LoRaWAN gateway", "Мексика, 2020", "городской пилот", "снижение стоимости связи и ETA для пассажиров"],
    ["Smart Alpine Project", "LoRaWAN + weather/traffic sensors", "Австралия, сезон 2022", "региональный пилот", "предупреждение о black ice и дорожной загрузке"],
]

table = Table(table_data, colWidths=[28 * mm, 38 * mm, 32 * mm, 28 * mm, 54 * mm])
table.setStyle(
    TableStyle(
        [
            ("FONTNAME", (0, 0), (-1, -1), "ArialCustom"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("LEADING", (0, 0), (-1, -1), 10),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCEBD8")),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.lightgrey]),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]
    )
)
story.append(table)
story.append(Spacer(1, 5 * mm))

cases = [
    {
        "title": "1. Россия: мониторинг транспортной инфраструктуры в Москве",
        "arch": "Устройства диагностики со встроенным LoRaWAN-радиомодулем, городская IIoT-сеть, dashboard и передача уведомлений мобильным бригадам. Контролировались светофоры, электронные табло, подтопления и загазованность в туннелях, температура полотна, наледь, освещенность, вибрации путепроводов и запас реагентов.",
        "where": "Москва; в презентации ЭР-Телеком решение отнесено к инфраструктурному мониторингу 2019 года; отдельно указано успешное тестирование в Москве.",
        "scale": "Пилот, точный объем датчиков не раскрыт в открытом материале.",
        "result": "Подтверждена практическая применимость LoRaWAN для дорожной и тоннельной инфраструктуры. Это один из немногих публично описанных российских транспортных LoRaWAN-кейсов.",
        "sources": [
            ("ЭР-Телеком / ОПЗТ", "https://opzt.ru/wp-content/uploads/2019/06/Vopros-9-Murzin-A.M.-PRomyshlennyj-internet-veshhej-na-tehnologii-LoRaWAN.pdf")
        ],
    },
    {
        "title": "2. Россия: пилот РЖД «Умный вокзал» на станции Ростов-Главный",
        "arch": "IoT-датчики на территории вокзала, передача через LoRaWAN-инфраструктуру, dashboards и API-выгрузка в платформу Iskratel. Решение покрывает энергопотребление, парковку и тревожные сценарии через smart button.",
        "where": "Ростов-на-Дону; совместно с Ростовским филиалом АО НИИАС; второе полугодие 2018 года.",
        "scale": "Пилот в масштабе одного крупного вокзального узла; число датчиков не раскрыто.",
        "result": "Доказана работоспособность LoRaWAN в контуре вокзала и прилегающей территории, с online-мониторингом потребления и парковки.",
        "sources": [
            ("ЭР-Телеком / ОПЗТ", "https://opzt.ru/wp-content/uploads/2019/06/Vopros-9-Murzin-A.M.-PRomyshlennyj-internet-veshhej-na-tehnologii-LoRaWAN.pdf")
        ],
    },
    {
        "title": "3. Россия: контроль железнодорожного состава, парк 5000 вагонов",
        "arch": "LoRaWAN-трекеры и датчики опломбирования люков, индивидуальная LoRaWAN-сеть с триангуляцией, система отображения маршрута, контроль положения вагонов и целостности пломб.",
        "where": "Россия; заказчик описан как крупный сельскохозяйственный холдинг; публичное описание присутствует в отраслевой презентации 2019 года.",
        "scale": "5000 вагонов; позиционирование заявлено до 5 м на дистанции до 20 км.",
        "result": "Сократился вагонооборот, повысилась сохранность груза, клиент получил мгновенную реакцию на повреждение пломб. Это самый предметный российский LoRaWAN-кейс в железнодорожной теме из найденных открытых источников.",
        "sources": [
            ("ЭР-Телеком / ОПЗТ", "https://opzt.ru/wp-content/uploads/2019/06/Vopros-9-Murzin-A.M.-PRomyshlennyj-internet-veshhej-na-tehnologii-LoRaWAN.pdf")
        ],
    },
    {
        "title": "4. Франция: SNCF и промышленный LoRaWAN для железных дорог",
        "arch": "Частная LoRaWAN-сеть, несколько gateways на поезд, автономные IoT-устройства для мониторинга инфраструктуры, запасов и подвижного состава, управление связностью через ThingPark Enterprise.",
        "where": "Франция; планы по масштабной установке датчиков объявлены в апреле 2016; летом 2017 поставлены сотни температурных датчиков на рельсы; полномасштабная индустриализация стартовала в конце 2018.",
        "scale": "Около 14 000 поездов в день, около 50 000 км путей, 40 000 технических центров и 2200 технических систем в описании кейса.",
        "result": "SNCF добилась уровня успешности около 99%, достаточного для индустриализации. Кейс показывает, что LoRaWAN может работать даже внутри сложной металлической среды поездов, если сеть спроектирована правильно.",
        "sources": [
            ("Actility / SNCF", "https://www.actility.com/sncf-blog/")
        ],
    },
    {
        "title": "5. Франция: Volvo Group Blainville",
        "arch": "Частная LoRaWAN-сеть на заводе, GPS-трекеры Abeeway внутри каждого грузовика на линии, ThingPark LoRaWAN Network Server и интеграция с ThingWorx для поиска машин рабочими через мобильные интерфейсы.",
        "where": "Blainville, север Франции; кейс опубликован Actility как press release 7 сентября.",
        "scale": "Около 250 грузовиков на площадке; завод производит 72 автомобиля и собирает более 230 кабин в день.",
        "result": "Команда Volvo сообщила о 100% принятии решения операторами с первого дня. Экономия оценена более чем в сотни тысяч евро в год только для этой площадки.",
        "sources": [
            ("Actility / Volvo", "https://www.actility.com/volvo-group-implements-in-its-trucks-plant-an-iot-tracking-solution-using-lorawan-gps-trackers-and-network-management-from-actility/")
        ],
    },
    {
        "title": "6. Мексика: Saltillo smart bus tracking",
        "arch": "GPS и акселерометры на автобусах, сбор телеметрии через UG87 LoRaWAN gateway, сетевой сервер и backend для расчета положения, направления и времени прибытия автобуса.",
        "where": "Saltillo, Coahuila, Мексика; кейс LoRa Alliance выпущен в 2020 году.",
        "scale": "Городской пилот; точное число автобусов и gateways в открытом описании не раскрыто.",
        "result": "LoRaWAN рассматривалась как альтернатива GPS плюс cellular с SIM-картами. Ключевой эффект — снижение ежемесячных затрат на связь и появление более удобного ETA-сервиса для пассажиров.",
        "sources": [
            ("LoRa Alliance / Ursalink", "https://lora-alliance.org/wp-content/uploads/2021/10/Ursalink-shares-benefits-of-real-time-bus-tracking-with-passengers-in-Mexico.pdf")
        ],
    },
    {
        "title": "7. Австралия: Smart Alpine Project, Transport for NSW",
        "arch": "LoRaWAN-сеть для weather stations, traffic counters и people counters, сбор в платформу визуализации и публикация предупреждений через дорожные табло и открытые данные.",
        "where": "Новый Южный Уэльс, Австралия; проект использовался в зимний сезон 2022 на дорогах к Snowy Mountains.",
        "scale": "Региональный пилот; точное число датчиков в открытом кейсе не раскрыто.",
        "result": "Система предупреждала водителей о black ice, дорожных условиях и заполненности парковок. По описанию Meshed, пилот оказался успешным и рассматривался к расширению на другие дороги.",
        "sources": [
            ("Meshed / Transport for NSW", "https://www.meshed.network/lorawan-iot-case-study-smart-alpine-project/")
        ],
    },
]

for case in cases:
    story.append(p(case["title"], "H1Ru"))
    story.append(p("<b>Архитектура.</b> " + case["arch"], "BodyRu"))
    story.append(p("<b>Где и когда.</b> " + case["where"], "BodyRu"))
    story.append(p("<b>Масштаб.</b> " + case["scale"], "BodyRu"))
    story.append(p("<b>Результаты.</b> " + case["result"], "BodyRu"))
    story.append(p("<b>Источники:</b>", "H2Ru"))
    for label, url in case["sources"]:
        story.append(p(f'• <a href="{url}">{label}</a>', "SmallRu"))
    story.append(Spacer(1, 2 * mm))

story.append(p("Что полезно для вашего проекта", "H1Ru"))
story.append(
    p(
        "Если смотреть на LoRa как на базу для нового проекта, то самые устойчивые сценарии — это частная сеть на ограниченной территории, железнодорожные активы и транспортная инфраструктура. "
        "Для городского массового bus AVL технология возможна, но обычно конкурирует с GPS плюс cellular и требует очень аккуратного расчета частоты сообщений и покрытия.",
        "BodyRu",
    )
)

story.append(p("Главные инженерные уроки", "H1Ru"))
lessons = [
    "LoRaWAN дает сильную экономику там, где телеметрия редкая, но территориально распределенная.",
    "В транспорте особенно сильны кейсы ж/д, вокзалов, депо, дорог и промышленных площадок.",
    "Для поездов и металлических объектов радиопланирование критично; без него надежность резко падает.",
    "В российских открытых источниках транспортных LoRaWAN-кейсов пока заметно меньше, чем международных; часто это пилоты и презентации, а не развернутые публикации операторов.",
]
for lesson in lessons:
    story.append(p("• " + lesson, "BodyRu"))

doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    leftMargin=16 * mm,
    rightMargin=16 * mm,
    topMargin=14 * mm,
    bottomMargin=14 * mm,
    title="Проекты мониторинга транспорта с помощью LoRa / LoRaWAN",
    author="OpenAI Codex",
)

doc.build(story)
print(OUT)
