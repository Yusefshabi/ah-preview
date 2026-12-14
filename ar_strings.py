"""Arabic strings for the site.
en_core.txt / ar_core.txt hold the main copy as parallel lines (line N of one translates line N of the other).
EXTRA adds short UI strings, ROOMS the room names used in project galleries, PATTERNS the generated text."""
import os, re

_here = os.path.dirname(os.path.abspath(__file__))
_rd = lambda f: [x for x in open(os.path.join(_here, f), encoding='utf8').read().split('\n') if x != '']
_en, _ar = _rd('en_core.txt'), _rd('ar_core.txt')
assert len(_en) == len(_ar), 'en_core.txt and ar_core.txt must have the same number of lines'
STRINGS = dict(zip(_en, _ar))

BRAND = 'Attractive Home'
CAT = {'architectural design': 'تصميم معماري', 'interior design': 'تصميم داخلي', 'fit-out interiors': 'تنفيذ وتشطيبات داخلية'}

EXTRA = {
    'Our': 'مشاريعنا في',
    'architectural design projects.': 'التصميم المعماري.',
    'interior design projects.': 'التصميم الداخلي.',
    'fit-out interiors projects.': 'التنفيذ والتشطيبات الداخلية.',
    'Scope': 'نطاق العمل', 'Spaces': 'المساحات', 'Gallery': 'معرض الصور',
    'More projects': 'مشاريع أخرى', 'Previous project': 'المشروع السابق', 'Next project': 'المشروع التالي',
    'Want something': 'هل تريد شيئاً', 'like this?': 'مثل هذا؟',
    'Mr. Ibrahim El Hashmi\'s Villa': 'فيلا السيد إبراهيم الهاشمي',
    'WhatsApp': 'واتساب', 'English': 'English',
    'Architectural Design Projects': 'مشاريع التصميم المعماري',
    'Honey onyx': 'أونيكس عسلي', 'Nero Marquina': 'نيرو ماركينا', 'Natural oak': 'بلوط طبيعي',
    'Cognac leather': 'جلد كونياك', 'Terrazzo': 'تيرازو', 'Bronze mirror': 'مرآة برونزية',
    'Every project starts with a material board. Turn the palette to explore the stone, timber, metal, leather and fabric we specify most.':
        'يبدأ كل مشروع بلوحة مواد. أدِر اللوحة لتستكشف الحجر والخشب والمعدن والجلد والأقمشة التي نختارها غالباً.',
}
STRINGS.update(EXTRA)

