from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


OUT = r"C:\T1_GIT\ble-tag-jdy23\research\ble-rfid-public-transport-cases.pdf"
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
story.append(p("BLE / RFID проекты для учета поездок в общественном транспорте", "TitleRu"))
story.append(p("Дата подготовки: 2026-04-12", "SmallRu"))
story.append(
    p(
        "Обзор сфокусирован на решениях, близких к задаче учета поездки по остановкам, расстоянию или тарифным зонам с помощью BLE или RFID/NFC. "
        "Часть кейсов считает не буквально число остановок, а восстановленную поездку по данным смартфона, валидаторов, зон и пересадок.",
        "BodyRu",
    )
)

story.append(p("Короткий вывод", "H1Ru"))
story.append(
    p(
        "Наиболее близкие к задаче автоматического 'зачета остановок' архитектуры - это BLE-системы класса be-in/be-out или check-in/be-out. "
        "В них транспорт или инфраструктура отдают BLE-сигналы, смартфон распознает поездку, а backend восстанавливает начало и конец поездки по маршруту, времени, остановкам и дополнительным данным.",
        "BodyRu",
    )
)
story.append(
    p(
        "В открытых российских источниках таких кейсов пока немного. Самый явный найденный публичный пример - Пермь.",
        "BodyRu",
    )
)

story.append(p("Сводная таблица", "H1Ru"))
table_data = [
    ["Кейс", "Технология", "Где и когда", "Масштаб", "Ключевой результат"],
    ["Пермь, МТС", "BLE + смартфон + геотрекинг", "Пермь, с 11.2024", "300 ТС", "60 тыс. оплат через телефон за 2 месяца"],
    ["Porto Anda", "BLE + NFC + смартфон", "Порту, с 06.2018", "метрополитенская сеть", "4-месячный пилот подтвердил техническую реализуемость"],
    ["Osnabruck YANiQ", "BLE/beacons + smartphone", "Оснабрюк, с конца 2020", "зона 100, далее расширение", "4 тыс. загрузок; почти половина поездок дала best-price экономию"],
    ["Singapore SimplyGo", "RFID/NFC + account-based", "Сингапур, с 04.2019", "вся городская сеть", "более половины adult trips идут через SimplyGo"],
    ["Seoul integrated fare", "RFID smart card", "Сеул, с 2004", "город + агломерация", "средняя стоимость поездки снизилась примерно на 30%"],
]

