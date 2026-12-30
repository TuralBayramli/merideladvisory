"""Target in Canada: which shot at which words, captions and sounds (see compose.py). Shots come from target.py."""
NAME = 'target-canada'
OK = [0, 0, 1, 0, 0, 0, 1, 0, 0, 1]
SOUND = dict(
    aisle=dict(room=('hum', -40)), shelf=dict(room=('hum', -40)), yard=dict(room=('engine', -33)), truck=dict(room=('engine', -31)),
    racks=dict(hits=[(.5 + i * .55, 'beep', -36, 980, .22) for i in range(8)]),
    screen=dict(hits=[(.4 + i * 1.0 + j * .13, 'click', -21) for i in range(3) for j in range(5)] + [(2.0, 'beep', -30, 330, .16)]),
    belt=dict(room=('belt', -33), hits=[(.72 + i * .6, 'beep', -27, *((1320, .10) if k else (300, .16))) for i, k in enumerate(OK)]),
    misfit=dict(room=('hum', -40), hits=[(1.1, 'thump', -13, 75), (2.1, 'thump', -11, 70)]),
    towels=dict(hits=[(1.1, 'thump', -17, 95), (1.95, 'thump', -17, 90), (3.0, 'thump', -22, 120), (3.7, 'thump', -20, 110), (4.1, 'rip', -29)]),
    closing=dict(room=('hall', -36), hits=[(1.3 + i * .42, 'thump', -14, 85) for i in range(9)]))
