import json
from pathlib import Path

COUNTRIES = [
('AFG','أفغانستان','Asia'),('ALB','ألبانيا','Europe'),('DZA','الجزائر','Africa'),('AND','أندورا','Europe'),('AGO','أنغولا','Africa'),('ATG','أنتيغوا وبربودا','Caribbean'),('ARG','الأرجنتين','South America'),('ARM','أرمينيا','Asia'),('AUS','أستراليا','Oceania'),('AUT','النمسا','Europe'),('AZE','أذربيجان','Asia'),('BHS','جزر البهاما','Caribbean'),('BHR','البحرين','Asia'),('BGD','بنغلاديش','Asia'),('BRB','بربادوس','Caribbean'),('BLR','بيلاروس','Europe'),('BEL','بلجيكا','Europe'),('BLZ','بليز','Central America'),('BEN','بنين','Africa'),('BTN','بوتان','Asia'),('BOL','بوليفيا','South America'),('BIH','البوسنة والهرسك','Europe'),('BWA','بوتسوانا','Africa'),('BRA','البرازيل','South America'),('BRN','بروناي','Asia'),('BGR','بلغاريا','Europe'),('BFA','بوركينا فاسو','Africa'),('BDI','بوروندي','Africa'),('CPV','الرأس الأخضر','Africa'),('KHM','كمبوديا','Asia'),('CMR','الكاميرون','Africa'),('CAN','كندا','North America'),('CAF','جمهورية أفريقيا الوسطى','Africa'),('TCD','تشاد','Africa'),('CHL','تشيلي','South America'),('CHN','الصين','Asia'),('COL','كولومبيا','South America'),('COM','جزر القمر','Africa'),('COG','جمهورية الكونغو','Africa'),('COD','جمهورية الكونغو الديمقراطية','Africa'),('CRI','كوستاريكا','Central America'),('CIV','ساحل العاج','Africa'),('HRV','كرواتيا','Europe'),('CUB','كوبا','Caribbean'),('CYP','قبرص','Europe'),('CZE','تشيكيا','Europe'),('PRK','كوريا الشمالية','Asia'),('DNK','الدنمارك','Europe'),('DJI','جيبوتي','Africa'),('DMA','دومينيكا','Caribbean'),('DOM','جمهورية الدومينيكان','Caribbean'),('ECU','الإكوادور','South America'),('EGY','مصر','Africa'),('SLV','السلفادور','Central America'),('GNQ','غينيا الاستوائية','Africa'),('ERI','إريتريا','Africa'),('EST','إستونيا','Europe'),('SWZ','إسواتيني','Africa'),('ETH','إثيوبيا','Africa'),('FJI','فيجي','Oceania'),('FIN','فنلندا','Europe'),('FRA','فرنسا','Europe'),('GAB','الغابون','Africa'),('GMB','غامبيا','Africa'),('GEO','جورجيا','Asia'),('DEU','ألمانيا','Europe'),('GHA','غانا','Africa'),('GRC','اليونان','Europe'),('GRD','غرينادا','Caribbean'),('GTM','غواتيمالا','Central America'),('GIN','غينيا','Africa'),('GNB','غينيا بيساو','Africa'),('GUY','غيانا','South America'),('HTI','هايتي','Caribbean'),('HND','هندوراس','Central America'),('HUN','المجر','Europe'),('ISL','آيسلندا','Europe'),('IND','الهند','Asia'),('IDN','إندونيسيا','Asia'),('IRN','إيران','Asia'),('IRQ','العراق','Asia'),('IRL','أيرلندا','Europe'),('ISR','إسرائيل','Asia'),('ITA','إيطاليا','Europe'),('JAM','جامايكا','Caribbean'),('JPN','اليابان','Asia'),('JOR','الأردن','Asia'),('KAZ','كازاخستان','Asia'),('KEN','كينيا','Africa'),('KIR','كيريباتي','Oceania'),('KWT','الكويت','Asia'),('KGZ','قيرغيزستان','Asia'),('LAO','لاوس','Asia'),('LVA','لاتفيا','Europe'),('LBN','لبنان','Asia'),('LSO','ليسوتو','Africa'),('LBR','ليبيريا','Africa'),('LBY','ليبيا','Africa'),('LIE','ليختنشتاين','Europe'),('LTU','ليتوانيا','Europe'),('LUX','لوكسمبورغ','Europe'),('MDG','مدغشقر','Africa'),('MWI','ملاوي','Africa'),('MYS','ماليزيا','Asia'),('MDV','المالديف','Asia'),('MLI','مالي','Africa'),('MLT','مالطا','Europe'),('MHL','جزر مارشال','Oceania'),('MRT','موريتانيا','Africa'),('MUS','موريشيوس','Africa'),('MEX','المكسيك','North America'),('FSM','ميكرونيزيا','Oceania'),('MCO','موناكو','Europe'),('MNG','منغوليا','Asia'),('MNE','الجبل الأسود','Europe'),('MAR','المغرب','Africa'),('MOZ','موزمبيق','Africa'),('MMR','ميانمار','Asia'),('NAM','ناميبيا','Africa'),('NRU','ناورو','Oceania'),('NPL','نيبال','Asia'),('NLD','هولندا','Europe'),('NZL','نيوزيلندا','Oceania'),('NIC','نيكاراغوا','Central America'),('NER','النيجر','Africa'),('NGA','نيجيريا','Africa'),('MKD','مقدونيا الشمالية','Europe'),('NOR','النرويج','Europe'),('OMN','عُمان','Asia'),('PAK','باكستان','Asia'),('PLW','بالاو','Oceania'),('PAN','بنما','Central America'),('PNG','بابوا غينيا الجديدة','Oceania'),('PRY','باراغواي','South America'),('PER','بيرو','South America'),('PHL','الفلبين','Asia'),('POL','بولندا','Europe'),('PRT','البرتغال','Europe'),('QAT','قطر','Asia'),('KOR','كوريا الجنوبية','Asia'),('MDA','مولدوفا','Europe'),('ROU','رومانيا','Europe'),('RUS','روسيا','Europe'),('RWA','رواندا','Africa'),('KNA','سانت كيتس ونيفيس','Caribbean'),('LCA','سانت لوسيا','Caribbean'),('VCT','سانت فنسنت والغرينادين','Caribbean'),('WSM','ساموا','Oceania'),('SMR','سان مارينو','Europe'),('STP','ساو تومي وبرينسيب','Africa'),('SAU','السعودية','Asia'),('SEN','السنغال','Africa'),('SRB','صربيا','Europe'),('SYC','سيشل','Africa'),('SLE','سيراليون','Africa'),('SGP','سنغافورة','Asia'),('SVK','سلوفاكيا','Europe'),('SVN','سلوفينيا','Europe'),('SLB','جزر سليمان','Oceania'),('SOM','الصومال','Africa'),('ZAF','جنوب أفريقيا','Africa'),('SSD','جنوب السودان','Africa'),('ESP','إسبانيا','Europe'),('LKA','سريلانكا','Asia'),('SDN','السودان','Africa'),('SUR','سورينام','South America'),('SWE','السويد','Europe'),('CHE','سويسرا','Europe'),('SYR','سوريا','Asia'),('TJK','طاجيكستان','Asia'),('THA','تايلاند','Asia'),('TLS','تيمور الشرقية','Asia'),('TGO','توغو','Africa'),('TON','تونغا','Oceania'),('TTO','ترينيداد وتوباغو','Caribbean'),('TUN','تونس','Africa'),('TUR','تركيا','Asia'),('TKM','تركمانستان','Asia'),('TUV','توفالو','Oceania'),('UGA','أوغندا','Africa'),('UKR','أوكرانيا','Europe'),('ARE','الإمارات العربية المتحدة','Asia'),('GBR','المملكة المتحدة','Europe'),('TZA','تنزانيا','Africa'),('USA','الولايات المتحدة','North America'),('URY','أوروغواي','South America'),('UZB','أوزبكستان','Asia'),('VUT','فانواتو','Oceania'),('VAT','الفاتيكان','Europe'),('VEN','فنزويلا','South America'),('VNM','فيتنام','Asia'),('YEM','اليمن','Asia'),('ZMB','زامبيا','Africa'),('ZWE','زيمبابوي','Africa')
]