table = Table(table_data, colWidths=[28 * mm, 36 * mm, 30 * mm, 28 * mm, 58 * mm])
table.setStyle(
    TableStyle(
        [
            ("FONTNAME", (0, 0), (-1, -1), "ArialCustom"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("LEADING", (0, 0), (-1, -1), 10),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E7F5")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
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
        "title": "1. Пермь, Россия: МТС \"Умная оплата\"",
        "arch": "BLE-метки в транспорте, приложение на смартфоне, определение маршрута и типа транспорта, электронный билет без ручного валидатора, плюс QR, уведомления и геотрекинг. Система поддерживает пересадочный тариф и контроль неоплаченных поездок.",
        "where": "Пермь; муниципальный перевозчик МУП \"ПермГорЭлектроТранс\"; оснащение началось 1 ноября 2024, результаты опубликованы 15 января 2025.",
        "scale": "300 единиц подвижного состава; 1,5 млн транзакций за ноябрь-декабрь; более 60 тыс. оплат через телефон.",
        "result": "Рабочий российский BLE-кейс автоматического определения поездки без обязательного прикладывания к валидатору. Для вашей задачи это особенно важно, потому что поездка определяется системой, а не ручным действием пассажира.",
        "sources": [
            ("МТС Пермь", "https://perm.mts.ru/about/media-centr/soobshheniya-kompanii/novosti-mts-v-regione/2025-01-15/permyaki-nachali-aktivno-ispolzovat-umnuyu-oplatu-ot-mts-na-obshhestvennom-transporte")
        ],
    },
    {
        "title": "2. Порту, Португалия: Anda",
        "arch": "Приложение Anda для сети Andante требует Android-смартфон с NFC и Bluetooth. BLE используется для отслеживания поездки от начала до конца в логике check-in/be-out; в исследовании по Anda указано, что маяки размещались внутри валидаторов на станциях. Тариф оптимизируется автоматически.",
        "where": "Porto Metropolitan Area; приложение запущено в июне 2018; охватывает автобус, метро и поезд в интермодальной сети.",
        "scale": "Решение metropolitan-area уровня, а не одиночный маршрут или локальный пилот на одной линии.",
        "result": "4-месячный пилот и технические тесты показали, что BLE для мобильного билетинга в целом применим. Слабые места были замечены в крайних сценариях: дальние считывания, часы пик и очень загруженные станции.",
        "sources": [
            ("Andante app", "https://andante.pt/en/purchase/anda-app/"),
            ("Andante annual report 2018", "https://andante.pt/wp-content/uploads/2023/03/Relatorio-Contas-2018.pdf"),
            ("Research paper", "https://doi.org/10.1016/j.trip.2020.100120"),
        ],
    },
    {
        "title": "3. Оснабрюк, Германия: YANiQ",
        "arch": "Check-in | Be-out app: пользователь стартует поездку в приложении, а backend помогает определить завершение поездки и применяет best-price тарификацию. Оператор показывает пользователю дату, время, начальную и конечную остановку. Платформа XiXo для таких сценариев описывает прямую связь смартфона, beacons и backend.",
        "where": "Оснабрюк; старт - конец 2020; сначала зона 100 (Osnabruck/Belm), потом расширение.",
        "scale": "Городской тарифный масштаб; более 4 тыс. загрузок после запуска.",
        "result": "По данным Stadtwerke Osnabruck, почти половина поездок приводила к weekly best-price, то есть пользователи реально экономили. Это сильный пример практической модели 'смартфон + beacons + best fare'.",
        "sources": [
            ("YANiQ official", "https://www.stadtwerke-osnabrueck.de/swo-mobil/service-angebote/bestpreis-app-yaniq"),
            ("Osnabruck results", "https://www.stadtwerke-osnabrueck.de/erneute-buspreis-nullrunde-im-stadtgebiet-e573788655149190"),
            ("XiXo product sheet", "https://www.eos-uptrade.de/files/img/Downloads/eos_Produktbl_XiXo_EN.pdf"),
        ],
    },
    {
        "title": "4. Сингапур: distance-based fares и SimplyGo",
        "arch": "RFID/NFC и account-based билетинг: пассажир прикладывает одну и ту же карту или устройство на входе и выходе; тариф считается по суммарному расстоянию с учетом пересадок. Работают транспортные карты, банковские карты и mobile wallets.",
        "where": "Сингапур; SimplyGo запущен в апреле 2019; система работает на автобусах и MRT/LRT.",
        "scale": "Более 3,5 млн автобусных поездок в день и более 350 автобусных маршрутов; по данным LTA, более чем каждая вторая взрослая поездка на общественном транспорте использует SimplyGo.",
        "result": "Сильный промышленный эталон дистанционного тарифа: единый носитель оплаты, пересадочные правила и корректный fare-by-distance на масштабе всего города.",
        "sources": [
            ("LTA fares", "https://www.lta.gov.sg/content/ltaweb/en/public-transport/mrt-and-lrt-trains/train-fares-and-travel-cards.html"),
            ("LTA bus", "https://www.lta.gov.sg/content/ltagov/en/who_we_are/our_work/public_transport_system/bus.html"),
            ("LTA annual report 2018/19", "https://www.lta.gov.sg/content/dam/ltagov/who_we_are/statistics_and_publications/report/pdf/Annual%20Report%201819.pdf"),
            ("LTA SimplyGo usage", "https://www.lta.gov.sg/content/ltagov/en/newsroom/2024/1/news-releases/more_than_one_in_two_adult_public_transport_trips_are_using_.html"),
        ],
    },
    {
        "title": "5. Сеул, Южная Корея: integrated fare system",
        "arch": "Единая транспортная карта, tap-in/tap-out, расчет стоимости по расстоянию, а не по числу пересадок. Автобус и метро объединены общей тарифной логикой; данные карт затем используются в транспортной аналитике.",
        "where": "Сеул; базовая интеграция введена в 2004, затем расширена на Gyeonggi-do в 2007 и Incheon в 2009.",
        "scale": "Масштаб мегаполиса и агломерации; интегрированная автобусно-метрополитенная система.",
        "result": "Средняя стоимость поездки на общественном транспорте снизилась примерно на 30%; в начале 2005 число автобусных пассажиров выросло на 1 млн в день; снизились ДТП и травмы. Это один из сильнейших эталонов fare-by-distance для крупного города.",
        "sources": [
            ("Seoul Solution", "https://www.seoulsolution.kr/en/content/one-card-fits-all-integrated-public-transport-fare-system")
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

story.append(p("Что наиболее полезно для вашего проекта", "H1Ru"))
story.append(
    p(
        "Если цель - автоматически засчитывать остановки или завершение поездки без классического tap-out, то самые релевантные архитектуры здесь: "
        "Пермь как российский BLE-кейс, Porto Anda как зрелая check-in/be-out схема, и YANiQ как практический пример reconstruction-based best pricing.",
        "BodyRu",
    )
)
story.append(
    p(
        "Если же приоритет - надежность и масштаб, а лишний пользовательский tap допустим, то сильнее выглядят RFID/NFC-системы Сингапура и Сеула.",
        "BodyRu",
    )
)

story.append(p("Главные инженерные уроки", "H1Ru"))
lessons = [
    "BLE лучше подходит для снижения трения: поездка может определяться автоматически.",
    "Для точного завершения поездки одного BLE обычно мало; добавляются GPS, карта маршрутов и backend-логика.",
    "RFID/NFC tap-in/tap-out легче довести до промышленной надежности, но он требует дисциплины пассажира на входе и выходе.",
    "На практике системы считают не сырое число остановок, а восстановленную поездку в модели маршрута.",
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
    title="BLE / RFID проекты для учета поездок в общественном транспорте",
    author="OpenAI Codex",
)

doc.build(story)
print(OUT)