import collections_data as _CD
STRINGS.update(_CD.arabic_pairs())
STRINGS.update({
    'Wardrobes': 'الخزائن', 'Kitchen Collections': 'مجموعات المطابخ', 'Wardrobe Collections': 'مجموعات الخزائن',
    'Kitchens and wardrobes': 'المطابخ والخزائن', 'Nine collections,': 'تسع مجموعات،', 'made to order.': 'تُصنع حسب الطلب.',
    'Six collections, from framed shaker to high-gloss lacquer.': 'ست مجموعات، من الشيكر المؤطّر إلى اللاكيه عالي اللمعان.',
    'Seven collections for dressing rooms and fitted bedrooms.': 'سبع مجموعات لغرف الملابس وخزائن غرف النوم.',
    'Kitchen with a curved island and matte metallic fronts by Attractive Home': 'مطبخ بجزيرة منحنية وواجهات معدنية مطفية من Attractive Home',
    'Walk-in wardrobe with glass cabinets and a central island by Attractive Home': 'غرفة ملابس بخزائن زجاجية وجزيرة وسطية من Attractive Home',
    'Kitchen with a backlit stone island by Attractive Home': 'مطبخ بجزيرة حجرية مضاءة من الخلف من Attractive Home',
    'Custom Kitchens in Dubai | Kitchen Collections | Attractive Home': 'مطابخ حسب الطلب في دبي | مجموعات المطابخ | Attractive Home',
    'Custom Wardrobes & Dressing Rooms in Dubai | Attractive Home': 'خزائن وغرف ملابس حسب الطلب في دبي | Attractive Home',
    'Six kitchen collections, from framed shaker to high-gloss lacquer and timber veneer. Planned around your home, made to order and installed by Attractive Home in Dubai.':
        'ست مجموعات مطابخ، من الشيكر المؤطّر إلى اللاكيه عالي اللمعان وقشرة الخشب. تُخطَّط حسب منزلك وتُصنع حسب الطلب ويركّبها فريق Attractive Home في دبي.',
    'Seven wardrobe collections for walk-in dressing rooms and fitted bedroom storage. Planned around your room, made to order and installed by Attractive Home in Dubai.':
        'سبع مجموعات خزائن لغرف الملابس وخزائن غرف النوم المدمجة. تُخطَّط حسب غرفتك وتُصنع حسب الطلب ويركّبها فريق Attractive Home في دبي.',
    'Kitchens | Attractive Home': 'المطابخ | Attractive Home', 'Wardrobes | Attractive Home': 'الخزائن | Attractive Home',
    'Kitchens made for': 'مطابخ مصمّمة', 'the way you live.': 'على طريقة حياتك.',
    'Wardrobes built once,': 'خزائن تُصنع مرة واحدة،', 'loved for years.': 'وتبقى محبوبة لسنوات.',
    'Six collections, each planned around your room and built to order.': 'ست مجموعات، كل واحدة تُخطَّط حسب غرفتك وتُصنع حسب الطلب.',
    'Seven collections for dressing rooms and fitted bedroom storage.': 'سبع مجموعات لغرف الملابس وخزائن غرف النوم المدمجة.',
    'Cabinetry planned around your home': 'خزائن تُخطَّط حسب منزلك', 'Storage planned around the room': 'تخزين يُخطَّط حسب الغرفة',
    'Not a set of': 'ليست مجموعة', 'standard units.': 'وحدات جاهزة.', 'Start with': 'ابدأ', 'what you own.': 'بما تملكه.',
    'Every kitchen starts with the architecture of the house and how you actually cook, store and host. We resolve layout, proportions, sightlines, finishes and lighting together, so the result works as one piece of joinery.':
        'يبدأ كل مطبخ من عمارة البيت ومن طريقتك الفعلية في الطهي والتخزين والضيافة. نحسم المخطط والنِسب وخطوط النظر والتشطيبات والإضاءة معاً، فتكون النتيجة قطعة نجارة واحدة متكاملة.',
    'A good wardrobe begins with what goes in it: how much hangs, how much folds, what you reach for every day. From there we plan walk-in rooms, floor-to-ceiling runs and islands, with glass fronts and lighting where they help.':
        'الخزانة الجيدة تبدأ بما سيوضع فيها: كم يُعلَّق وكم يُطوى وما تستخدمه كل يوم. ومن هناك نخطط غرف الملابس والخزائن من الأرض إلى السقف والجزر، مع واجهات زجاجية وإضاءة حيث تفيد.',
    'Choose a collection as a starting point. Fronts, colours, handles and internal fittings are all specified for your project.':
        'اختر مجموعة كنقطة انطلاق. الواجهات والألوان والمقابض والتجهيزات الداخلية كلها تُحدَّد خصيصاً لمشروعك.',
    'The collections': 'المجموعات', 'Six kitchens,': 'ستة مطابخ،', 'Seven wardrobes,': 'سبع خزائن،', 'one standard of finish.': 'بمستوى تشطيب واحد.',
    'Features and finishes': 'المزايا والتشطيبات', 'Considered in': 'مدروسة في', 'every detail.': 'كل تفصيل.',
    'Floor-to-ceiling cabinetry': 'خزائن من الأرض إلى السقف', 'Integrated appliances': 'أجهزة مدمجة', 'Island storage': 'تخزين في الجزيرة',
    'Deep drawers': 'أدراج عميقة', 'Pantry systems': 'أنظمة خزانة المؤن', 'Concealed storage': 'تخزين مخفي', 'Integrated lighting': 'إضاءة مدمجة',
    'Timber veneer': 'قشرة خشب', 'High-gloss and matte lacquer': 'لاكيه لامع ومطفي', 'Stone worktops': 'أسطح عمل حجرية',
    'Glass-front cabinetry': 'خزائن بواجهات زجاجية', 'Tailored interiors': 'تقسيمات داخلية مخصصة', 'Shoe and bag display': 'عرض الأحذية والحقائب',
    'How it works': 'كيف نعمل', 'Three steps to': 'ثلاث خطوات نحو', 'your new kitchen.': 'مطبخك الجديد.', 'your new wardrobe.': 'خزانتك الجديدة.',
    'Consultation': 'الاستشارة', 'Design': 'التصميم', 'Installation': 'التركيب',
    'Tell us how you use the space and what you have in mind.': 'أخبرنا كيف تستخدم المساحة وما الذي تتخيّله.',
    'We draw your layout and show you the finishes in 3D.': 'نرسم مخططك ونعرض عليك التشطيبات بتصوّر ثلاثي الأبعاد.',
    'Our team installs everything and hands over a finished room.': 'يركّب فريقنا كل شيء ويسلّمك غرفة مكتملة.',
    'Ready for': 'جاهز', 'a new kitchen?': 'لمطبخ جديد؟', 'a new wardrobe?': 'لخزانة جديدة؟',
    'Kitchen collection': 'مجموعة مطابخ', 'Wardrobe collection': 'مجموعة خزائن', 'Kitchen and wardrobe collection': 'مجموعة مطابخ وخزائن',
    'Style': 'الطراز', 'Suited to': 'مناسبة لـ', 'Finishes': 'التشطيبات',
    'About the collection': 'عن المجموعة', 'in detail.': 'بالتفصيل.', 'Where it works': 'أين تناسب', 'Made for': 'مصمّمة', 'these spaces.': 'لهذه المساحات.',
    'Colours and finishes': 'الألوان والتشطيبات', 'Choose': 'اختر', 'your finish.': 'تشطيبك.',
    'Colours on screen are a guide. We bring physical samples to your consultation.': 'الألوان على الشاشة تقريبية. نحضر معنا عيّنات حقيقية إلى الاستشارة.',
    'More collections': 'مجموعات أخرى', 'Previous collection': 'المجموعة السابقة', 'Next collection': 'المجموعة التالية',
    'All kitchens': 'جميع المطابخ', 'All wardrobes': 'جميع الخزائن', 'Interested in': 'مهتم', 'this collection?': 'بهذه المجموعة؟',
    'Collection images show typical designs. Final finishes and fittings are confirmed in your quotation.': 'صور المجموعات تعرض تصاميم نموذجية. التشطيبات والتجهيزات النهائية تُؤكَّد في عرض السعر.',
    'Liwa collection': 'مجموعة ليوا', 'Noor collection': 'مجموعة نور', 'Aura collection': 'مجموعة أورا', 'Marina collection': 'مجموعة مارينا', 'Layla collection': 'مجموعة ليلى',
    'Qasr collection': 'مجموعة قصر', 'Zen collection': 'مجموعة زِن', 'Regent collection': 'مجموعة ريجنت', 'Olympia collection': 'مجموعة أوليمبيا',
})