TEXT = dict(
    en=dict(
        shots=[('1|', 'aisle', 0), ('1|People walk in', 'shelf', .3), ('1|But the warehouses', 'racks', .4), ('1|that trucks wait', 'yard', .3),
               ('2|', 'rule', 2.6), ('2|For about', 'screen', 0), ('2|Inches instead', 'bench', .3), ('2|Then a team', 'belt', 0),
               ('3|', 'misfit', .5), ('3|and the system could', 'find', .3), ('3|The funny part', 'count', 0), ('3|So workers', 'towels', .35, 4.95), ('3|In twenty fifteen', 'closing', .6),
               ('4|', 'truck', 0), ('4|So before you buy', 'screen', 3.6), ('4|Take ten', 'ten', 0), ('4|measure them', 'rule', .4), ('4|How many are', 'belt', 2.9), ('5|', 'ten', 1)],
        heads=[('1|', '1|People walk in', '<span style="font-size:136px">Empty shelves.<br><b>Full warehouses.</b></span>'), ('2|For about', '2|Inches instead', '<b>75,000</b><br>products'), ('2|Only about', '3|', '<span style="font-size:124px">Only <b>30%</b> correct</span>'), ('3|In twenty fifteen', '4|', '<b>133 stores</b><br>closed'), ('4|How many are', '5|', '<span style="font-size:104px">How many are <b>right?</b></span>')],
        caps=[('1|', 'Canada, 2013'), ('1|Target opens', 'Target opens its new stores'), ('1|People walk in', 'People find <b>empty shelves</b>'), ('1|But the warehouses', 'But the warehouses are <b>so full</b>'), ('1|that trucks wait', 'that trucks <b>wait outside</b>'), ('1|How is that', 'How is that possible?'),
              ('2|', 'The answer was <b>in the data</b>'), ('2|For about', 'People typed it in <b>in a hurry</b>'), ('2|Inches instead', '<b>Inches</b> instead of centimeters'), ('2|Width instead', '<b>Width</b> instead of length'), ('2|Then a team', 'Then a team checked the system'), ('2|Only about', 'by the team’s own estimate'),
              ('3|', 'So boxes <b>did not fit</b> on the shelves'), ('3|and the system could', 'and the system <b>could not find</b> the goods'), ('3|The funny part', 'The funny part?'), ('3|The system says', 'The system says <b>12</b> packs'), ('3|but the box', 'but the box has <b>10</b>'), ('3|So workers', 'So workers put in <b>two more</b>'), ('3|and taped', 'and <b>taped it shut</b>'), ('3|In twenty fifteen', 'In 2015, Target left Canada'),
              ('4|', '<b>One wrong number</b> can stop a whole truck'), ('4|So before you buy', 'Before you buy a new system'), ('4|check your data', '<b>check your data</b>'), ('4|Take ten', 'Take <b>10 products</b>'), ('4|measure them', 'and <b>measure them</b> yourself'), ('4|How many are', 'in your system')],
        end='Follow for more stories'),
    az=dict(
        shots=[('1|', 'aisle', 0), ('1|İnsanlar içəri', 'shelf', .3), ('1|Anbarlar isə', 'racks', .4), ('1|yük maşınları', 'yard', .3),
               ('2|', 'rule', 2.6), ('2|Təxminən', 'screen', 0), ('2|Santimetr əvəzinə', 'bench', .3), ('2|Sonra bir komanda', 'belt', 0),
               ('3|', 'misfit', .5), ('3|sistem isə malı', 'find', .3), ('3|Ən gülməlisi', 'count', 0), ('3|İşçilər qutunu', 'towels', .35, 4.95), ('3|İki min on beşinci', 'closing', .6),
               ('4|', 'truck', 0), ('4|Ona görə yeni', 'screen', 3.6), ('4|On məhsul', 'ten', 0), ('4|özünüz ölçün', 'rule', .4), ('4|Onlardan neçəsi', 'belt', 2.9), ('5|', 'ten', 1)],
        heads=[('1|', '1|İnsanlar içəri', 'Rəflər boş.<br><b>Anbarlar dolu.</b>'), ('2|Təxminən', '2|Santimetr əvəzinə', '<b>75 000</b><br>məhsul'), ('2|Məlumatın yalnız', '3|', '<span style="font-size:124px">Yalnız <b>30%</b> düzgün</span>'), ('3|İki min on beşinci', '4|', '<b>133 mağaza</b><br>bağlandı'), ('4|Onlardan neçəsi', '5|', '<span style="font-size:118px">Neçəsi <b>düzgündür?</b></span>')],
        caps=[('1|', 'Kanada, 2013'), ('1|Target yeni', 'Target yeni mağazalarını açır'), ('1|İnsanlar içəri', 'İnsanlar <b>boş rəflər</b> görür'), ('1|Anbarlar isə', 'Anbarlar isə <b>o qədər doludur ki</b>'), ('1|yük maşınları', 'yük maşınları <b>çöldə növbə gözləyir</b>'), ('1|Bu necə', 'Bu necə ola bilər?'),
              ('2|', 'Cavab <b>məlumatlarda</b> idi'), ('2|Təxminən', 'Sistemə <b>tələsik</b>, əl ilə yazmışdılar'), ('2|Santimetr əvəzinə', 'Santimetr əvəzinə <b>düym</b>'), ('2|Uzunluq əvəzinə', 'Uzunluq əvəzinə <b>en</b>'), ('2|Sonra bir komanda', 'Sonra bir komanda sistemi yoxladı'), ('2|Məlumatın yalnız', 'komandanın öz hesablaması ilə'),
              ('3|', 'Qutular rəflərə <b>sığmırdı</b>'), ('3|sistem isə malı', 'sistem isə malı <b>tapa bilmirdi</b>'), ('3|Ən gülməlisi', 'Ən gülməlisi nə idi?'), ('3|Sistem deyir', 'Sistem deyir: qutuda <b>12</b> dəsmal var'), ('3|içində isə', 'içində isə <b>10-dur</b>'), ('3|İşçilər qutunu', 'İşçilər <b>ikisini də</b> əlavə edir'), ('3|və yenidən', 'və <b>yenidən bağlayırdılar</b>'), ('3|İki min on beşinci', '2015-ci ildə Target Kanadadan getdi'),
              ('4|', '<b>Bir səhv rəqəm</b> bütöv yük maşınını saxlaya bilər'), ('4|Ona görə yeni', 'Yeni sistem almazdan əvvəl'), ('4|məlumatlarınızı', '<b>məlumatlarınızı yoxlayın</b>'), ('4|On məhsul', '<b>10 məhsul</b> götürün'), ('4|özünüz ölçün', 'və <b>özünüz ölçün</b>'), ('4|Onlardan neçəsi', 'sizin sisteminizdə')],
        end='Yeni məlumatlar üçün səhifəmizi<br>izləməyə davam edin', end_px=62))