EVENT_TYPES = [
    ('ممر الغذاء','تراجع احتياطي الحبوب يفرض تفاوضاً بين الحكومة والقطاع الخاص والمجالس المحلية.'),
    ('تحول الطاقة','تتعارض كلفة الانتقال الطاقي مع طلب الصناعة على الكهرباء المستقرة.'),
    ('ضغط مائي','تحتاج الأقاليم إلى توزيع عادل للمياه مع حماية الاستثمار طويل الأجل.'),
    ('جلسة مساءلة','تطلب المعارضة نشر بيانات الإنفاق وتحديد المسؤولية عن التأخير الإداري.'),
    ('تسوية ائتلافية','يفتح انقسام البرلمان باباً لاتفاق مرحلي أو انتخابات مبكرة.'),
    ('موجة إعلامية','تنتشر روايات متنافسة ويصبح مصدر البيانات أهم من سرعة الرد.'),
    ('إعصار إقليمي','تتطلب الكارثة إجلاءً وإمدادات وتنسيقاً عابراً للحدود.'),
    ('ممر تجاري','تظهر فرصة لتقليل الرسوم مقابل ضمانات سيادية متبادلة.'),
    ('إصلاح قضائي','تُراجع جهة مستقلة توافق القرار التنفيذي مع الدستور.'),
    ('اختراق علمي','تحتاج نتيجة البحث إلى تمويل، رقابة أخلاقية، وخطة تطبيق صناعي.'),
    ('ضغط اجتماعي','تطالب فئات مختلفة بتوزيع عادل لكلفة الإصلاح ومكاسبه.'),
    ('إنذار أمني','تتطلب الحماية المدنية ورفع الجاهزية دون تحويل الأزمة إلى تصعيد.'),
]