ROOMS = {
    'Lobby': 'اللوبي', 'Ground Hall': 'صالة الطابق الأرضي', 'Majlis': 'المجلس', 'Dining': 'غرفة الطعام', 'Office': 'المكتب',
    'Kitchen': 'المطبخ', 'Dirty Kitchen': 'المطبخ التحضيري', 'Livingroom': 'غرفة المعيشة', 'Gym': 'النادي الرياضي',
    'Prayer Room': 'المصلى', 'Bedroom 1': 'غرفة النوم 1', 'Bedroom 2': 'غرفة النوم 2', 'Bedroom 3': 'غرفة النوم 3',
    'Bedroom 4': 'غرفة النوم 4', 'Guest Bedroom': 'غرفة نوم الضيوف', 'Hall': 'الصالة', 'Living': 'المعيشة',
    'Landscape': 'تنسيق الحدائق', 'Master Bedroom': 'غرفة النوم الرئيسية', 'Entrance': 'المدخل', 'Guest Room': 'غرفة الضيوف',
    'Familly sitting': 'جلسة العائلة', 'Pantry': 'غرفة التحضير', 'Salon': 'الصالون', 'Bedroom': 'غرفة النوم',
    "Mira's Bedroom": 'غرفة نوم ميرا', 'Eissa Bedroom': 'غرفة نوم عيسى', 'Hall & Kitchen': 'الصالة والمطبخ',
    'Girl Bedroom': 'غرفة نوم البنت', 'Laundry': 'غرفة الغسيل', 'Master Bathroom': 'الحمام الرئيسي', 'Bathroom 1': 'الحمام 1',
    'Bathroom 2': 'الحمام 2', 'Guest Bathroom': 'حمام الضيوف', 'Play': 'غرفة الألعاب', 'Z-First': 'الطابق الأول',
    'Entrance & Living': 'المدخل والمعيشة', 'Bathroom': 'الحمام', 'Boy Bedroom 1': 'غرفة نوم الولد 1',
    'Boy Bedroom 2': 'غرفة نوم الولد 2', 'Hall Roof': 'صالة السطح', 'Laundry Room': 'غرفة الغسيل', 'Men Majlis': 'مجلس الرجال',
    'Omer Bedroom': 'غرفة نوم عمر', 'Boy Bedroom': 'غرفة نوم الولد', 'Ground': 'الطابق الأرضي', 'First Floor': 'الطابق الأول',
    'Ground Floor': 'الطابق الأرضي',
}
_rooms_l = {k.lower(): v for k, v in ROOMS.items()}

