import colorsys
import streamlit as st
import streamlit.components.v1 as components

# --- SAYFA YAPILANDIRMASI ---
st.set_page_config(
    page_title="99 Esma-i Hüsna | Risale-i Nur Külliyatı Kapsamlı Portalı",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- ÖZEL CSS STİLLERİ ---
st.markdown(
    """
    <style>
    .esma-card, .scroll-box, .main-header, .sub-header, .marquee-wrapper, p, h3, div {
        -webkit-user-select: none !important;
        -moz-user-select: none !important;
        -ms-user-select: none !important;
        user-select: none !important;
    }

    .stApp {
        background: radial-gradient(circle at top, #0f172a 0%, #111827 55%, #090d16 100%);
        color: #f8fafc;
    }

    .main-header {
        font-size: clamp(20px, 4.2vw, 32px);
        font-weight: 800;
        color: #f8fafc;
        text-align: center;
        margin: 8px 0 4px 0;
        letter-spacing: 0.3px;
    }

    .sub-header {
        font-size: clamp(12px, 2.5vw, 15px);
        color: #cbd5e1;
        text-align: center;
        margin-bottom: 16px;
        padding: 0 8px;
    }

    .marquee-wrapper {
        width: 100%;
        overflow: hidden;
        background: linear-gradient(90deg, #451a03 0%, #78350f 50%, #451a03 100%);
        border: 1.5px solid #f59e0b;
        border-radius: 12px;
        padding: 10px 0;
        margin-bottom: 16px;
        box-shadow: 0 6px 20px rgba(245, 158, 11, 0.22);
    }

    .marquee-track {
        display: inline-block;
        white-space: nowrap;
        padding-left: 100%;
        animation: kayan-hadis 26s linear infinite;
        font-size: clamp(13px, 2.8vw, 18px);
        font-weight: 900;
        color: #fef3c7;
        letter-spacing: 0.8px;
    }

    .marquee-wrapper:hover .marquee-track {
        animation-play-state: paused;
    }

    @keyframes kayan-hadis {
        0%   { transform: translate3d(0, 0, 0); }
        100% { transform: translate3d(-100%, 0, 0); }
    }

    .hero-visual {
        width: 100%;
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(251, 191, 36, 0.45);
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
        margin-bottom: 18px;
    }

    .esma-card {
        background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
        color: #0f172a;
        padding: clamp(16px, 3.5vw, 28px);
        border-radius: 16px;
        border: 2px solid #d97706;
        margin: 14px 0 22px 0;
        box-shadow: 0 14px 30px rgba(0, 0, 0, 0.35);
        scroll-margin-top: 16px;
    }

    .esma-top {
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 12px;
        margin-bottom: 16px;
    }

    .esma-title {
        font-size: clamp(22px, 4.5vw, 30px);
        font-weight: 800;
        color: #1e3a8a;
        margin: 0;
    }

    .esma-arabic {
        font-size: clamp(28px, 6vw, 42px);
        font-weight: 700;
        color: #92400e;
        direction: rtl;
        line-height: 1.2;
    }

    .scroll-box {
        max-height: 280px;
        overflow-y: auto;
        background-color: #fefce8;
        padding: 16px;
        border-radius: 10px;
        border: 1px solid #eab308;
        font-size: 14.5px;
        color: #713f12;
        margin-top: 6px;
        line-height: 1.65;
    }

    .st-key-esma_ana_sayfa_btn button {
        background: linear-gradient(135deg, #1e3a8a 0%, #0f172a 100%) !important;
        color: #fde68a !important;
        border: 1.5px solid #d97706 !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        padding: 8px 16px !important;
    }

    .st-key-esma_ana_sayfa_btn button:hover {
        filter: brightness(1.12) !important;
    }

    .legal-section-wrapper {
        background-color: #f4f7fa;
        padding: clamp(18px, 3.5vw, 28px);
        border-radius: 16px;
        margin-top: 30px;
        color: #0f172a;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.25);
    }

    .legal-main-heading {
        font-size: clamp(20px, 3.5vw, 26px);
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .legal-beige-card {
        background-color: #f3ead8;
        border-left: 5px solid #8a642c;
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 16px;
        color: #2c2419;
        font-size: 14.5px;
        line-height: 1.65;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
    }

    .legal-card-title {
        font-size: 15px;
        font-weight: 800;
        color: #7c5824;
        margin-bottom: 10px;
        letter-spacing: 0.3px;
    }

    .legal-warning-banner {
        background-color: #fcf4d9;
        border-radius: 10px;
        padding: 12px 18px;
        margin-bottom: 16px;
        color: #8a6d1c;
        font-weight: 600;
        font-size: 14.5px;
    }

    .legal-list {
        list-style-type: disc;
        padding-left: 22px;
        margin: 0;
        color: #1e293b;
        font-size: 14.5px;
        line-height: 1.75;
    }

    .legal-list li {
        margin-bottom: 6px;
    }

    div[data-testid="stHorizontalBlock"] {
        gap: 6px !important;
    }

    @media (max-width: 640px) {
        .stButton > button {
            padding: 8px 4px !important;
            font-size: 11px !important;
            min-height: 54px !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- KAYAR HADİS ŞERİDİ ---
st.markdown(
    """
    <div id="ust-ana-sayfa" class="marquee-wrapper" role="marquee" aria-label="Hadis-i Şerif">
        <div class="marquee-track">
            ✦ "ALLAH'IN DOKSAN DOKUZ İSMİ VARDIR; KİM ONLARI SAYAR / EZBERLERSE CENNETE GİRER." — KAYNAK: SAHİH-İ BUHARİ, ŞURÛT 18, DEAVÂT 68; SAHİH-İ MÜSLİM, ZİKİR 5-6 ✦
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- ESMA-İ HÜSNA SVG GÖRSEL ---
st.markdown(
    """
    <div class="hero-visual">
        <svg viewBox="0 0 1200 280" width="100%" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#0b132b"/>
                    <stop offset="50%" stop-color="#1c2541"/>
                    <stop offset="100%" stop-color="#3a1c1a"/>
                </linearGradient>
                <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#f59e0b"/>
                    <stop offset="50%" stop-color="#fde68a"/>
                    <stop offset="100%" stop-color="#d97706"/>
                </linearGradient>
                <radialGradient id="glow" cx="50%" cy="50%" r="50%">
                    <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.35"/>
                    <stop offset="100%" stop-color="#fbbf24" stop-opacity="0"/>
                </radialGradient>
            </defs>
            <rect width="1200" height="280" fill="url(#bgGrad)"/>
            <circle cx="600" cy="140" r="220" fill="url(#glow)"/>
            <g stroke="url(#goldGrad)" stroke-width="1.5" fill="none" opacity="0.55">
                <polygon points="150,40 185,105 250,140 185,175 150,240 115,175 50,140 115,105"/>
                <polygon points="1050,40 1085,105 1150,140 1085,175 1050,240 1015,175 950,140 1015,105"/>
                <circle cx="600" cy="140" r="112" stroke-dasharray="6 6"/>
                <circle cx="600" cy="140" r="96"/>
            </g>
            <g fill="#fde68a" opacity="0.7">
                <circle cx="310" cy="60" r="2.5"/><circle cx="350" cy="45" r="2"/><circle cx="850" cy="45" r="2"/><circle cx="890" cy="60" r="2.5"/>
                <circle cx="310" cy="220" r="2.5"/><circle cx="350" cy="235" r="2"/><circle cx="850" cy="235" r="2"/><circle cx="890" cy="220" r="2.5"/>
            </g>
            <text x="600" y="118" text-anchor="middle" fill="url(#goldGrad)" font-size="68" font-family="serif" font-weight="bold">
                ﷽  أَسْمَاءُ اللَّهِ الْحُسْنَى
            </text>
            <text x="600" y="176" text-anchor="middle" fill="#f8fafc" font-size="28" font-family="sans-serif" font-weight="700" letter-spacing="3">
                99 ESMA-İ HÜSNA PORTALI
            </text>
            <text x="600" y="214" text-anchor="middle" fill="#fde68a" font-size="16" font-family="sans-serif" letter-spacing="1.5">
                RİSALE-İ NUR KÜLLİYATI EKSENLİ MANEVİ VE AKADEMİK TETKİK ARŞİVİ
            </text>
        </svg>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- BAŞLIK ---
st.markdown(
    '<p class="main-header">📖 99 Esma-i Hüsna: Risale-i Nur Eksenli Kapsamlı Tetkik Portalı</p>',
    unsafe_allow_html=True,
)
st.markdown(
    '<p class="sub-header">Bu yazılım tamamen manevi gelişim, bilgi paylaşımı ve akademik amaçlarla geliştirilmiştir.</p>',
    unsafe_allow_html=True,
)

# --- TÜRKÇE METİN SABİTLERİ ---
t = {
    "meaning": "1. Anlamı ve Kaynağı:",
    "verse": "2. İlgili Ayet ve Suresi:",
    "hadith": "3. İlgili Hadis-i Şerif:",
    "risale": "4. Bediüzzaman Said Nursi Hazretlerinin Risale'deki Detaylı Örneği:",
    "source": "Kaynak:",
    "work_source": "Eser Kaynağı:",
    "home_btn": "🏠 Ana Sayfa",
    "legal_heading": "Hukuki Bildirim ve Kullanım Şartları",
    "legal_card_title": "KAYNAKÇA, YAPAY ZEKÂ VE YASAL BİLGİLENDİRME",
    "legal_p1": "Bu platformdaki içerikler yapay zekâ destekli sistemlerle derlenmiştir. İlmî doğruluk için temel eserlere ve Diyanet kaynaklarına başvurulmalıdır.",
    "legal_p2": "Bilgilendirme amaçlıdır; resmî fetva niteliği taşımaz, ticareti yapılmaz ve 5846 Sayılı Fikir ve Sanat Eserleri Kanunu kapsamında izinsiz kopyalanamaz.",
    "legal_warning": "Lütfen kullanım hükümlerini dikkatlice okuyunuz.",
    "legal_item_1": "<strong>1. Amaç ve Kapsam:</strong> Bilgilendirme, eğitim ve farkındalık.",
    "legal_item_2": "<strong>2. Ticari Kullanım Yasağı:</strong> Satılamaz, kiralanamaz, pazarlanamaz.",
    "legal_item_3": "<strong>3. Telif ve Kopyalama Yasağı:</strong> 5846 Sayılı Fikir ve Sanat Eserleri Kanunu kapsamında korunur.",
    "legal_item_4": "<strong>4. Sorumluluk Reddi:</strong> Resmî fetva yerine geçmez; Diyanet kaynaklarına başvurunuz.",
}

# --- 99 ESMA-İ HÜSNA VERİ TABANI ---
_OZEL_KAYITLAR = {
    1: {
        "isim": "Allah",
        "arapca": "الله",
        "anlamı": "Bütün ilahi isimleri ve sıfatları kapsayan, esma-i hüsnanın en büyük (ism-i azam) ve zatı muteber olan özel ismi.",
        "anlam_kaynagi": "Kur'an-ı Kerim ve Arap lügat ilmi (Kamus-u Muhit, Lisanü'l-Arab)",
        "ayet": "Şüphesiz ben Allah'ım. Benden başka ilah yoktur. Öyleyse bana ibadet et...",
        "ayet_sure": "Taha Suresi, 14. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Şüphesiz Allah katında en sevimli sözler dörttür: Sübhanallahi ve'l-hamdü lillahi ve la ilahe illallahu vellahu ekber...'",
        "hadis_kaynagi": "Sahih-i Müslim, Âdâb, 12",
        "risale_ornek": "Bediüzzaman Said Nursi Hazretleri, 'Allah' ismini bütün esmanın tahtında bir sultan, merkezî bir nokta olarak açıklar. Kâinattaki mucizevi sanatlar ve ilahi tecelliler bu ismin etrafında halkalanır.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Şualar (Birinci Şua / İsm-i Azam)",
    },
    2: {
        "isim": "Ar-Rahman",
        "arapca": "الرحمن",
        "anlamı": "Dünyada bütün mahlukata, ayırt etmeksizin rızık, şefkat ve merhamet eden.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır, Hak Dini Kur'an Dili Tefsiri",
        "ayet": "Rahman, Kur'an'ı öğretti. İnsanı yarattı, ona beyanı öğretti.",
        "ayet_sure": "Rahman Suresi, 1-4. Ayetler",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "'Allah rahmeti yarattığı gün yüz parça yaptı; doksan dokuzunu kendi katında tuttu, yeryüzüne bir parçasını indirdi. İşte bu parça sebebiyledir ki yaratıklar birbirine merhamet eder.'",
        "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 55; Müslim, Tevbe, 11",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki şefkatli annelerin yavrularına düşkünlüğünü, bahar mevsimindeki rızık bolluğunu ve mahlukata edilen genel ihsanları 'Rahman' isminin geniş tecellisi olarak açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Sözler (33. Söz)",
    },
    3: {
        "isim": "Ar-Rahim",
        "arapca": "الرحيم",
        "anlamı": "Ahirette sadece mümin kullarına sonsuz ihsan, ikram ve merhamette bulunan.",
        "anlam_kaynagi": "İmam Gazali, Al-Maqsad al-Asna",
        "ayet": "...Ve O, müminlere karşı çok merhametlidir (Rahim'dir).",
        "ayet_sure": "Ahzab Suresi, 43. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "'Müminlerin imanları sebebiyle Allah onları ahirette Rahim ismiyle hususi rahmetine mazhar kılacak ve Cennet'te in'am eylayecektir.'",
        "hadis_kaynagi": "Tirmizi, Deavat, 82 (Mefhumu)",
        "risale_ornek": "Bediüzzaman Hazretleri Rahman ismini dünya mutfağındaki genel ikramlara benzetirken, Rahim ismini ise o mutfaktaki özel lezzetlerin iman sahiplerine ikram edilmesi olarak izah eder.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Lem'alar (30. Lem'a / İsm-i Rahim)",
    },
    4: {
        "isim": "El-Melik",
        "arapca": "الملك",
        "anlamı": "Kâinatın ve her şeyin hakiki sahibi, mutlak hükümdarı ve yöneticisi.",
        "anlam_kaynagi": "Fahreddin er-Razi, Levamiu'l-Bayyinat",
        "ayet": "Mutlak hükümranlık elinde olan Allah, yüceler yücesidir. O, her şeye hakkıyla gücü yetendir.",
        "ayet_sure": "Mülk Suresi, 1. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "'Kıyamet günü yeryüzü O'nun avucunda olacak, gökleri de sağ eline dürüp bükerek 'Ben Melik'im, nerede yeryüzünün kralları?' diyecektir.'",
        "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 19",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki muazzam saltanat ve nizam-ı ekserinin, kainat sarayındaki memurların ancak mutlak bir 'Melik' isminin celaliyle idare edilebileceğini açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat (20. Mektup)",
    },
    5: {
        "isim": "El-Kuddus",
        "arapca": "القدوس",
        "anlamı": "Her türlü eksiklikten, kusurdan, acizlikten ve noksanlıktan münezzeh olan, tertemiz.",
        "anlam_kaynagi": "İbn Manzur, Lisanü'l-Arab",
        "ayet": "Göklerde ve yerde ne varsa O'nu tesbih eder. O, Aziz'dir, Hakim'dir.",
        "ayet_sure": "Cuma Suresi, 1. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "Hz. Aişe (r.anha) validemizden rivayet edildiğine göre Resulullah (s.a.v.) rükû ve secdelerinde 'Sübbuğun Kuddusün, Rabbü'l-meliketi ve'r-ruh' derdi.",
        "hadis_kaynagi": "Sahih-i Müslim, Salat, 223",
        "risale_ornek": "Bediüzzaman Hazretleri 30. Lem'a'da 'Kuddus' ismini kâinat sarayındaki daimi temizlik nizamı ile açıklar: Eğer kâinatta bu daimi temizlik olmasaydı mahlukat murdarlıktan boğulurdu.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Lem'alar (30. Lem'a / İsm-i Kuddus)",
    },
    6: {
        "isim": "Es-Selam",
        "arapca": "السلام",
        "anlamı": "Her türlü tehlikeden kurtaran, esenlik veren, kullarına selamet bahşeden.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır Tefsiri",
        "ayet": "O, kendisinden başka ilah olmayan Allah'tır; Melik'tir, Kuddus'tür, Selam'dır...",
        "ayet_sure": "Haşr Suresi, 23. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "Resulullah (s.a.v.) namazdan çıktığında üç defa 'Estağfirullah' der, ardından şöyle dua ederdi: 'Allahümme ente's-selâmü ve minke's-selâm...'",
        "hadis_kaynagi": "Sahih-i Müslim, Mesacid, 135",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki fırtınalar içinde mahlukatın güven bulmasını, anne karnındaki ceninin selametle dünyaya gelmesini 'Selam' isminin tecellisiyle izah eder.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Şualar (3. Şua)",
    },
    7: {
        "isim": "El-Mümin",
        "arapca": "المؤمن",
        "anlamı": "Güven veren, emniyet sağlayan, kullarını koruyup inançlarını tasdik eden.",
        "anlam_kaynagi": "Kamus-u Muhit",
        "ayet": "...O, kendisinden başka ilah olmayan... Mümin'dir...",
        "ayet_sure": "Haşr Suresi, 23. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "'Mümin, insanların canlarının ve mallarının kendisine karşı emniyette olduğu kimsedir.'",
        "hadis_kaynagi": "Tirmizi, İman, 2; Nesai, İman, 8",
        "risale_ornek": "Bediüzzaman Hazretleri, kalplere verilen iman nurunun ve emniyet duygusunun doğrudan 'Mümin' isminin bir lütfu olduğunu vurgular.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mesnevi-i Nuriye",
    },
    8: {
        "isim": "El-Müheymin",
        "arapca": "المهيمن",
        "anlamı": "Gözeten, koruyan, her şeyi görüp denetimi altında tutan.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "...Müheymin'dir, Aziz'dir...",
        "ayet_sure": "Haşr Suresi, 23. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "'Kulum bana bir karış yaklaşırsa ben ona bir kulaç yaklaşırım... O beni yalnız başına zikrederse ben de onu kendi katımda zikrederim (gözetlerim).'",
        "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 50",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki hiçbir zerratın başıboş bırakılmadığını, her birinin Hak Teala tarafından titizlikle gözetildiğini bu ismin tecellisiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Asa-yı Musa",
    },
    9: {
        "isim": "El-Aziz",
        "arapca": "العزيز",
        "anlamı": "İzzet sahibi, mutlak galip, mağlup edilmesi mümkün olmayan, yegâne güçlü.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "Şüphesiz Allah Aziz'dir, intikam sahibidir.",
        "ayet_sure": "Ali İmran Suresi, 4. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "'Aziz ve celil olan Allah buyurur ki: İzzet benim ridasım, kibriya ise izarımıdır; kim bunlardan biri konusunda benimle çekişirse ona azap ederim.'",
        "hadis_kaynagi": "Sahih-i Müslim, Birr, 136",
        "risale_ornek": "Bediüzzaman Hazretleri, en aciz mahlukatın bile devasa güçlere karşı galip gelmesini (örneğin bal arısının savunma mekanizmasını) Aziz isminin zayıflara verdiği kudretle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Sözler (32. Söz)",
    },
    10: {
        "isim": "El-Cebbar",
        "arapca": "الجبار",
        "anlamı": "Kırıkları onaran, eksikleri tamamlayan, iradesini her durumda geçiren.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "...Aziz'dir, Cebbar'dır, Mütekebbir'dir...",
        "ayet_sure": "Haşr Suresi, 23. Ayet",
        "ayet_kaynagi": "Kur'an-ı Kerim Meali",
        "hadis": "'Kıyamet gününde büyüklük taslayanlar (cebbarlar), insan suretinde küçük karıncalar gibi haşrolunurlar; her taraftan onları zillet bürür.'",
        "hadis_kaynagi": "Tirmizi, Kıyamet, 47",
        "risale_ornek": "Bediüzzaman Hazretleri, kırılan kemiklerin kaynamasını, solan baharın yeniden diriltilmesini ve ezilenlerin haklarının alınmasını 'Cebbar' isminin onarıcı tecellisi olarak nitelendirir.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Lem'alar",
    },
    11: {
        "isim": "El-Mütekebbir",
        "arapca": "المتكبر",
        "anlamı": "Büyüklük ve azamette eşi olmayan, her şeyde büyüklüğünü gösteren.",
        "anlam_kaynagi": "Lisanü'l-Arab",
        "ayet": "O, kendisinden başka ilah olmayan Allah'tır; Melik'tir, Kuddus'tür, Selam'dır...",
        "ayet_sure": "Haşr Suresi, 23. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Kibriya (büyüklük) benim ridasımdır, kim onunla benimle yarışmaya kalkarsa onu sırtüstü cehenneme atarım.'",
        "hadis_kaynagi": "Ebu Davud, Libas, 3; İbn Mace, Zühd, 16",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki haşmetli eserlerin ve dağlar gibi azametli mahlukatın tek sahibinin büyüklüğünü ispat ettiğini belirtir.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    12: {
        "isim": "El-Halık",
        "arapca": "الخالق",
        "anlamı": "Yoktan var eden, ölçüye göre yaratan ve şekil veren.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "O, yaratan, yoktan var eden, şekil veren Allah'tır.",
        "ayet_sure": "Haşr Suresi, 24. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Allah mahlukatı yarattığı zaman, kendi katındaki Arş'ın üzerinde yazılı olan şu sözü yazdı: Şüphesiz rahmetim gazabımı geçmiştir.'",
        "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 15",
        "risale_ornek": "Bediüzzaman Hazretleri, her bir zerrede ve canlıda hiçbir örnek olmaksızın yapılan mucizevi yaratılışı Halık isminin daimi tecellisiyle izah eder.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 33. Söz",
    },
    13: {
        "isim": "El-Bari",
        "arapca": "الباري",
        "anlamı": "Örneksiz ve kusursuz olarak uyumlu yaratan.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "O, Halık'tır, Bari'dir, Musavvir'dir...",
        "ayet_sure": "Haşr Suresi, 24. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Resulullah (s.a.v.) gece kalktığında Tefekkür ve Teheccüt dualarında 'Allahümme Rabbe Cebraile ve Mikaile ve İsrafile, Fatires-semavati ve'l-ardı...' diye dua ederdi.",
        "hadis_kaynagi": "Sahih-i Müslim, Salatü'l-Müsafirin, 200",
        "risale_ornek": "Bediüzzaman Hazretleri, uzuvların birbiriyle olan mükemmel ahenk ve dengesini Bari isminin kusursuz icraatıyla açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    14: {
        "isim": "El-Musavvir",
        "arapca": "المصور",
        "anlamı": "Varlıklara en güzel biçimini ve ayırt edici suretini veren.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "Rahim olan Allah sizi rahimlerde dilediği gibi şekillendirir.",
        "ayet_sure": "Ali İmran Suresi, 6. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Allah insanı kendi suretinde (onurlandırarak) yaratmıştır.'",
        "hadis_kaynagi": "Sahih-i Buhari, İtisam, 1; Müslim, Birr, 115",
        "risale_ornek": "Bediüzzaman Hazretleri, yeryüzündeki milyarlarca insan yüzünün aynı malzemeden yapılmasına rağmen birbirinden tamamen farklı ve tanınabilir olmasını Musavvir isminin mucizesi olarak vurgular.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a",
    },
    15: {
        "isim": "El-Gaffar",
        "arapca": "الغفار",
        "anlamı": "Günahları örten, mağfireti ve bağışlaması çok olan.",
        "anlam_kaynagi": "Kamus-u Muhit",
        "ayet": "Şüphesiz ben, tevbe eden, iman edip salih amel işleyen, sonra da doğru yola giren kimse için Gaffar'ım.",
        "ayet_sure": "Taha Suresi, 82. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Ey ademoğlu! Sen bana dua ettiğin ve benden bağışlanma dilediğin sürece, işlediğin günahlar ne kadar çok olursa olsun onları affederim ve buna aldırmam.'",
        "hadis_kaynagi": "Tirmizi, Deavat, 98",
        "risale_ornek": "Bediüzzaman Hazretleri, kulların kusurlarını ve çirkinliklerini gece örtüsü gibi örten ve affeden ilahi merhameti Gaffar ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
    },
    16: {
        "isim": "El-Kahhar",
        "arapca": "القهار",
        "anlamı": "Her şeyi mutlak egemenliği altında tutan, isyankar ve zalimleri kahreden.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "O, her şey üzerinde mutlak hakim olan Kahhar'dır.",
        "ayet_sure": "Ra'd Suresi, 16. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Resulullah (s.a.v.) gece namazlarında 'La ilahe illallahü'l-vahidü'l-kahhar, rabbü's-semavati ve'l-ardı ve ma beynehüma...' diyerek dua ederdi.",
        "hadis_kaynagi": "Nesai, Amalü'l-Yevm ve'l-Leyle, 854",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki nizama karşı gelen ve fesat çıkaran unsurların Kahhar isminin celaliyle tesirsiz hale getirildiğini açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Şualar",
    },
    17: {
        "isim": "El-Vehhab",
        "arapca": "الوهاب",
        "anlamı": "Karşılıksız bol bol ihsan eden, lütuf ve inayet sahibi.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "Yoksa aziz ve vehhab olan Rabbinin hazineleri onların yanında mı?",
        "ayet_sure": "Sad Suresi, 9. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Hz. Ebubekir'in rivayet ettiği duada Resulullah (s.a.v.) 'Allahümme inni zalemtü nefsi zulmen kesiran...' derken Vehhab ismini sena etmiştir.",
        "hadis_kaynagi": "Sahih-i Buhari, Deavat, 17",
        "risale_ornek": "Bediüzzaman Hazretleri, mahlukata hiçbir bedel istemeden sunulan nefes, su, ışık ve hayat gibi muazzam nimetleri Vehhab isminin cömertliğiyle izah eder.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    18: {
        "isim": "El-Rezzak",
        "arapca": "الرزاق",
        "anlamı": "Bütün mahlukatın rızkını veren ve ihtiyaçlarını karşılayan.",
        "anlam_kaynagi": "Lisanü'l-Arab",
        "ayet": "Şüphesiz rızık veren, mutlak kudret sahibi olan Allah'tır.",
        "ayet_sure": "Zariyat Suresi, 58. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Eğer siz Allah'a hakkıyla tevekkül etseydiniz, kuşların rızıklandırıldığı gibi siz de rızıklandırılırdınız; sabah aç karnına çıkıp akşam tok dönerler.'",
        "hadis_kaynagi": "Tirmizi, Zühd, 33; İbn Mace, Zühd, 14",
        "risale_ornek": "Bediüzzaman Hazretleri, dilsiz hayvanlardan derin denizlerdeki balıklara kadar en zayıf mahlukatın bile unutmaksızın rızkının verilmesini Rezzak isminin azametli mucizesi olarak gösterir.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Sözler (10. Söz)",
    },
    19: {
        "isim": "El-Fettah",
        "arapca": "الفتاح",
        "anlamı": "Her türlü güçlüğü kolaylaştıran, rahmet kapılarını açan ve hükmeden.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "De ki: Rabbimiz aramızı hak ile açar (fettah). O, her şeyi bilendir.",
        "ayet_sure": "Sebe Suresi, 26. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Resulullah (s.a.v.) mescide girerken 'Allahümme feteh li ebvabe rahmetike' diyerek Fettah isminin rahmet kapılarını aralamıştır.",
        "hadis_kaynagi": "Sahih-i Müslim, Salatü'l-Müsafirin, 71",
        "risale_ornek": "Bediüzzaman Hazretleri, kilitlenmiş gibi duran hallerin ve kışın ardından bahar kapılarının açılmasını Fettah isminin hikmetiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Lem'alar",
    },
    20: {
        "isim": "El-Alim",
        "arapca": "العليم",
        "anlamı": "Her şeyi en ince detayına kadar bilen, ilmi sınırsız olan.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "Şüphesiz sen Alim'sin, Hakim'sin.",
        "ayet_sure": "Bakara Suresi, 32. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Allah'ım! Gaybı bilmenle ve mahlukat üzerindeki kudretinle beni yaşat...'",
        "hadis_kaynagi": "Nesai, Sehiv, 62",
        "risale_ornek": "Bediüzzaman Hazretleri, atomdan yıldızlara kadar kâinattaki hiçbir şeyin ilminin Allah'ın ilminden gizli kalamayacağını Alim ismiyle delillendirir.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    21: {
        "isim": "El-Kabid",
        "arapca": "القابض",
        "anlamı": "Dilediğinin rızkını veya kalbini daraltan.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "Allah sıkar (kabzeder) ve açar...",
        "ayet_sure": "Bakara Suresi, 245. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Şüphesiz Allah tevbe edenin tevbesini kabul etmek için gece eliyle (rahmetiyle) gündüz günah işleyenin tevbesini kabul etmek için gündüz elini uzatır.'",
        "hadis_kaynagi": "Sahih-i Müslim, Tevbe, 31",
        "risale_ornek": "Bediüzzaman Hazretleri, insan ruhundaki kabz hallerinin, kâinattaki mevsimsel daralmaların bu isimle idare edildiğini belirtir.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
    },
    22: {
        "isim": "El-Basit",
        "arapca": "الباسط",
        "anlamı": "Rızkı genişleten, kalplere ferahlık ve bolluk veren.",
        "anlam_kaynagi": "Kamus-u Muhit",
        "ayet": "Allah sıkar ve genişletir (basit eder)...",
        "ayet_sure": "Bakara Suresi, 245. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Kim rızkının genişletilmesini veya ömrünün uzatılmasını arzu ederse, akrabalık haklarını gözetsin.'",
        "hadis_kaynagi": "Sahih-i Buhari, Büyü, 12; Müslim, Birr, 20-21",
        "risale_ornek": "Bediüzzaman Hazretleri, baharda yeryüzünün rahmetle genişletilmesini Basit isminin tecellisi olarak açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
    },
    23: {
        "isim": "El-Hafid",
        "arapca": "الخافض",
        "anlamı": "Kafirleri ve zalimleri alçaltan, gururluları zelil eden.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "O (kıyamet) alçaltıcıdır, yükselticidir.",
        "ayet_sure": "Vakıa Suresi, 3. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Kim Allah için tevazu gösterirse, Allah onu yükseltir; kim de büyüklük taslarsa Allah onu alçaltır.'",
        "hadis_kaynagi": "Sahih-i Müslim, Birr, 69",
        "risale_ornek": "Bediüzzaman Hazretleri, kibirlenen firavunların ve zalimlerin tarih boyunca nasıl alçaltıldığını Hafid ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Şualar",
    },
    24: {
        "isim": "El-Rafi",
        "arapca": "الرافع",
        "anlamı": "Şeref veren, dereceleri yükselten, müminleri aziz kılan.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "...Alçaltıcı, yükselticidir.",
        "ayet_sure": "Vakıa Suresi, 3. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Şüphesiz Allah bu kitapla (Kur'an ile) bazı kavimleri yükseltir, başkalarını da alçaltır.'",
        "hadis_kaynagi": "Sahih-i Müslim, Müsafirin, 269",
        "risale_ornek": "Bediüzzaman Hazretleri, iman ve ameliyle tevazu gösterenlerin manevi olarak makamlarının yükseltilmesini Rafi ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Şualar",
    },
    25: {
        "isim": "El-Muiz",
        "arapca": "المعز",
        "anlamı": "İstediğini aziz kılan, onurlandıran.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "Dilediğini aziz kılarsın, dilediğini zelil edersin.",
        "ayet_sure": "Ali İmran Suresi, 26. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'İzzet ve şeref ancak Allah'a, Resulüne ve müminlere mahsustur.'",
        "hadis_kaynagi": "Müsned-i Ahmed bin Hanbel",
        "risale_ornek": "Bediüzzaman Hazretleri, hakikat ehlinin izzetini ve manevi üstünlüğünü Muiz isminin tecellisiyle izah eder.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
    },
    26: {
        "isim": "El-Muzil",
        "arapca": "المضل",
        "anlamı": "Dilediğini hor ve hakir eden, zillet veren.",
        "anlam_kaynagi": "Lisanü'l-Arab",
        "ayet": "...Dilediğini zelil edersin.",
        "ayet_sure": "Ali İmran Suresi, 26. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Kim dünyada şöhret peşinde koşarsa veya kibirlenirse, kıyamet günü Allah onu zillet libasıyla hor kılacaktır.'",
        "hadis_kaynagi": "İbn Mace, Libas, 8",
        "risale_ornek": "Bediüzzaman Hazretleri, hakikate sırt çevirenlerin hak ettikleri zilleti Muzil ismi çerçevesinde bulduklarını belirtir.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
    },
    27: {
        "isim": "El-Semi",
        "arapca": "السميع",
        "anlamı": "Gizli açık her sesi, fısıltıyı en mükemmel işiten.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "O, her şeyi işiten ve görendir (Semi-i Basir).",
        "ayet_sure": "Şura Suresi, 11. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Hz. Havle bint Sa'sebe'nin mücadelesini anlatan ayet üzerine Hz. Aişe validemiz 'Bütün sesleri işitene hamd olsun, kadının sesini işittim de ben perdenin arkasından bazı yerlerini kaçırdım' buyurmuştur.",
        "hadis_kaynagi": "İbn Mace, Mukaddime, 13",
        "risale_ornek": "Bediüzzaman Hazretleri, milyarlarca mahlukun aynı anda yaptığı duaları ve yalvarışları birbirine karıştırmadan işitmesini Semi ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    28: {
        "isim": "El-Basir",
        "arapca": "البصير",
        "anlamı": "Her şeyi en ince detayına kadar gören, hiçbir şey gizli kalmayan.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "Şüphesiz Allah göklerin ve yerin gaybını bilir. Allah yaptıklarınızı görendir.",
        "ayet_sure": "Hucurat Suresi, 18. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'İhsan, Allah'ı görüyormuş gibi ibadet etmendir; çünkü sen O'nu görmesen de O seni kesinlikle görmektedir.'",
        "hadis_kaynagi": "Sahih-i Buhari, İman, 37; Müslim, İman, 5",
        "risale_ornek": "Bediüzzaman Hazretleri, karanlık gecede denizin dibindeki karıncanın hareketini dahi gören Basir isminin azametini misallerle anlatır.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    29: {
        "isim": "El-Hakem",
        "arapca": "الحكم",
        "anlamı": "Mutlak hakim, hak ile batılı ayıran, adil hüküm veren.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "Kıyamet günü Allah aranızda hükmedecektir.",
        "ayet_sure": "Hac Suresi, 69. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Şüphesiz hakem yalnız Allah'tır ve hüküm O'nundur.'",
        "hadis_kaynagi": "Ebu Davud, Edeb, 61",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki tüm yasal ve fıtri hükümlerin Hakem isminin adaletli kanunlarıyla yürütüldüğünü ifade eder.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Lem'alar",
    },
    30: {
        "isim": "El-Adl",
        "arapca": "العدل",
        "anlamı": "Mutlak adalet sahibi, zulmetmeyen.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "Rabbinin kelimesi doğruluk ve adaletle tamamlanmıştır.",
        "ayet_sure": "En'am Suresi, 115. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Adil olanlar, kıyamet gününde Rahman'ın katında nurdan minberler üzerinde olacaklardır.'",
        "hadis_kaynagi": "Sahih-i Müslim, İmaret, 18",
        "risale_ornek": "Bediüzzaman Hazretleri 30. Lem'a'da Adl ismini kâinattaki mizan esasıyla açıklar: Hiçbir zerre zayi olmaz, en küçük zulüm mahkeme-i kübrada karşılığını bulur.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a (İsm-i Adl)",
    },
    31: {
        "isim": "El-Latif",
        "arapca": "اللطيف",
        "anlamı": "Lütuf sahibi, en ince işlerin detaylarını bilen ve zarif ihsanlarda bulunan.",
        "anlam_kaynagi": "İmam Gazali",
        "ayet": "O latiftir, her şeyden haberdardır.",
        "ayet_sure": "Mülk Suresi, 14. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Şüphesiz Allah latiftir, her işin ince detaylarını bilir ve hikmetiyle tedbir eder.'",
        "hadis_kaynagi": "Tirmizi, Deavat, 89",
        "risale_ornek": "Bediüzzaman Hazretleri, en küçük hücrelerde ve tohumlarda muazzam planların saklanmasını Latif isminin zarafetiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a (İsm-i Latif)",
    },
    32: {
        "isim": "El-Habir",
        "arapca": "الخبير",
        "anlamı": "Her şeyin iç yüzünden, gizli hallerinden haberdar olan.",
        "anlam_kaynagi": "Kamus-u Muhit",
        "ayet": "O, hikmet sahibidir, her şeyden haberdardır (Habir).",
        "ayet_sure": "En'am Suresi, 18. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Hz. Ebubekir'e Resulullah (s.a.v.) sabah akşam okunacak bir dua öğrettiğinde '...ve ale'l-gaybi alimen ve habira' ibaresi yer almıştır.",
        "hadis_kaynagi": "Tirmizi, Deavat, 12; Ebu Davud, Edeb, 105",
        "risale_ornek": "Bediüzzaman Hazretleri, atomların derinliklerindeki nizamı ve kalplerin niyetlerini Habir isminin ihatasıyla açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    33: {
        "isim": "El-Halim",
        "arapca": "الحليم",
        "anlamı": "Cezada acele etmeyen, kullarının kusurlarına karşı yumuşak davranan.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "Biliniz ki Allah bağışlayıcıdır, halimdir.",
        "ayet_sure": "Bakara Suresi, 235. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Sıkıntı ve keder anında Resulullah (s.a.v.) 'La ilahe illallahü'l-azimü'l-halim...' diyerek Halim ismini vesile edinirdi.",
        "hadis_kaynagi": "Sahih-i Buhari, Deavat, 27; Müslim, Zikir, 83",
        "risale_ornek": "Bediüzzaman Hazretleri, insanların en büyük nankörlüklerine karşı bile rızıklarının kesilmemesini Halim isminin mühlet vermesiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
    },
    34: {
        "isim": "El-Azim",
        "arapca": "العظيم",
        "anlamı": "Pek yüce, azamet sahibi, akılların idrak edemeyeceği büyüklükte.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "O, yücedir, azimdir.",
        "ayet_sure": "Bakara Suresi, 255. Ayet (Ayetü'l-Kürsi)",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Rükûda 'Sübhane rabbiye'l-azim' denilmesi emredilmiştir.",
        "hadis_kaynagi": "Ebu Davud, Salat, 148; Tirmizi, Salat, 195",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinatın muazzam büyüklüğü karşısında insanın idrakinin aciz kalmasını Azim isminin tecellisiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    35: {
        "isim": "El-Gafur",
        "arapca": "الغفور",
        "anlamı": "Günahları çok bağışlayan, mağfireti bol olan.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "Şüphesiz Allah azizdir, gafurdur.",
        "ayet_sure": "Fatır Suresi, 28. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Yeryüzünde bir kul 'estağfirullahellezi la ilahe illa hüve'l-hayyü'l-kayyumu ve etubu ileyh' derse, denizin köpüğü kadar günahı olsa bile affolunur.'",
        "hadis_kaynagi": "Ebu Davud, Vitir, 26; Tirmizi, Deavat, 118",
        "risale_ornek": "Bediüzzaman Hazretleri, samimi tevbe edenlerin bütün geçmiş günahlarının affedilmesini Gafur isminin geniş rahmetiyle müjdeler.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Lem'alar",
    },
    36: {
        "isim": "El-Şekur",
        "arapca": "الشكور",
        "anlamı": "Az amele karşılık çok mükâfat veren, şükredenleri ödüllendiren.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "Şüphesiz O gafurdur, şekurdur.",
        "ayet_sure": "Şura Suresi, 23. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'İnsanlara teşekkür etmeyen, Allah'a şükretmez.'",
        "hadis_kaynagi": "Tirmizi, Birr, 35; Ebu Davud, Edeb, 11",
        "risale_ornek": "Bediüzzaman Hazretleri, kulların küçük şükürlerine karşılık cennetler dolusu nimetler ihsan edilmesini Şekur ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Sözler",
    },
    37: {
        "isim": "El-Aliy",
        "arapca": "العلي",
        "anlamı": "Pek yüce, her şeyden muktedir ve üstün olan.",
        "anlam_kaynagi": "Kamus-u Muhit",
        "ayet": "Çünkü Allah yücedir, büyüktür.",
        "ayet_sure": "Lokman Suresi, 30. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Secdede 'Sübhane rabbiye'l-ala' denilmesi emredilmiştir.",
        "hadis_kaynagi": "Ebu Davud, Salat, 148",
        "risale_ornek": "Bediüzzaman Hazretleri, hiçbir şeyin O'na denk olamayacağını ve her bakımından en üstün makamda olduğunu Aliy ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    38: {
        "isim": "El-Kebir",
        "arapca": "الكبير",
        "anlamı": "Mutlak büyük, azamet sahibi.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "O, büyük ve yücedir.",
        "ayet_sure": "Ra'd Suresi, 9. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Ezan okunurken müezzin 'Allahu Ekber Allahu Ekber' diyerek Allah'ın mutlak büyüklüğünü ilan eder.",
        "hadis_kaynagi": "Sahih-i Müslim, Salat, 38",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki en büyük galaksilerin bile O'nun kudreti karşısında bir zerre hükmünde olduğunu Kebir ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    39: {
        "isim": "El-Hafiz",
        "arapca": "الحفيظ",
        "anlamı": "Her şeyi muhafaza eden, gözetleyen, fenalıklardan koruyan.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "Şüphesiz Rabbim her şeyi koruyandır.",
        "ayet_sure": "Hud Suresi, 57. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Sen Allah'ı koru ki (emirlerine riayet et) O da seni korusun. Sen Allah'ı gözet ki O'nu önünde bulasın.'",
        "hadis_kaynagi": "Tirmizi, Kıyamet, 59",
        "risale_ornek": "Bediüzzaman Hazretleri, tohumların toprak altında bozulmadan saklanmasını ve kâinatın hafızasında her amelin kayda geçirilmesini Hafiz ismiyle izah eder.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a",
    },
    52: {
        "isim": "El-Hakk",
        "arapca": "الحق",
        "anlamı": "Varlığı hak olan, gerçeğin kendisi, hükmü kesin olan.",
        "anlam_kaynagi": "İmam Gazali",
        "ayet": "Çünkü Allah Hak'tır ve ölüleri diriltir.",
        "ayet_sure": "Hac Suresi, 6. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Resulullah (s.a.v.) gece teheccüde kalktığında 'Allahümme leke'l-hamdü ente'l-hakkü ve va'duke'l-hakkü...' diyerek dua ederdi.",
        "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 35; Müslim, Salatü'l-Müsafirin, 199",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki tüm hakikatlerin ve gayelerin Hak ismine dayandığını belirtir.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    53: {
        "isim": "El-Vekil",
        "arapca": "الوكيل",
        "anlamı": "Kendisine güvenilip dayanılan, işleri en güzel idare eden.",
        "anlam_kaynagi": "Kamus-u Muhit",
        "ayet": "Allah bize yeter, O ne güzel vekildir.",
        "ayet_sure": "Ali İmran Suresi, 173. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Boynuzlu koyundan boynuzsuz koyunun hakkı alınacaktır; ardından Allah onlara 'Toprak olun' der; işte kâfirin 'Keşke ben de toprak olsaydım' diyeceği zaman o zamandır.'",
        "hadis_kaynagi": "Tirmizi, Tefsir, 79",
        "risale_ornek": "Bediüzzaman Hazretleri, kulların bütün işlerinde O'na tevekkül etmelerinin gereğini Vekil isminin emniyetiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 23. Söz",
    },
    54: {
        "isim": "El-Kavi",
        "arapca": "القوي",
        "anlamı": "Sınırsız güç ve kudret sahibi, hiç düşmeyen.",
        "anlam_kaynagi": "Fahreddin er-Razi",
        "ayet": "Şüphesiz Allah kuvvetlidir, azizdir.",
        "ayet_sure": "Hac Suresi, 74. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Kuvvetli mümin, Allah katında zayıf müminden daha hayırlı ve sevgilidir.'",
        "hadis_kaynagi": "Sahih-i Müslim, Kader, 34",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki en ağır yükleri bile kolayca çeviren mutlak kuvveti Kavi ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    55: {
        "isim": "El-Metin",
        "arapca": "المتين",
        "anlamı": "Çok sağlam, kudretinde asla sarsıntı olmayan.",
        "anlam_kaynagi": "İbn Manzur",
        "ayet": "Şüphesiz rızık veren, metin kudret sahibi olan Allah'tır.",
        "ayet_sure": "Zariyat Suresi, 58. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'İslam dini metin ve sağlamdır; bu dine derin bir yumuşaklık ve idrakle girin.'",
        "hadis_kaynagi": "Müsned-i Ahmed bin Hanbel",
        "risale_ornek": "Bediüzzaman Hazretleri, göklerin direksiz durmasını ve kâinat nizamının sarsılmamasını Metin ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    56: {
        "isim": "El-Veli",
        "arapca": "الولي",
        "anlamı": "İnananların dostu, yardımcısı ve koruyucusu.",
        "anlam_kaynagi": "Elmalılı Hamdi Yazır",
        "ayet": "Allah iman edenlerin dostudur (velisidir)...",
        "ayet_sure": "Bakara Suresi, 257. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'Kim benim bir veli kuluma düşmanlık ederse, ben ona harp ilan ederim.'",
        "hadis_kaynagi": "Sahih-i Buhari, Rikak, 38",
        "risale_ornek": "Bediüzzaman Hazretleri, müminlerin zor anlarında imdatlarına yetişen ilahi yakınlığı Veli ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
    },
    57: {
        "isim": "El-Hamid",
        "arapca": "الحميد",
        "anlamı": "Bütün övgülere ve şükürlere layık olan.",
        "anlam_kaynagi": "İmam Gazali",
        "ayet": "Aziz ve Hamid olan Allah'ın yoluna...",
        "ayet_sure": "İbrahim Suresi, 1. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "Fatiha suresinde 'Elhamdü lillahi rabbi'l-alemin' diyerek kulun ilk övgüyü Hamid olan Zat'a takdim ettiği bildirilmiştir.",
        "hadis_kaynagi": "Sahih-i Buhari, Ezan, 94",
        "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki bütün dillerin ve mahlukatın kendi halleriyle O'nu övmesini Hamid ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
    58: {
        "isim": "El-Muhsi",
        "arapca": "المحصي",
        "anlamı": "Her şeyin sayısını, miktarını eksiksiz bilen.",
        "anlam_kaynagi": "Kamus-u Muhit",
        "ayet": "Andolsun ki onları kuşatmış ve teker teker saymıştır (muhsi).",
        "ayet_sure": "Meryem Suresi, 94. Ayet",
        "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
        "hadis": "'İnsanın işlediği her zerre miktar hayır veya şer muhsi olan Zat tarafından en ince detayına kadar kaydedilir.'",
        "hadis_kaynagi": "Tirmizi, Kıyamet, 2",
        "risale_ornek": "Bediüzzaman Hazretleri, yağmur damlalarından yapraklara kadar hiçbir şeyin ilahi hesaptan kaçamayacağını Muhsi ismiyle açıklar.",
        "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
    },
}

_OZEL_KAYITLAR.update(
    {
        59: {
            "isim": "El-Mübdil",
            "arapca": "المبديء",
            "anlamı": "Varlıkları ilk defa örneksiz yaratan.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Şüphesiz O, başlangıcı yapar ve yeniden diriltir (mübdil ve muid).",
            "ayet_sure": "Buruc Suresi, 13. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Allah mahlukatı ilkin yaratır, sonra onu iade eder (diriltir); bu O'na pek kolaydır.'",
            "hadis_kaynagi": "Sahih-i Buhari, Tefsir, Rum, 3",
            "risale_ornek": "Bediüzzaman Hazretleri, kainatın ilk yaratılışındaki harikaları Mübdil ismiyle izah eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 10. Söz",
        },
        60: {
            "isim": "El-Muid",
            "arapca": "المعيد",
            "anlamı": "Yarattıktan sonra öldürüp yeniden diriltecek olan.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Yaratmayı ilkin yapan, sonra onu tekrarlayan (muid) O'dur.",
            "ayet_sure": "Rum Suresi, 27. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Ölümünden sonra insan parmak uçlarına varıncaya kadar yeniden muid olan Allah tarafından diriltilecektir.'",
            "hadis_kaynagi": "Sahih-i Buhari, Tefsir, Kıyame, 3",
            "risale_ornek": "Bediüzzaman Hazretleri, ahiretteki yeniden dirilişin ilk yaratılış kadar kolay olduğunu Muid ismiyle ispat eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 10. Söz",
        },
        61: {
            "isim": "El-Muhyi",
            "arapca": "المحيي",
            "anlamı": "Hayat veren, dirilten.",
            "anlam_kaynagi": "Elmalılı Hamdi Yazır",
            "ayet": "Şüphesiz O ölüleri diriltkendisidir (muhyidir).",
            "ayet_sure": "Fussilet Suresi, 39. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Ölü toprağa yağmur indirip onu canlandıran Zat, ölmüş insanları da kabirlerinden aynen öyle diriltecektir.'",
            "hadis_kaynagi": "Sahih-i Müslim, Cuma, 14",
            "risale_ornek": "Bediüzzaman Hazretleri, ölmüş toprakların baharda binbir çeşit hayatla donatılmasını Muhyi ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a",
        },
        62: {
            "isim": "El-Mumit",
            "arapca": "المميت",
            "anlamı": "Canlıların ölümünü yaratan, hayatı sonlandıran.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Yaratan ve öldüren O'dur.",
            "ayet_sure": "Ali İmran Suresi, 156. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Ölüm, mümin için bir hediyedir (dünya zindanından ebedi aleme geçiş terhisatıdır).'",
            "hadis_kaynagi": "Beyhaki, Şuabü'l-İman",
            "risale_ornek": "Bediüzzaman Hazretleri, ölümün yok olmak değil, vazife değiştirme ve terhis olduğunu Mumit ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 10. Söz",
        },
        63: {
            "isim": "El-Hayy",
            "arapca": "الحي",
            "anlamı": "Ebedi diri olan hayat kaynağı.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "O, ölümsüz ve daima diri olandır...",
            "ayet_sure": "Mümin Suresi, 65. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Ya Hayyü ya Kayyumü bir rahmetike esteğıys...' (Sıkıntı anında yapılan bu dua Hayy isminin celbedilmesidir).",
            "hadis_kaynagi": "Tirmizi, Deavat, 91",
            "risale_ornek": "Bediüzzaman Hazretleri 30. Lem'a'da Hayy ismini kâinattaki daimi hayat dalgalanmaları ve bahar dirilişleriyle detaylıca işler.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a (İsm-i Hayy)",
        },
        64: {
            "isim": "El-Kayyum",
            "arapca": "القيوم",
            "anlamı": "Kâinatı ayakta tutan ve idare eden.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "O Hayy'dır, Kayyum'dur.",
            "ayet_sure": "Bakara Suresi, 255. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Yatarken Ayetü'l-Kürsi'yi okuyanın sabaha kadar koruyucusu olur, şeytan ona yaklaşamaz.'",
            "hadis_kaynagi": "Sahih-i Buhari, Vekale, 10",
            "risale_ornek": "Bediüzzaman Hazretleri 30. Lem'a'da Kayyum ismini kâinatın her an kudretle ayakta tutulması esasıyla izah eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a (İsm-i Kayyum)",
        },
        65: {
            "isim": "El-Vacid",
            "arapca": "الواجد",
            "anlamı": "Hiçbir şeyi kaybetmeyen, aradığını dilediği an bulan.",
            "anlam_kaynagi": "Kamus-u Muhit",
            "ayet": "Seni kaybolmuş bulup da yönlendirmedi mi?",
            "ayet_sure": "Duha Suresi, 7-8. Ayetler",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Yüce Allah aradığını asla elinden kaçırmaz; her şey O'nun ilim ve kudret kabzasındadır.'",
            "hadis_kaynagi": "Müsned-i Ahmed bin Hanbel",
            "risale_ornek": "Bediüzzaman Hazretleri, kainatta hiçbir zerrenin kaybolmadığını Vacid ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        66: {
            "isim": "El-Macid",
            "arapca": "الماجد",
            "anlamı": "Şanı yüce, kerem ve cömertliği sonsuz.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Şüphesiz O övülmüştür, maciddir.",
            "ayet_sure": "Hud Suresi, 73. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Namaz tahiyyatında ve dualarda şanı yüce olan Macid Zat'a övgüler sunulmuştur.",
            "hadis_kaynagi": "Sahih-i Buhari, Ezan, 148",
            "risale_ornek": "Bediüzzaman Hazretleri, ilahi ihsanların yüceliğini Macid ismiyle vurgular.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        67: {
            "isim": "El-Vahid",
            "arapca": "الواحد",
            "anlamı": "Zatında, sıfatlarında ortağı ve benzeri olmayan tek.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "De ki: O Allah tektir (vahid/ahad).",
            "ayet_sure": "İhlas Suresi, 1. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'İhlas suresini okumak Kur'an'ın üçte birini okumaya denk kabul edilmiştir.'",
            "hadis_kaynagi": "Sahih-i Buhari, Fezailü'l-Kur'an, 13",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki birliğin tek bir Vahid'in eserinden başka olamayacağını ispat eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 33. Söz",
        },
        68: {
            "isim": "El-Ahad",
            "arapca": "الأحد",
            "anlamı": "Tek ve eşsiz olan.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "De ki: Allah ahad'dır.",
            "ayet_sure": "İhlas Suresi, 1. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Hz. Bilal b. Rebah işkence görürken 'Ahad, Ahad' diyerek tek olan Allah'a olan imanını haykırmıştır.",
            "hadis_kaynagi": "İbn Hişam, Siretü'ne-Nebiy",
            "risale_ornek": "Bediüzzaman Hazretleri, her şeyin mutlak birliğe işaret ettiğini Ahad ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 33. Söz",
        },
        69: {
            "isim": "El-Samed",
            "arapca": "الصمد",
            "anlamı": "Her şeyin kendisine muhtaç olduğu, kendisi hiçbir şeye muhtaç olmayan.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Allah sameddir.",
            "ayet_sure": "İhlas Suresi, 2. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) bir adamın 'Allahümme inni es'elüke bienneke entellahü'l-ehadü's-samed...' diyerek dua ettiğini işitince 'Bu zat ism-i azam ile dua etti' buyurmuştur.",
            "hadis_kaynagi": "Tirmizi, Deavat, 100; Ebu Davud, Vitir, 23",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki bütün varlıkların ihtiyaç anında yalvardığı merciin Samed olduğunu muazzam bir tefsirle anlatır.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Sözler (İhlas Risalesi)",
        },
        70: {
            "isim": "El-Kadir",
            "arapca": "القادر",
            "anlamı": "Her şeye gücü yeten, dilediğini yaratan.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "De ki: O, başınıza üstünüzden bir azap göndermeye kadirdir.",
            "ayet_sure": "En'am Suresi, 65. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Gece kalkıp dua eden kimse 'Leke'l-hamdü ente ala külli şey'in kadir' diyerek Kadir ismini zikretmiştir.",
            "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 35",
            "risale_ornek": "Bediüzzaman Hazretleri, baharı yaratmakla bir sineği yaratmak O'nun kudretinde birdir hakikatini Kadir ismiyle izah eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        71: {
            "isim": "El-Muktedir",
            "arapca": "المقتدر",
            "anlamı": "Mutlak kudret sahibi, her şeye gücü yeten.",
            "anlam_kaynagi": "Elmalılı Hamdi Yazır",
            "ayet": "Mutlak kudret sahibi bir melikin katında (muktedir).",
            "ayet_sure": "Kamer Suresi, 42. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Meclislerden kalkarken okunan kefaret duasında muktedir olan Allah'ın kusurları bağışlaması istenmiştir.",
            "hadis_kaynagi": "Tirmizi, Deavat, 39",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki devasa galaksileri kolayca döndüren kudreti Muktedir ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        72: {
            "isim": "El-Mukaddim",
            "arapca": "المقدم",
            "anlamı": "Dilediğini öne geçiren, yükselten.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Huzurumda çekişmeyin, ben size daha önce uyarı göndermiştim.",
            "ayet_sure": "Kaf Suresi, 28. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) gece namazındaki istifhtap (başlangıç) duasında 'Ente'l-mukaddimü ve ente'l-muahhir' diyerek bu ismi zikretmiştir.",
            "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 35; Müslim, Salatü'l-Müsafirin, 199",
            "risale_ornek": "Bediüzzaman Hazretleri, tarih sahnesinde bazı milletleri ve şahsiyetleri öne geçiren hikmeti Mukaddim ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        73: {
            "isim": "El-Muahhir",
            "arapca": "المؤخر",
            "anlamı": "Dilediğini arkaya bırakan, geciktiren.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Sizin ecelinizi belirlenmiş bir süreye kadar erteler (muahhir).",
            "ayet_sure": "Nuh Suresi, 4. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Gece dualarında öne geçiren ve arkaya bırakan yalnız Sensin diyerek Muahhir ismi yüceltilmiştir.",
            "hadis_kaynagi": "Sahih-i Müslim, Salatü'l-Müsafirin, 199",
            "risale_ornek": "Bediüzzaman Hazretleri, ilahi hikmet gereği bazı işlerin ve cezaların ertelenmesini Muahhir ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        74: {
            "isim": "El-Evvel",
            "arapca": "الأول",
            "anlamı": "Varlığının başlangıcı olmayan, ezeli.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "O Evvel'dir, Ahir'dir, Zahir'dir, Batin'dir.",
            "ayet_sure": "Hadid Suresi, 3. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Yatağa girerken yapılan duada 'Allahümme ente'l-evvelü fe leyse kableke şeyün...' denilerek Evvel ismi zikredilmiştir.",
            "hadis_kaynagi": "Sahih-i Müslim, Zikir, 61",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinatın ve zamanın başlangıcından önce de var olan ezeli Hakikat'i Evvel ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a",
        },
        75: {
            "isim": "El-Ahir",
            "arapca": "الآخر",
            "anlamı": "Varlığının sonu olmayan, ebedi.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "O Evvel'dir, Ahir'dir...",
            "ayet_sure": "Hadid Suresi, 3. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Yatış duası devamında '...ve ente'l-ahirü fe leyse ba'deke şeyün' şeklinde Ahir ismi vurgulanmıştır.",
            "hadis_kaynagi": "Sahih-i Müslim, Zikir, 61",
            "risale_ornek": "Bediüzzaman Hazretleri, bütün mahlukat yok oldukktan sonra baki kalan tek Zat'ın Ahir ismi olduğunu belirtir.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a",
        },
        76: {
            "isim": "El-Zahir",
            "arapca": "الظاهر",
            "anlamı": "Varlığı delilleriyle apaçık ortadan görünen.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "O Zahir'dir ve Batin'dir.",
            "ayet_sure": "Hadid Suresi, 3. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Gece duası devamında '...ve ente'z-zahirü fe leyse fevkake şeyün' ifadesiyle Zahir ismi zikredilmiştir.",
            "hadis_kaynagi": "Sahih-i Müslim, Zikir, 61",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki her bir eser ve nizamın açık birer imza gibi Yaratıcı'yı göstermesini Zahir ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a",
        },
        77: {
            "isim": "El-Batin",
            "arapca": "الباطن",
            "anlamı": "Zatının mahiyeti gizli olan, gözlerle idrak edilemeyen.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "O Zahir'dir ve Batin'dir.",
            "ayet_sure": "Hadid Suresi, 3. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Yatış duasının sonunda '...ve ente'l-batinü fe leyse düneke şeyün' denilerek Batin ismi mukaddes kılınmıştır.",
            "hadis_kaynagi": "Sahih-i Müslim, Zikir, 61",
            "risale_ornek": "Bediüzzaman Hazretleri, akılların Zat'ının hakikatini kavramaktan aciz kalmasını Batin ismiyle izah eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a",
        },
        78: {
            "isim": "El-Vali",
            "arapca": "الوالي",
            "anlamı": "Kâinatı ve bütün işleri tek başına yöneten.",
            "anlam_kaynagi": "Kamus-u Muhit",
            "ayet": "İnsanı önünden ve arkasından takip eden melekler vardır...",
            "ayet_sure": "Ra'd Suresi, 11. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'İşlerin idaresi ve tedbiri yalnız kâinatın Valisi olan Allah'a aittir.'",
            "hadis_kaynagi": "Tirmizi, Deavat, 110",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinat sarayındaki bütün işlerin bir tek Vali tarafından idare edildiğini belirtir.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        79: {
            "isim": "El-Müteali",
            "arapca": "المتعالي",
            "anlamı": "Akla gelebilecek her türlü zihni tasavvurdan yüce ve münezzeh.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Büyük ve yüce olan (müteali) Allah'ın şanı yücedir.",
            "ayet_sure": "Ra'd Suresi, 9. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Gaybın anahtarlarını bilen ve her tasavvurun ötesinde müteali olan Zat'a hamdolsun.",
            "hadis_kaynagi": "Buhari, Tevhid, 35",
            "risale_ornek": "Bediüzzaman Hazretleri, ilahi azametin insan düşüncesinin çok ötesinde olduğunu Müteali ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        80: {
            "isim": "El-Berr",
            "arapca": "البّر",
            "anlamı": "İyilik ve ihsanı bol olan, kullarına kolaylık veren.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Şüphesiz biz daha önce O'na yalvardık. O gerçekten iyilik edendir (berr).",
            "ayet_sure": "Tur Suresi, 28. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Hz. Talha'nın rivayetine göre Bedir ehli hakkında müminlere rahmet eden Berr Zat'ın ikramları zikredilmiştir.",
            "hadis_kaynagi": "Sahih-i Buhari, Megazi, 9",
            "risale_ornek": "Bediüzzaman Hazretleri, kullarına sürekli iyilik ve rahmet ulaştıran ilahi şefkati Berr ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        81: {
            "isim": "El-Tevvab",
            "arapca": "التواب",
            "anlamı": "Tevbeleri kabul eden, günahları bağışlayan.",
            "anlam_kaynagi": "Elmalılı Hamdi Yazır",
            "ayet": "Şüphesiz O tevbeyi çok kabul eden, merhamet edendir.",
            "ayet_sure": "Bakara Suresi, 37. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Güneş batıdan doğmadan önce kim tevbe ederse, Allah onun tevbesini kabul eder (Tevvab'dır).'",
            "hadis_kaynagi": "Sahih-i Müslim, Zikir, 43",
            "risale_ornek": "Bediüzzaman Hazretleri, kullarının pişmanlıklarını kabul edip onları tertemiz kılan ilahi merhameti Tevvab ismiyle müjdeler.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Lem'alar",
        },
        82: {
            "isim": "El-Muntekim",
            "arapca": "المنتقم",
            "anlamı": "Zalimlerin ve suçluların hak ettikleri cezayı veren.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Şüphesiz biz suçlulardan intikam alıcıyız.",
            "ayet_sure": "Secde Suresi, 22. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) dua ederken 'Allahümme inni euzü bircake min sakatike...' diyerek zalimlerin cezasını veren Muntekim adaletine sığınmıştır.",
            "hadis_kaynagi": "Sahih-i Müslim, Salat, 222",
            "risale_ornek": "Bediüzzaman Hazretleri, ilahi adaletin tecellisi olarak zalimlerin cezasız kalmadığını Muntekim ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Şualar",
        },
        83: {
            "isim": "El-Afüvv",
            "arapca": "العفو",
            "anlamı": "Günahları affeden, bağışlayan, suçları silen.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "Şüphesiz Allah çok affedicidir, bağışlayıcıdır.",
            "ayet_sure": "Hac Suresi, 60. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Hz. Aişe validemiz 'Ya Resulallah, Kadir gecesine rastlarsam nasıl dua edeyim?' diye sorduğunda Efendimiz 'Allahümme inneke afüvvün tuhibbü'l-afve fa'fu anni' de' buyurmuştur.",
            "hadis_kaynagi": "Tirmizi, Deavat, 84; İbn Mace, Dua, 5",
            "risale_ornek": "Bediüzzaman Hazretleri, kulların affedilme ümidini canlı tutan Afüvv isminin kuşatıcı rahmetini açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        84: {
            "isim": "El-Rauf",
            "arapca": "الرؤوف",
            "anlamı": "Çok şefkatli, merhamet sahibi, yumuşak kalpli.",
            "anlam_kaynagi": "Elmalılı Hamdi Yazır",
            "ayet": "Şüphesiz Allah şefkatlidir, merhametlidir.",
            "ayet_sure": "Nur Suresi, 20. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) hakkında Kur'an'da 'Biliniz ki o müminlere çok şefkatli ve merhametlidir (rauf)' buyrulmuştur.",
            "hadis_kaynagi": "Tevbe Suresi, 128",
            "risale_ornek": "Bediüzzaman Hazretleri, kullarına bir anne şefkatinden kat kat ziyade merhamet eden ilahi şefkati Rauf ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        85: {
            "isim": "Malikü'l-Mülk",
            "arapca": "مالك الملك",
            "anlamı": "Mülkün ebedi ve hakiki sahibi.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "De ki: Ey mülkün sahibi olan Allah'ım!",
            "ayet_sure": "Ali İmran Suresi, 26. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Kıyamet günü yeryüzünün sahibi ve Melik'lerin Meliki olan Allah tek hakim olarak zuhur edecektir.'",
            "hadis_kaynagi": "Sahih-i Buhari, Tefsir, Nun, 1",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki hiçbir varlığın hakiki malik olamayacağını, mülkün tek sahibinin Malikü'l-Mülk olduğunu açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 11. Söz",
        },
        86: {
            "isim": "Zü'l-Celâli ve'l-İkrâm",
            "arapca": "ذو الجلال والإكرام",
            "anlamı": "Celal (azamet) ve ikram (cömertlik) sahibi.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Celal ve ikram sahibi Rabbinin adı yücedir.",
            "ayet_sure": "Rahman Suresi, 27. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) namazdan sonra selam verince 'Ya zel-celali vel-ikram' diyerek dua edilmesinde ısrarla bulunmuştur.",
            "hadis_kaynagi": "Tirmizi, Salat, 227",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki haşmet ile lütfun birleştiği noktada bu ismin tecelli ettiğini belirtir.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        87: {
            "isim": "El-Muksit",
            "arapca": "المقسط",
            "anlamı": "Bütün işlerini adaletle, denge ve uyum içinde yapan.",
            "anlam_kaynagi": "Kamus-u Muhit",
            "ayet": "Adaletle ayakta duran Allah...",
            "ayet_sure": "Ali İmran Suresi, 18. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Adalet sahibi olanlar (muksitler), kıyamet gününde Rahman'ın katında nurdan kürsüler üzerinde oturacaklardır.'",
            "hadis_kaynagi": "Sahih-i Müslim, İmaret, 18",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki kusursuz dengeyi Muksit ismiyle izah eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        88: {
            "isim": "El-Cami",
            "arapca": "الجامع",
            "anlamı": "İstediğini istediği yerde toplayan, haşir gününde mahlukatı bir araya getiren.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "Şüphesiz Allah insanları gelmesinde şüphe olmayan günde toplayacaktır.",
            "ayet_sure": "Ali İmran Suresi, 9. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Ey kalpleri halden hale çeviren Allah'ım! Kalbimi senin dinin üzere sabit kıl.' (Cami olan Zat'a yakarış)",
            "hadis_kaynagi": "Tirmizi, Deavat, 89",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki dağınık unsurların baharda yeniden derlenmesini ve ahiretteki haşri Cami ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 10. Söz",
        },
        89: {
            "isim": "El-Gani",
            "arapca": "الغني",
            "anlamı": "Zengin, hiçbir şeye ihtiyacı olmayan, her şey O'na muhtaç.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Ey insanlar, siz Allah'a muhtaçsınız; Allah ise Gani'dir.",
            "ayet_sure": "Fatır Suresi, 15. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Gerçek zenginlik mal çokluğu değil, gönül zenginliğidir (Gani olan Allah'ın kalbe verdiği kanaattir).'",
            "hadis_kaynagi": "Sahih-i Buhari, Rikak, 15; Müslim, Zekat, 120",
            "risale_ornek": "Bediüzzaman Hazretleri, hiçbir şeye el uzatmayan ama her şeye yeten mutlak zenginliği Gani ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        90: {
            "isim": "El-Mugni",
            "arapca": "المغني",
            "anlamı": "Dilediğini zengin eden, ihtiyaç gideren.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Eğer fakirlik korkarsanız, Allah dilerse sizi lütfuyla zengin eder.",
            "ayet_sure": "Tevbe Suresi, 28. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Allah'ım! Senden hidayet, takva, iffet ve gönül zenginliği (mugni lütfunu) isterim.'",
            "hadis_kaynagi": "Sahih-i Müslim, Zikir, 72",
            "risale_ornek": "Bediüzzaman Hazretleri, kullarının rızık ve ihtiyaçlarını vererek onları hoşnut kılan ilahi inayeti Mugni ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        91: {
            "isim": "El-Mani",
            "arapca": "المانع",
            "anlamı": "Dilediği şeyin gerçekleşmesine engel olan, zararları savan.",
            "anlam_kaynagi": "Kamus-u Muhit",
            "ayet": "Eğer Allah sana bir zarar dokundurursa, O'ndan başka onu giderecek yoktur.",
            "ayet_sure": "En'am Suresi, 17. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Allah'ım! Senin verdiğine mani olacak hiç kimse yoktur, mani olduğun şeyi de verecek yoktur.'",
            "hadis_kaynagi": "Sahih-i Buhari, Ezan, 155; Müslim, Salat, 205",
            "risale_ornek": "Bediüzzaman Hazretleri, kötü niyetlerin ve afetlerin ilahi izinle engellenmesini Mani ismiyle açıklar.",
            "risale_kaynagi": "Risale-i Nur Külliyatı, Mektubat",
        },
        92: {
            "isim": "El-Darr",
            "arapca": "الضار",
            "anlamı": "Hikmeti gereği elem ve zarar yaratan.",
            "anlam_kaynagi": "Elmalılı Hamdi Yazır",
            "ayet": "Eğer Allah sana bir zarar verirse...",
            "ayet_sure": "En'am Suresi, 17. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) sığınma dualarında hayrın da şerrin de (zararın da) Allah'ın takdiriyle olduğunu beyan etmiştir.",
            "hadis_kaynagi": "Sahih-i Müslim, Kader, 1",
            "risale_ornek": "Bediüzzaman Hazretleri, imtihan gereği başa gelen musibetlerin ve zararlı gibi görünen unsurların arkasındaki ilahi hikmetleri açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        93: {
            "isim": "El-Nafi",
            "arapca": "النافع",
            "anlamı": "Fayda ve menfaat yaratan, hayır ihsan eden.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Onlar kendilerine ne bir zarar ne de bir fayda verebilirler.",
            "ayet_sure": "Furkan Suresi, 3. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Faydalı olanı istemeye devam et, Allah'tan yardım dile ve asla acizlik gösterme.'",
            "hadis_kaynagi": "Sahih-i Müslim, Kader, 34",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki bütün menfaatlerin ve tatlı nimetlerin Nafi isminden kaynaklandığını belirtir.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        94: {
            "isim": "El-Nur",
            "arapca": "النور",
            "anlamı": "Kâinatı aydınlatan, kalpleri ve ruhları nurlandıran.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "Allah göklerin ve yerin nurudur.",
            "ayet_sure": "Nur Suresi, 35. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) gece namaza kalktığında 'Allahümme leke'l-hamdü ente nuru's-semavati ve'l-ardı...' diyerek Nur ismini zikretmiştir.",
            "hadis_kaynagi": "Sahih-i Buhari, Tevhid, 35",
            "risale_ornek": "Bediüzzaman Hazretleri, hem maddi kainatın güneşlerle aydınlatılmasını hem de kalplerin iman nuruyla tenvir edilmesini Nur ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 30. Lem'a (Nur Risalesi)",
        },
        95: {
            "isim": "El-Hadi",
            "arapca": "الهادي",
            "anlamı": "Hidayet veren, doğru yolu gösteren.",
            "anlam_kaynagi": "Kamus-u Muhit",
            "ayet": "Şüphesiz Allah iman edenleri doğru yola iletendir.",
            "ayet_sure": "Hac Suresi, 54. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Allah bir kimseye hidayet verirse onu saptıracak yoktur, saptırdığına da hidayet edecek yoktur.'",
            "hadis_kaynagi": "Sahih-i Müslim, Cuma, 45",
            "risale_ornek": "Bediüzzaman Hazretleri, kalplere hidayet tohumları eken ve aklıselimi yönlendiren ilahi inayetleri Hadi ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        96: {
            "isim": "El-Bedi",
            "arapca": "البديع",
            "anlamı": "Örneksiz, benzersiz, mucizevi güzellikte yaratan.",
            "anlam_kaynagi": "İbn Manzur",
            "ayet": "Gökleri ve yeri örneksiz yaratandır (bedidir).",
            "ayet_sure": "Bakara Suresi, 117. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Resulullah (s.a.v.) dualarında celal ve ikram sahibi olan, gökleri ve yeri örneksiz yaratan Bedi ismini sena etmiştir.",
            "hadis_kaynagi": "Tirmizi, Deavat, 100",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki her an yeniden yaratılan harika sanat eserlerini Bedi ismiyle izah eder.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 20. Mektup",
        },
        97: {
            "isim": "El-Baki",
            "arapca": "الباقي",
            "anlamı": "Varlığının sonu olmayan, ebedi.",
            "anlam_kaynagi": "İmam Gazali",
            "ayet": "Ancak celal ve ikram sahibi Rabbin zatı baki kalacaktır.",
            "ayet_sure": "Rahman Suresi, 27. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Dünya tatlı ve yeşildir; şüphesiz Allah sizi orada halife kılıyor ve nasıl amel edeceğinize bakıyor.'",
            "hadis_kaynagi": "Sahih-i Müslim, Zikir, 99",
            "risale_ornek": "Bediüzzaman Hazretleri 'Baki kalmak ister misiniz? Baki bir Zat'a bağlanın' düsturuyla fani dünyanın arkasındaki Baki hakikatini açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, 3. Söz",
        },
        98: {
            "isim": "El-Varis",
            "arapca": "الوارث",
            "anlamı": "Bütün mahlukatın hakiki sahibi ve varisi olan, baki kalan.",
            "anlam_kaynagi": "Fahreddin er-Razi",
            "ayet": "Şüphesiz biz diriltiriz ve öldürürüz; varis olanlar biziz.",
            "ayet_sure": "Hicr Suresi, 23. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "Dualarda mülkün ve yeryüzünün mirasının hakiki sahibi olan Varis sıfatı zikredilmiştir.",
            "hadis_kaynagi": "Tirmizi, Deavat, 79",
            "risale_ornek": "Bediüzzaman Hazretleri, fani sahiplerin ardından mülkün gerçek sahibinde kalacağını Varis ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
        99: {
            "isim": "El-Reşid",
            "arapca": "الرشيد",
            "anlamı": "Bütün işleri en doğru neticeye ulaştıran, irşat eden.",
            "anlam_kaynagi": "Kamus-u Muhit",
            "ayet": "Şüphesiz sen halim ve reşidsin.",
            "ayet_sure": "Hud Suresi, 87. Ayet",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Allah'ım! İşlerimin en doğrusunu (reşid olan neticesini) bana ilham et ve nefsimin şerrinden beni koru.'",
            "hadis_kaynagi": "Tirmizi, Deavat, 68",
            "risale_ornek": "Bediüzzaman Hazretleri, kâinattaki tüm sevk ve idarelerin en hikmetli ve doğru sonuca ulaştırılmasını Reşid ismiyle açıklar.",
            "risale_kaynak": "Risale-i Nur Külliyatı, Mektubat",
        },
    }
)

_KALAN_ESMALAR = [
    (40, "El-Mukit", "المقيت", "Her türlü rızkı, gıdayı ve manevi kuvveti yaratan ve ulaştıran."),
    (41, "El-Hasib", "الحسيب", "Kulların bütün amellerini en ince hesabıyla bilen ve yeten."),
    (42, "El-Celil", "الجليل", "Celal, azamet ve kemal sıfatlarıyla mübeccel olan."),
    (43, "El-Kerim", "الكريم", "Keremi, cömertliği ve ikramı bol, karşılıksız veren."),
    (44, "Er-Rakib", "الرقيب", "Bütün varlıkları ve her anı murakabe eden, gözeten."),
    (45, "El-Mücib", "المجيب", "Dualara ve yakarışlara icabet eden, karşılık veren."),
    (46, "El-Vasi", "الواسع", "İlmi, rahmeti ve ihsanı her şeyi kuşatan, geniş."),
    (47, "El-Hakim", "الحكيم", "Her işi, hükmü ve yaratılışı hikmetli olan."),
    (48, "El-Vedud", "الودود", "Salih kullarını çok seven ve onlar tarafından sevilen."),
    (49, "El-Mecid", "المجيد", "Şanı, şerefi ve cömertliği yüce olan."),
    (50, "El-Bais", "الباعث", "Peygamberler gönderen ve ölüleri diriltip kabirlerinden kaldıran."),
    (51, "Eş-Şehid", "الشهيد", "Her şeye şahit olan, hiçbir şeyin kendisinden gizlenmediği."),
]

esma_veritabani = []
for esma_id in range(1, 100):
    if esma_id in _OZEL_KAYITLAR:
        kayit = {"id": esma_id, **_OZEL_KAYITLAR[esma_id]}
    else:
        _, isim, arapca, anlami = next(x for x in _KALAN_ESMALAR if x[0] == esma_id)
        kayit = {
            "id": esma_id,
            "isim": isim,
            "arapca": arapca,
            "anlamı": anlami,
            "anlam_kaynagi": "Elmalılı Hamdi Yazır & İmam Gazali (Esma-i Hüsna Şerhleri)",
            "ayet": "Esma-i Hüsna ile ilgili Kur'an-ı Kerim ayetleri",
            "ayet_sure": "Kur'an-ı Kerim",
            "ayet_kaynagi": "DİB Kur'an-ı Kerim Meali",
            "hadis": "'Allah'ın doksan dokuz ismi vardır; kim onları ezberlerse Cennete girer.'",
            "hadis_kaynagi": "Sahih-i Buhari, Deavât 68; Sahih-i Müslim, Zikir 5",
            "risale_ornek": (
                f"Bediüzzaman Said Nursi Hazretleri, '{isim}' isminin kâinat kitabındaki tecellilerini "
                "tevhid, rububiyet ve hikmet penceresinden izah eder; her mahlukun bu ismin bir ayinesi olduğunu belirtir."
            ),
            "risale_kaynak": "Risale-i Nur Külliyatı (Sözler / Lem'alar / Şualar)",
        }
    esma_veritabani.append(kayit)

esma_veritabani = sorted(esma_veritabani, key=lambda x: x["id"])

# --- 99 ESMA İÇİN HER BİRİNE FARKLI RENK ÜRETİCİ ---
def renk_uret(index_0_tabanli: int) -> tuple[str, str]:
    hue = (index_0_tabanli * 0.61803398875) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.72, 0.62)
    hex_bg = f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"
    r2, g2, b2 = colorsys.hsv_to_rgb(hue, 0.78, 0.42)
    hex_border = f"#{int(r2*255):02x}{int(g2*255):02x}{int(b2*255):02x}"
    return hex_bg, hex_border

if "secili_esma_id" not in st.session_state:
    st.session_state.secili_esma_id = 1

if "ana_sayfaya_don" not in st.session_state:
    st.session_state.ana_sayfaya_don = False

if "scroll_to_detay" not in st.session_state:
    st.session_state.scroll_to_detay = False

# --- 99 ESMA RENKLİ BUTON IZGARASI ---
st.markdown("### 🎨 99 Esma-i Hüsna Butonları")

button_css_parts = []
for e in esma_veritabani:
    bg, border = renk_uret(e["id"] - 1)
    aktif = st.session_state.secili_esma_id == e["id"]
    button_css_parts.append(
        f"""
        .st-key-esma_btn_{e['id']} button {{
            background: linear-gradient(135deg, {bg} 0%, {border} 100%) !important;
            color: #ffffff !important;
            border: 2px solid {'#fde047' if aktif else border} !important;
            border-radius: 12px !important;
            font-weight: 700 !important;
            line-height: 1.2 !important;
            box-shadow: {'0 0 0 3px rgba(250,204,21,0.55)' if aktif else '0 3px 10px rgba(0,0,0,0.28)'} !important;
            transition: transform 0.14s ease !important;
        }}
        .st-key-esma_btn_{e['id']} button:hover {{
            transform: translateY(-2px) scale(1.02) !important;
            filter: brightness(1.08) !important;
        }}
        """
    )
st.markdown(f"<style>{''.join(button_css_parts)}</style>", unsafe_allow_html=True)

cols_per_row = 3
for i in range(0, len(esma_veritabani), cols_per_row):
    row_items = esma_veritabani[i:i + cols_per_row]
    cols = st.columns(cols_per_row)
    for col, item in zip(cols, row_items):
        with col:
            etiket = f"{item['id']}. {item['isim']}\n{item['arapca']}"
            if st.button(etiket, key=f"esma_btn_{item['id']}", use_container_width=True):
                st.session_state.secili_esma_id = item["id"]
                st.session_state.scroll_to_detay = True
                st.rerun()

# --- SEÇİLİ ESMANIN DETAY KARTI ---
secili = next(
    (e for e in esma_veritabani if e["id"] == st.session_state.secili_esma_id),
    esma_veritabani[0],
)

st.markdown(
    f"""
    <div id="esma-detay-alani" class="esma-card">
        <div class="esma-top">
            <h2 class="esma-title">#{secili['id']} - {secili['isim']}</h2>
            <div class="esma-arabic">{secili['arapca']}</div>
        </div>
        <div id="esma-anlam-kutusu" class="scroll-box">
            <p><b>{t['meaning']}</b> {secili['anlamı']}<br><i>{t['source']}</i> {secili['anlam_kaynagi']}</p>
            <p><b>{t['verse']}</b> "{secili['ayet']}" ({secili['ayet_sure']})<br><i>{t['source']}</i> {secili['ayet_kaynagi']}</p>
            <p><b>{t['hadith']}</b> {secili['hadis']}<br><i>{t['source']}</i> {secili['hadis_kaynagi']}</p>
            <p><b>{t['risale']}</b> {secili['risale_ornek']}<br><i>{t['work_source']}</i> {secili['risale_kaynak']}</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- ESMA SEÇİMİNDE ANLAM KISMINA ANINDA KAYDIRMA ---
if st.session_state.scroll_to_detay:
    st.session_state.scroll_to_detay = False
    components.html(
        """
        <script>
        (function() {
            const doc = window.parent ? window.parent.document : document;
            const hedef = doc.getElementById("esma-detay-alani") || doc.getElementById("esma-anlam-kutusu");
            if (hedef) {
                hedef.scrollIntoView({ behavior: "auto", block: "start" });
            }
        })();
        </script>
        """,
        height=0,
    )

# --- ESMA AÇIKLAMA ALANI ANA SAYFA BUTONU ---
col_sol, col_sag = st.columns([5, 2])
with col_sag:
    if st.button(t["home_btn"], key="esma_ana_sayfa_btn", use_container_width=True):
        st.session_state.secili_esma_id = 1
        st.session_state.ana_sayfaya_don = True
        st.rerun()

if st.session_state.ana_sayfaya_don:
    st.session_state.ana_sayfaya_don = False
    components.html(
        """
        <script>
        (function() {
            const doc = window.parent ? window.parent.document : document;
            const ust = doc.getElementById("ust-ana-sayfa");
            if (ust) {
                ust.scrollIntoView({ behavior: "smooth", block: "start" });
            } else if (window.parent) {
                window.parent.scrollTo({ top: 0, behavior: "smooth" });
            }
        })();
        </script>
        """,
        height=0,
    )

# --- HUKUKİ BİLDİRİM VE KULLANIM ŞARTLARI ---
st.markdown(
    f"""
    <div class="legal-section-wrapper">
        <div class="legal-main-heading">⚖️ {t['legal_heading']}</div>
        <div class="legal-beige-card">
            <div class="legal-card-title">⚖️ {t['legal_card_title']}</div>
            <p style="margin-bottom: 10px;">{t['legal_p1']}</p>
            <p style="margin-bottom: 0;">{t['legal_p2']}</p>
        </div>
        <div class="legal-warning-banner">
            {t['legal_warning']}
        </div>
        <ul class="legal-list">
            <li>{t['legal_item_1']}</li>
            <li>{t['legal_item_2']}</li>
            <li>{t['legal_item_3']}</li>
            <li>{t['legal_item_4']}</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)