BASE_ACTIONS = [
    'فتح جلسة استماع عامة قبل اعتماد القرار.',
    'تخصيص بند طوارئ محدود مع مراجعة مستقلة بعد الدورة.',
    'التفاوض مع الشركاء على ضمانات قابلة للقياس.',
    'تأجيل التنفيذ أسبوعاً لجمع بيانات أفضل.',
    'تقديم حزمة تدريجية تحمي الفئات الأكثر تعرضاً للضغط.',
    'رفض المقترح مع نشر مبررات القرار ومؤشرات النجاح.',
]

records = []
for index, (code, name, region) in enumerate(COUNTRIES, 1):
    chapters = []
    for chapter_no in range(1, 13):
        event_name, premise = EVENT_TYPES[(index + chapter_no) % len(EVENT_TYPES)]
        action = BASE_ACTIONS[(index * 3 + chapter_no) % len(BASE_ACTIONS)]
        chapters.append({
            'chapter': chapter_no,
            'title': f'{event_name} — ملف {chapter_no:02d}',
            'premise': f'في سيناريو محاكاة خيالي خاص بـ{name}، {premise}',
            'decision_prompt': f'كيف يوازن اللاعب في {name} بين الشرعية والاستقرار والميزانية والعلاقات؟',
            'recommended_action': action,
            'tradeoffs': [
                'رفع الثقة المؤسسية مع تكلفة مالية فورية.',
                'تحسين العلاقة الخارجية مع احتمال اعتراض فئة داخلية.',
                'خفض المخاطر قصيرة الأجل مع تأجيل عائد الإصلاح.',
            ],
            'success_condition': 'نجاح القرار يقاس بتحسن مؤشرين على الأقل دون هبوط حاد في الشرعية.',
            'failure_condition': 'يفشل المسار عند تجاهل البيانات أو تجاوز القيود الدستورية أو ترك الفئات المتضررة بلا تعويض.',
        })
    records.append({
        'id': f'country_{index:03d}',
        'iso3': code,
        'display_name_ar': name,
        'region': region,
        'content_type': 'fictional_simulation_scenario',
        'summary': f'حزمة سردية قابلة للعب عن إدارة دولة {name} في مرحلة انتقالية عام 2030.',
        'chapters': chapters,
        'tags': ['governance', 'economy', 'diplomacy', 'society', 'climate'],
    })

out = Path('/home/ubuntu/republic-2030-native/app/src/main/assets/content350/data/country_content_catalog.json')
out.write_text(json.dumps({'version':'350.1','notice':'بيانات السيناريوهات خيالية لأغراض المحاكاة وليست تقريراً عن الدول الواقعية.','countries':records}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')

# A separate event deck makes the content addressable by the simulation scheduler.
event_records = []
for i in range(1, 241):
    event_name, premise = EVENT_TYPES[i % len(EVENT_TYPES)]
    event_records.append({
        'event_id': f'event_{i:04d}',
        'title': event_name,
        'premise': premise,
        'trigger': {'turn_min': (i % 18) + 1, 'stability_below': 35 + (i % 30), 'requires_any_tag': ['governance','economy','diplomacy'][(i+1)%3]},
        'choices': [{'id': f'c{i}_a', 'label': BASE_ACTIONS[i % len(BASE_ACTIONS)], 'effects': {'legitimacy': (i % 7)-2, 'stability': 2-(i%5), 'treasury': -((i%9)+1)}}, {'id': f'c{i}_b', 'label': BASE_ACTIONS[(i+2)%len(BASE_ACTIONS)], 'effects': {'legitimacy': 1-(i%6), 'stability': (i%6)-2, 'treasury': (i%5)-2}}],
        'source_note': 'تصميم سيناريو أصلي للعبة؛ القيم تأثيرات محاكاة وليست إحصاءات واقعية.'
    })
events = Path('/home/ubuntu/republic-2030-native/app/src/main/assets/content350/data/event_deck.json')
events.write_text(json.dumps({'version':'350.1','events':event_records}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(out, out.stat().st_size)
print(events, events.stat().st_size)
print('countries', len(records), 'events', len(event_records))