def _room(m, tr): return ROOMS.get(m.group(0))
def _rooms(m, tr):
    parts = m.group(0).split(', ')
    return '، '.join(ROOMS[p] for p in parts) if len(parts) > 1 and all(p in ROOMS for p in parts) else None
def _name(n, tr): return STRINGS.get(n)
def _alt(m, tr):
    name, room, cat = _name(m.group(1), tr), m.group(2), CAT.get(m.group(3))
    if not name or not cat: return None
    if room:
        r = _rooms_l.get(room[2:])
        if not r: return None
        return f'{name}، {r}، {cat} من {BRAND}'
    return f'{name}، مشروع {cat} من {BRAND}'
def _title(m, tr):
    name, cat = _name(m.group(1), tr), CAT.get(m.group(2).lower())
    return f'{name} | مشروع {cat} من {BRAND}' if name and cat else None
def _desc(m, tr):
    name, cat = _name(m.group(1), tr), CAT.get(m.group(2))
    return (f'{name}: مشروع {cat} من {BRAND}، استوديو التصميم الداخلي ومقاول التشطيبات في دبي. شاهد صور المشروع.') if name and cat else None
def _photos(m, tr):
    n = int(m.group(1)); return f'{n} صور' if 3 <= n <= 10 else f'{n} صورة'

_C = '(architectural design|interior design|fit-out interiors)'
PATTERNS = [
    (re.compile(r'^(\d+) photos$'), _photos),
    (re.compile(r'^(.+?)(, [^,]+)?, ' + _C + r'(?: project in the UAE)? by Attractive Home$'), _alt),
    (re.compile(r'^(.+) \| (Architectural Design|Interior Design|Fit-Out Interiors) Project by Attractive Home$'), _title),
    (re.compile(r'^(.+): a ' + _C + r' project by Attractive Home, the Dubai interior design studio and fit-out contractor\. View the project photos\.$'), _desc),
    (re.compile(r'^.+$'), _room),
    (re.compile(r'^.+, .+$'), _rooms),
]

# Arabic text for the pre-filled WhatsApp messages
WA = {
    "Hello%20Attractive%20Home%2C%20I%27d%20like%20to%20book%20a%20free%20design%20consultation.": 'مرحباً Attractive Home، أرغب في حجز استشارة تصميم مجانية.',
    "Hello%20Attractive%20Home%2C%20I%20have%20a%20question%20about%20my%20project.": 'مرحباً Attractive Home، لدي سؤال عن مشروعي.',
}
