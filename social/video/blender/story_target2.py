"""Target in Canada, version 2: real filmed clips (Pexels licence: free for commercial use, no credit needed), about 45 seconds.
See stock.py (cuts the clips), voice_cut.py (shorter, softer voice) and compose.py (captions, logo, end card)."""
NAME = 'target-canada'; FPS = 25; MAXPAUSE = .22; GAP = .16; HOLD = 1.5; ZOOM = .045; THUD = -25
SOUND = {}
CLIPS = dict(
    shelves=dict(src='3929080', at=0.2, dur=4, x=0.5, url='https://videos.pexels.com/video-files/3929080/3929080-hd_1920_1080_30fps.mp4'),
    shelves2=dict(src='3929080', at=5.6, dur=5, x=0.5, url='https://videos.pexels.com/video-files/3929080/3929080-hd_1920_1080_30fps.mp4'),
    sign=dict(src='6115073', at=8.9, dur=3.5, url='https://videos.pexels.com/video-files/6115073/6115073-uhd_1440_2732_25fps.mp4'),
    signclose=dict(src='6115073', at=6.2, dur=6.5, rev=True, url='https://videos.pexels.com/video-files/6115073/6115073-uhd_1440_2732_25fps.mp4'),
    full=dict(src='14910119', at=0.1, dur=5, x=0.62, url='https://videos.pexels.com/video-files/14910119/14910119-hd_1920_1080_24fps.mp4'),
    hall=dict(src='4477613', at=0, dur=6, x=0.1, gamma=1.1, url='https://videos.pexels.com/video-files/4477613/4477613-hd_1920_1080_30fps.mp4'),
    queue=dict(src='13742716', at=1, dur=7, x=0.5, gamma=1.3, sat=1.05, url='https://videos.pexels.com/video-files/13742716/13742716-uhd_2560_1440_24fps.mp4'),
    label=dict(src='7287306', at=1.5, dur=4, url='https://videos.pexels.com/video-files/7287306/7287306-uhd_2560_1440_25fps.mp4'),
    label2=dict(src='7287306', at=5.6, dur=5, url='https://videos.pexels.com/video-files/7287306/7287306-uhd_2560_1440_25fps.mp4'),
    typing=dict(src='8865886', at=2, dur=6, url='https://videos.pexels.com/video-files/8865886/8865886-hd_1920_1080_25fps.mp4'),
    typing2=dict(src='5119237', at=1, dur=5, url='https://videos.pexels.com/video-files/5119237/5119237-hd_1920_1080_25fps.mp4'),
    tape=dict(src='5967527', at=0.1, dur=5, gamma=1.25, url='https://videos.pexels.com/video-files/5967527/5967527-uhd_2560_1440_25fps.mp4'),
    scan=dict(src='4292902', at=5.5, dur=6, url='https://videos.pexels.com/video-files/4292902/4292902-uhd_2560_1440_25fps.mp4'),
    shelfbox=dict(src='6170313', at=2.2, dur=5, gamma=1.15, url='https://videos.pexels.com/video-files/6170313/6170313-uhd_1440_2560_25fps.mp4'),
    search=dict(src='4292300', at=5.6, dur=5, url='https://videos.pexels.com/video-files/4292300/4292300-uhd_2560_1440_25fps.mp4'),
    rolls=dict(src='4147221', at=10, dur=6, gamma=0.8, url='https://videos.pexels.com/video-files/4147221/4147221-uhd_2560_1440_25fps.mp4'),
    box=dict(src='7855140', at=0.3, dur=4, url='https://videos.pexels.com/video-files/7855140/7855140-uhd_2560_1440_25fps.mp4'),
    box2=dict(src='7855140', at=4.6, dur=4.5, url='https://videos.pexels.com/video-files/7855140/7855140-uhd_2560_1440_25fps.mp4'),
    taping=dict(src='7205557', at=0.1, dur=4.5, url='https://videos.pexels.com/video-files/7205557/7205557-uhd_1440_2560_25fps.mp4'),
    ten=dict(src='7835667', at=0.3, dur=6, url='https://videos.pexels.com/video-files/7835667/7835667-uhd_2560_1440_25fps.mp4'),
    measure=dict(src='5967547', at=7, dur=4.6, gamma=1.25, url='https://videos.pexels.com/video-files/5967547/5967547-uhd_2560_1440_25fps.mp4'),
)
TEXT = dict(
    en=dict(
        shots=[('1|', 'shelves', 0), ('1|Target opens', 'sign', 0), ('1|People walk in', 'shelves2', 0), ('1|But the warehouses', 'hall', 0), ('1|so full', 'full', 0), ('1|trucks wait', 'queue', 0),
               ('2|', 'label', 0), ('2|For about', 'typing', 0), ('2|people typed', 'typing2', 0), ('2|Inches instead', 'tape', 0), ('2|Only about', 'scan', 0),
               ('3|', 'shelfbox', 0), ('3|and the system could', 'search', 0), ('3|The funny part', 'rolls', 0), ('3|but the box', 'box', 0), ('3|So workers', 'box2', 0), ('3|and taped', 'taping', 0), ('3|In twenty fifteen', 'signclose', .8),
               ('4|', 'ten', 0), ('4|measure them', 'measure', 0), ('4|How many are', 'label2', 0), ('5|', 'hall', 0)],
        heads=[('1|', '1|Target opens', '<span style="font-size:136px">Empty shelves.<br><b>Full warehouses.</b></span>'), ('2|For about', '2|Inches instead', '<b>75,000</b><br>products'), ('2|Only about', '3|', 'Only <b>30%</b><br>correct'), ('3|In twenty fifteen', '4|', '<b>133 stores</b><br>closed'), ('4|How many are', '5|', 'How many<br>are <b>right?</b>')],
        caps=[('1|', 'Canada, 2013'), ('1|Target opens', 'Target opens its new stores'), ('1|People walk in', 'People find <b>empty shelves</b>'), ('1|But the warehouses', 'But the warehouses are <b>so full</b>'), ('1|trucks wait', 'that trucks <b>wait outside</b>'),
              ('2|', 'The answer was <b>in the data</b>'), ('2|For about', 'People typed it in <b>in a hurry</b>'), ('2|Inches instead', '<b>Inches</b> instead of centimeters'), ('2|Only about', 'by the team’s own estimate'),
              ('3|', 'So boxes <b>did not fit</b> on the shelves'), ('3|and the system could', 'and the system <b>could not find</b> the goods'), ('3|The funny part', 'The funny part?'), ('3|The system says', 'The system says <b>12</b> packs'), ('3|but the box', 'but the box has <b>10</b>'), ('3|So workers', 'So workers put in <b>two more</b>'), ('3|and taped', 'and <b>taped it shut</b>'), ('3|In twenty fifteen', 'In 2015, Target left Canada'),
              ('4|', 'Take <b>10 products</b>'), ('4|measure them', 'and <b>measure them</b> yourself'), ('4|How many are', 'in your system')],
        end='Follow for more stories'),
    az=dict(
        shots=[('1|', 'shelves', 0), ('1|Target yeni', 'sign', 0), ('1|İnsanlar içəri', 'shelves2', 0), ('1|Anbarlar isə', 'hall', 0), ('1|doludur ki', 'full', 0), ('1|yük maşınları', 'queue', 0),
               ('2|', 'label', 0), ('2|Təxminən', 'typing', 0), ('2|sistemə tələsik', 'typing2', 0), ('2|Santimetr əvəzinə', 'tape', 0), ('2|Məlumatın yalnız', 'scan', 0),
               ('3|', 'shelfbox', 0), ('3|sistem isə malı', 'search', 0), ('3|Ən gülməlisi', 'rolls', 0), ('3|içində isə', 'box', 0), ('3|İşçilər qutunu', 'box2', 0), ('3|və yenidən', 'taping', 0), ('3|İki min on beşinci', 'signclose', .8),
               ('4|', 'ten', 0), ('4|özünüz ölçün', 'measure', 0), ('4|Onlardan neçəsi', 'label2', 0), ('5|', 'hall', 0)],
        heads=[('1|', '1|Target yeni', '<span style="font-size:136px">Rəflər boş.<br><b>Anbarlar dolu.</b></span>'), ('2|Təxminən', '2|Santimetr əvəzinə', '<b>75 000</b><br>məhsul'), ('2|Məlumatın yalnız', '3|', 'Yalnız <b>30%</b><br>düzgün'), ('3|İki min on beşinci', '4|', '<b>133 mağaza</b><br>bağlandı'), ('4|Onlardan neçəsi', '5|', 'Neçəsi<br><b>düzgündür?</b>')],
        caps=[('1|', 'Kanada, 2013'), ('1|Target yeni', 'Target yeni mağazalarını açır'), ('1|İnsanlar içəri', 'İnsanlar <b>boş rəflər</b> görür'), ('1|Anbarlar isə', 'Anbarlar isə <b>o qədər doludur ki</b>'), ('1|yük maşınları', 'yük maşınları <b>çöldə növbə gözləyir</b>'),
              ('2|', 'Cavab <b>məlumatlarda</b> idi'), ('2|Təxminən', 'Sistemə <b>tələsik</b>, əl ilə yazmışdılar'), ('2|Santimetr əvəzinə', 'Santimetr əvəzinə <b>düym</b>'), ('2|Məlumatın yalnız', 'komandanın öz hesablaması ilə'),
              ('3|', 'Qutular rəflərə <b>sığmırdı</b>'), ('3|sistem isə malı', 'sistem isə malı <b>tapa bilmirdi</b>'), ('3|Ən gülməlisi', 'Ən gülməlisi nə idi?'), ('3|Sistem deyir', 'Sistem deyir: qutuda <b>12</b> dəsmal var'), ('3|içində isə', 'içində isə <b>10-dur</b>'), ('3|İşçilər qutunu', 'İşçilər <b>ikisini də</b> əlavə edir'), ('3|və yenidən', 'və <b>yenidən bağlayırdılar</b>'), ('3|İki min on beşinci', '2015-ci ildə Target Kanadadan getdi'),
              ('4|', '<b>10 məhsul</b> götürün'), ('4|özünüz ölçün', 'və <b>özünüz ölçün</b>'), ('4|Onlardan neçəsi', 'sizin sisteminizdə')],
        end='Yeni məlumatlar üçün səhifəmizi<br>izləməyə davam edin', end_px=62))
