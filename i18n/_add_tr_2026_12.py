#!/usr/bin/env python3
"""Translations for the 18 products added in the 2026-12-25 store sync.

Same scheme as _add_tr_2026_11.py: English source strings are read from
tools/build_products.py by slug and HTML-escaped as the generator does, so the
keys always match the pages. Idempotent.
Run:  python3 i18n/_add_tr_2026_12.py
"""
import html, importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
L = ["es", "pt", "fr", "ja", "ko", "id", "ar"]
esc = lambda s: html.escape(s, quote=True)
row = lambda *v: dict(zip(L, v))

spec = importlib.util.spec_from_file_location("bp", os.path.join(ROOT, "tools", "build_products.py"))
bp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bp)
BY = {p["slug"]: p for p in bp.PRODUCTS}

# closing sentence shared by the three mats
MAT = [" Solo la alfombrilla; no incluye herramientas ni piezas.", " Somente o tapete; ferramentas e peças não incluídas.", " Tapis seul ; outils et pièces non inclus.", "マットのみの販売で、工具や部品は付属しません。", " 매트만 제공되며 공구와 부품은 포함되지 않습니다.", " Hanya matras; alat dan komponen tidak termasuk.", " الحصيرة فقط؛ لا تشمل الأدوات أو القطع."]
mat = lambda *v: row(*[a + b for a, b in zip(v, MAT)])


def holder(model, short, base, knob=False):
    """PCB holders share one text; only the base (and screw/knob) differs."""
    part = (["una perilla de ajuste", "um botão de ajuste", "une molette de réglage", "調整ノブ", "조절 노브", "kenop penyetel", "مقبض ضبط"] if knob else
            ["un tornillo metálico", "um parafuso metálico", "une vis métallique", "金属製のネジ", "금속 나사", "sekrup logam", "برغي معدني"])
    over = [
        "El BEST %s sujeta con firmeza placas pequeñas para soldar y reparar placas base de móviles. El brazo con resorte y las mordazas deslizantes se adaptan a la placa, y %s fija la posición. %s Se suministra un soporte en caja.",
        "O BEST %s mantém placas pequenas firmes para soldagem e reparo de placas-mãe de celulares. O braço com mola e as garras deslizantes se ajustam à placa, e %s fixa a posição. %s Fornecido como um suporte em caixa.",
        "Le BEST %s maintient fermement les petites cartes pour le soudage et la réparation de cartes mères de téléphones. Son bras à ressort et ses mâchoires coulissantes s’adaptent à la carte, et %s fixe la position. %s Livré à l’unité, en boîte.",
        "BEST %sは、はんだ付けやスマートフォン基板の修理時に小型基板をしっかり固定するホルダーです。スプリング式アームとスライド式クランプを基板に合わせて調整し、%sで位置を固定します。%s本体1個、化粧箱入り。",
        "BEST %s는 납땜과 휴대폰 메인보드 수리 시 작은 기판을 단단히 고정합니다. 스프링 암과 슬라이딩 클램프를 기판에 맞게 조절하고 %s로 위치를 고정합니다. %s 홀더 1개가 박스 포장으로 제공됩니다.",
        "BEST %s menahan papan kecil agar stabil saat menyolder dan memperbaiki motherboard ponsel. Lengan berpegas dan penjepit gesernya menyesuaikan dengan papan, dan %s mengunci posisinya. %s Dikirim satu unit dalam kotak.",
        "يثبّت BEST %s اللوحات الصغيرة بإحكام أثناء اللحام وإصلاح لوحات الهواتف. تتكيف ذراعه النابضية ومشابكه المنزلقة مع اللوحة، ويثبّت %s الموضع. %s يأتي حامل واحد داخل علبة.",
    ]
    return (row(*[t % model for t in ("Soporte ajustable para PCB BEST %s", "Suporte ajustável para PCB BEST %s", "Support de PCB réglable BEST %s", "BEST %s 調整式PCBホルダー", "BEST %s 조절식 PCB 홀더", "Penjepit PCB BEST %s yang Dapat Disetel", "حامل PCB قابل للضبط BEST %s")]),
            row(*short),
            row(*[o % (model, k, b) for o, k, b in zip(over, part, base)]))


# slug -> (title, short, overview), each a 7-language row
TR = {
"wire-sn993-50g": (
  row("Hilo de soldadura sin plomo Sn99.3Cu0.7 50g", "Fio de solda sem chumbo Sn99.3Cu0.7 50g", "Fil à souder sans plomb Sn99.3Cu0.7 50g", "Sn99.3Cu0.7 鉛フリーはんだ線 50g", "Sn99.3Cu0.7 무연 솔더 와이어 50g", "Kawat Solder Bebas Timbal Sn99.3Cu0.7 50g", "سلك لحام خالٍ من الرصاص Sn99.3Cu0.7 وزن 50 غ"),
  row("Hilo sin plomo Sn99.3Cu0.7, carrete de 50 g, en 0,6, 0,8, 1,0 o 2,0 mm.", "Fio sem chumbo Sn99.3Cu0.7, carretel de 50 g, em 0,6, 0,8, 1,0 ou 2,0 mm.", "Fil sans plomb Sn99.3Cu0.7, bobine de 50 g, en 0,6, 0,8, 1,0 ou 2,0 mm.", "鉛フリーSn99.3Cu0.7はんだ線、50gリール。0.6・0.8・1.0・2.0mmから選択。", "무연 Sn99.3Cu0.7 솔더 와이어, 50g 릴, 0.6·0.8·1.0·2.0 mm.", "Kawat solder bebas timbal Sn99.3Cu0.7, gulungan 50g, 0,6, 0,8, 1,0 atau 2,0 mm.", "سلك لحام خالٍ من الرصاص Sn99.3Cu0.7، بكرة 50 غ، بقطر 0.6 أو 0.8 أو 1.0 أو 2.0 مم."),
  row("Hilo de soldadura de estaño y cobre sin plomo (Sn99.3Cu0.7) en carrete de 50 g para montaje de PCB, reparación electrónica y soldadura de terminales. Elija un diámetro de 0,6, 0,8, 1,0 o 2,0 mm.",
      "Fio de solda de estanho e cobre sem chumbo (Sn99.3Cu0.7) em carretel de 50 g para montagem de PCB, reparo eletrônico e soldagem de terminais. Escolha um diâmetro de 0,6, 0,8, 1,0 ou 2,0 mm.",
      "Fil à souder étain-cuivre sans plomb (Sn99.3Cu0.7) en bobine de 50 g pour l’assemblage de PCB, la réparation électronique et le soudage de cosses. Choisissez un diamètre de 0,6, 0,8, 1,0 ou 2,0 mm.",
      "PCB組立、電子機器修理、端子のはんだ付けに使える、50gリール入りの鉛フリー錫銅はんだ線（Sn99.3Cu0.7）。線径は0.6・0.8・1.0・2.0mmから選べます。",
      "PCB 조립, 전자 수리, 단자 납땜용 무연 주석-구리 솔더 와이어(Sn99.3Cu0.7) 50g 릴입니다. 직경은 0.6, 0.8, 1.0, 2.0 mm 중에서 선택하세요.",
      "Kawat solder timah-tembaga bebas timbal (Sn99.3Cu0.7) dalam gulungan 50g untuk perakitan PCB, perbaikan elektronik, dan penyolderan terminal. Pilih diameter 0,6, 0,8, 1,0 atau 2,0 mm.",
      "سلك لحام من القصدير والنحاس خالٍ من الرصاص (Sn99.3Cu0.7) على بكرة 50 غ لتجميع لوحات PCB وإصلاح الإلكترونيات ولحام الأطراف. اختر قطر 0.6 أو 0.8 أو 1.0 أو 2.0 مم.")),
"wire-sn60-100g": (
  row("Hilo de soldadura KEK 60/40 100g", "Fio de solda KEK 60/40 100g", "Fil à souder KEK 60/40 100g", "KEK 60/40 はんだ線 100g", "KEK 60/40 솔더 와이어 100g", "Kawat Solder KEK 60/40 100g", "سلك لحام KEK 60/40 وزن 100 غ"),
  row("Hilo estaño-plomo 60/40, Ø0,8/1,0/1,2 mm, rollo de 100 g, 2,0 % de flux.", "Fio estanho-chumbo 60/40, Ø0,8/1,0/1,2 mm, rolo de 100 g, 2,0% de fluxo.", "Fil étain-plomb 60/40, Ø0,8/1,0/1,2 mm, rouleau de 100 g, 2,0 % de flux.", "60/40錫鉛はんだ線、Ø0.8/1.0/1.2mm、100g巻き、フラックス2.0%入り。", "60/40 주석-납 와이어, Ø0.8/1.0/1.2mm, 100g 롤, 플럭스 2.0%.", "Kawat timah-timbal 60/40, Ø0,8/1,0/1,2mm, gulungan 100g, inti fluks 2,0%.", "سلك قصدير ورصاص 60/40، قطر 0.8/1.0/1.2 مم، لفة 100 غ، بقلب فلكس 2.0%."),
  row("Hilo de soldadura estaño-plomo KEK 60/40 con núcleo de flux al 2,0 %, en rollo de 100 g para reparación y montaje de PCB y soldadura de cables. Elija un diámetro de 0,8, 1,0 o 1,2 mm.",
      "Fio de solda estanho-chumbo KEK 60/40 com núcleo de fluxo de 2,0%, em rolo de 100 g para reparo e montagem de PCB e soldagem de cabos. Escolha um diâmetro de 0,8, 1,0 ou 1,2 mm.",
      "Fil à souder étain-plomb KEK 60/40 à âme de flux 2,0 %, en rouleau de 100 g pour la réparation et l’assemblage de PCB et le soudage de câbles. Choisissez un diamètre de 0,8, 1,0 ou 1,2 mm.",
      "フラックス2.0%入りのKEK 60/40錫鉛はんだ線、100g巻き。PCBの修理・組立やケーブルのはんだ付けに。線径は0.8・1.0・1.2mmから選べます。",
      "플럭스 2.0% 코어의 KEK 60/40 주석-납 솔더 와이어 100g 롤로, PCB 수리와 조립, 케이블 납땜에 사용합니다. 직경은 0.8, 1.0, 1.2 mm 중에서 선택하세요.",
      "Kawat solder timah-timbal KEK 60/40 dengan inti fluks 2,0%, gulungan 100g untuk perbaikan dan perakitan PCB serta penyolderan kabel. Pilih diameter 0,8, 1,0 atau 1,2 mm.",
      "سلك لحام من القصدير والرصاص KEK 60/40 بقلب فلكس 2.0%، في لفة 100 غ لإصلاح وتجميع لوحات PCB ولحام الكابلات. اختر قطر 0.8 أو 1.0 أو 1.2 مم.")),
"iron-cj126": (
  row("Kit de soldador CJ-126 30W (enchufe UE)", "Kit de ferro de solda CJ-126 30W (plugue UE)", "Kit fer à souder CJ-126 30W (prise UE)", "CJ-126 30W はんだごてキット（EUプラグ）", "CJ-126 30W 인두 키트 (EU 플러그)", "Kit Solder CJ-126 30W (Colokan EU)", "طقم كاوية لحام CJ-126 بقدرة 30 واط (قابس أوروبي)"),
  row("Soldador de 30 W, 220-240 V, con cinco puntas de repuesto y soporte metálico.", "Ferro de solda de 30 W, 220-240 V, com cinco pontas extras e apoio metálico.", "Fer à souder 30 W, 220-240 V, avec cinq pannes de rechange et un repose-fer métallique.", "30W・220-240Vのはんだごて。予備こて先5本と金属製こて台付き。", "30W, 220-240V 인두, 예비 팁 5개와 금속 받침대 포함.", "Solder 30W, 220-240V dengan lima mata cadangan dan dudukan logam.", "كاوية لحام 30 واط، 220-240 فولت، مع خمسة رؤوس احتياطية ومسند معدني."),
  row("El CJ-126 es un soldador con cable de 30 W para trabajos de reparación de PCB, cables y bricolaje. Funciona a 220-240 V CA con enchufe europeo de dos clavijas e incluye una punta montada, cinco puntas de repuesto y un soporte metálico.",
      "O CJ-126 é um ferro de solda com fio de 30 W para reparos em PCB, fios e trabalhos DIY. Funciona em 220-240 V CA com plugue europeu de dois pinos e acompanha uma ponta instalada, cinco pontas extras e um apoio metálico.",
      "Le CJ-126 est un fer à souder filaire de 30 W pour la réparation de PCB, de câbles et le bricolage. Il fonctionne en 220-240 V CA avec une prise européenne à deux broches et est livré avec une panne montée, cinq pannes de rechange et un repose-fer métallique.",
      "CJ-126は、PCB・配線・DIY修理に使える30Wの有線はんだごてです。AC 220-240V、EU 2ピンプラグ仕様で、装着済みこて先1本、予備こて先5本、金属製こて台が付属します。",
      "CJ-126은 PCB, 전선, DIY 수리용 30W 유선 인두입니다. AC 220-240V, EU 2핀 플러그를 사용하며 장착된 팁 1개, 예비 팁 5개, 금속 받침대가 함께 제공됩니다.",
      "CJ-126 adalah solder berkabel 30W untuk perbaikan PCB, kabel, dan pekerjaan DIY. Bekerja pada 220-240V AC dengan colokan EU dua pin, dilengkapi satu mata terpasang, lima mata cadangan, dan dudukan logam.",
      "‏CJ-126 كاوية لحام سلكية بقدرة 30 واط لإصلاح لوحات PCB والأسلاك والأعمال اليدوية. تعمل على 220-240 فولت تيار متردد بقابس أوروبي ذي دبوسين، وتأتي برأس مركّب وخمسة رؤوس احتياطية ومسند معدني.")),
"iron-bst102c": (
  row("Soldador ajustable BEST BST-102C", "Ferro de solda ajustável BEST BST-102C", "Fer à souder réglable BEST BST-102C", "BEST BST-102C 温度調整式はんだごて", "BEST BST-102C 온도 조절 인두", "Solder Suhu Teratur BEST BST-102C", "كاوية لحام قابلة للضبط BEST BST-102C"),
  row("Soldador con cinco ajustes de temperatura de 280 a 480 °C, 60 W o 90 W.", "Ferro de solda com cinco ajustes de temperatura de 280 a 480 °C, 60 W ou 90 W.", "Fer à souder à cinq réglages de température de 280 à 480 °C, 60 W ou 90 W.", "280〜480°Cの5段階温度設定付きはんだごて。60Wまたは90W。", "280~480°C 5단계 온도 설정 인두, 60W 또는 90W.", "Solder dengan lima setelan suhu dari 280 hingga 480°C, 60W atau 90W.", "كاوية لحام بخمسة إعدادات حرارة من 280 إلى 480 درجة مئوية، 60 أو 90 واط."),
  row("El soldador BEST BST-102C tiene un controlador en el cable con cinco ajustes de temperatura: 280, 330, 380, 430 y 480 °C. Hay versiones de 60 W y 90 W para 220 V, con enchufe europeo y mango de espuma. Compruebe la tensión de su red antes de usarlo.",
      "O ferro de solda BEST BST-102C tem um controlador no cabo com cinco ajustes de temperatura: 280, 330, 380, 430 e 480 °C. Há versões de 60 W e 90 W para 220 V, com plugue europeu e empunhadura de espuma. Verifique a tensão da rede antes de usar.",
      "Le fer à souder BEST BST-102C est équipé d’un boîtier de commande sur le câble avec cinq réglages de température : 280, 330, 380, 430 et 480 °C. Il existe en 60 W et 90 W pour une alimentation 220 V, avec prise européenne et poignée en mousse. Vérifiez la tension du secteur avant utilisation.",
      "BEST BST-102Cは、コード途中のコントローラーで280・330・380・430・480°Cの5段階に温度を設定できるはんだごてです。220V用の60W版と90W版があり、EUプラグとフォームグリップ付き。使用前に電源電圧をご確認ください。",
      "BEST BST-102C 인두는 케이블 중간의 컨트롤러로 280, 330, 380, 430, 480°C의 5단계 온도를 설정합니다. 220V용 60W와 90W 버전이 있으며 EU 플러그와 폼 그립을 갖췄습니다. 사용 전에 전원 전압을 확인하세요.",
      "Solder BEST BST-102C memiliki pengontrol pada kabel dengan lima setelan suhu: 280, 330, 380, 430, dan 480°C. Tersedia versi 60W dan 90W untuk listrik 220V, dengan colokan EU dan gagang busa. Periksa tegangan listrik Anda sebelum digunakan.",
      "تأتي كاوية BEST BST-102C بوحدة تحكم على السلك بخمسة إعدادات حرارة: 280 و330 و380 و430 و480 درجة مئوية. تتوفر بنسختي 60 و90 واط لتغذية 220 فولت، مع قابس أوروبي ومقبض إسفنجي. تحقق من جهد الكهرباء لديك قبل الاستخدام.")),
"wick-cp-1m5": (
  row("Malla desoldadora serie CP 1,5 m", "Malha dessoldadora série CP 1,5 m", "Tresse à dessouder série CP 1,5 m", "はんだ吸取線 CPシリーズ 1.5m", "솔더 위크 CP 시리즈 1.5 m", "Sumbu Penyedot Timah Seri CP 1,5 m", "فتيل إزالة اللحام سلسلة CP بطول 1.5 م"),
  row("Trenza plana de cobre para retirar soldadura, cinco anchos, rollo de 1,5 m.", "Trança plana de cobre para remover solda, cinco larguras, rolo de 1,5 m.", "Tresse plate en cuivre pour retirer la soudure, cinq largeurs, rouleau de 1,5 m.", "はんだ除去用の平編み銅線。5種類の幅、1.5m巻き。", "납 제거용 평직 구리 편조선, 5가지 폭, 1.5 m 롤.", "Anyaman tembaga pipih untuk mengangkat timah, lima lebar, gulungan 1,5 m.", "ضفيرة نحاسية مسطحة لإزالة اللحام، بخمسة عروض، لفة 1.5 م."),
  row("Trenza plana de cobre para retirar el exceso de soldadura en retrabajo de PCB y reparación electrónica. La serie CP se ofrece en cinco anchos de 1,5 a 3,5 mm (CP-1515 a CP-3515), con 1,5 m por rollo y bolsa individual. Un rollo del ancho elegido.",
      "Trança plana de cobre para remover o excesso de solda em retrabalho de PCB e reparo eletrônico. A série CP vem em cinco larguras de 1,5 a 3,5 mm (CP-1515 a CP-3515), com 1,5 m por rolo em embalagem individual. Um rolo na largura escolhida.",
      "Tresse plate en cuivre pour retirer l’excès de soudure lors de la reprise de PCB et de la réparation électronique. La série CP existe en cinq largeurs de 1,5 à 3,5 mm (CP-1515 à CP-3515), à raison de 1,5 m par rouleau sous sachet individuel. Un rouleau dans la largeur choisie.",
      "PCBのやり直しや電子機器修理で余分なはんだを除去する平編み銅線です。CPシリーズは幅1.5〜3.5mmの5種類（CP-1515〜CP-3515）、1巻1.5mの個別袋入り。選択した幅を1巻お届けします。",
      "PCB 리워크와 전자 수리 시 남은 납을 제거하는 평직 구리 편조선입니다. CP 시리즈는 1.5~3.5 mm의 5가지 폭(CP-1515~CP-3515)으로, 롤당 1.5 m이며 개별 포장됩니다. 선택한 폭 1롤 구성입니다.",
      "Anyaman tembaga pipih untuk mengangkat sisa timah saat rework PCB dan perbaikan elektronik. Seri CP tersedia dalam lima lebar dari 1,5 hingga 3,5 mm (CP-1515 hingga CP-3515), 1,5 m per gulungan dalam kemasan sendiri. Satu gulungan sesuai lebar pilihan.",
      "ضفيرة نحاسية مسطحة لإزالة اللحام الزائد أثناء إعادة العمل على لوحات PCB وإصلاح الإلكترونيات. تتوفر سلسلة CP بخمسة عروض من 1.5 إلى 3.5 مم (من CP-1515 إلى CP-3515)، بطول 1.5 م لكل لفة في كيس مستقل. لفة واحدة بالعرض المختار.")),
"wick-braid-1m5": (
  row("Malla desoldadora de cobre trenzado 1,5 m", "Malha dessoldadora de cobre trançado 1,5 m", "Tresse à dessouder en cuivre 1,5 m", "はんだ吸取線 銅編組 1.5m", "솔더 위크 구리 편조선 1.5 m", "Sumbu Penyedot Timah Anyaman Tembaga 1,5 m", "فتيل إزالة لحام من النحاس المضفور بطول 1.5 م"),
  row("Trenza de cobre para retirar soldadura en carrete compacto, cinco anchos, 1,5 m.", "Trança de cobre para remover solda em carretel compacto, cinco larguras, 1,5 m.", "Tresse en cuivre pour retirer la soudure, bobine compacte, cinq largeurs, 1,5 m.", "コンパクトなリール入りの銅編組はんだ吸取線。5種類の幅、1.5m巻き。", "소형 릴에 담긴 구리 편조 납 제거선, 5가지 폭, 1.5 m.", "Anyaman tembaga penyedot timah pada gulungan ringkas, lima lebar, 1,5 m.", "ضفيرة نحاسية لإزالة اللحام على بكرة صغيرة، بخمسة عروض، بطول 1.5 م."),
  row("Trenza desoldadora de cobre en carrete compacto transparente para limpiar el exceso de soldadura de pads y uniones. Elija un ancho de 1,5, 2,0, 2,5, 3,0 o 3,5 mm; cada rollo mide 1,5 m. Un rollo del ancho elegido.",
      "Trança dessoldadora de cobre em carretel compacto transparente para limpar o excesso de solda de pads e junções. Escolha uma largura de 1,5, 2,0, 2,5, 3,0 ou 3,5 mm; cada rolo tem 1,5 m. Um rolo na largura escolhida.",
      "Tresse à dessouder en cuivre sur bobine compacte transparente, pour éliminer l’excès de soudure des pastilles et des joints. Choisissez une largeur de 1,5, 2,0, 2,5, 3,0 ou 3,5 mm ; chaque rouleau mesure 1,5 m. Un rouleau dans la largeur choisie.",
      "透明でコンパクトなリールに入った銅製はんだ吸取線。パッドや接合部の余分なはんだを取り除きます。幅は1.5・2.0・2.5・3.0・3.5mmから選択、1巻1.5m。選択した幅を1巻お届けします。",
      "투명한 소형 릴에 담긴 구리 납 제거 편조선으로, 패드와 접합부의 남은 납을 제거합니다. 폭은 1.5, 2.0, 2.5, 3.0, 3.5 mm 중에서 선택하며 롤당 길이는 1.5 m입니다. 선택한 폭 1롤 구성입니다.",
      "Anyaman tembaga penyedot timah pada gulungan ringkas transparan untuk membersihkan sisa timah dari pad dan sambungan. Pilih lebar 1,5, 2,0, 2,5, 3,0 atau 3,5 mm; panjang tiap gulungan 1,5 m. Satu gulungan sesuai lebar pilihan.",
      "ضفيرة نحاسية لإزالة اللحام على بكرة شفافة صغيرة، لتنظيف اللحام الزائد من الوسائد والوصلات. اختر عرض 1.5 أو 2.0 أو 2.5 أو 3.0 أو 3.5 مم؛ طول كل لفة 1.5 م. لفة واحدة بالعرض المختار.")),
"jumper-wire-002": (
  row("Hilo puente aislado 0,02 mm, carrete de 40 m", "Fio jumper isolado 0,02 mm, carretel de 40 m", "Fil de pontage isolé 0,02 mm, bobine de 40 m", "絶縁ジャンパー線 0.02mm 40mリール", "절연 점퍼 와이어 0.02 mm, 40 m 릴", "Kawat Jumper Berinsulasi 0,02 mm, Gulungan 40 m", "سلك توصيل معزول 0.02 مم، بكرة 40 م"),
  row("Hilo aislado ultrafino para reparar pistas de PCB y placas base de móviles.", "Fio isolado ultrafino para reparo de trilhas de PCB e placas-mãe de celulares.", "Fil isolé ultrafin pour réparer les pistes de PCB et de cartes mères de téléphones.", "スマートフォン基板やPCBのパターン修理用の極細絶縁線。", "휴대폰 메인보드와 PCB 패턴 수리용 초극세 절연선.", "Kawat berinsulasi sangat halus untuk perbaikan jalur PCB dan motherboard ponsel.", "سلك معزول فائق الدقة لإصلاح مسارات لوحات PCB ولوحات الهواتف."),
  row("Hilo puente aislado de 0,02 mm en carrete de 40 m para reparar pistas rotas y conexiones de pads en placas base de móviles y otras PCB. Indicado para soldadura fina con microscopio o lupa.",
      "Fio jumper isolado de 0,02 mm em carretel de 40 m para reparar trilhas rompidas e conexões de pads em placas-mãe de celulares e outras PCB. Indicado para soldagem fina com microscópio ou lupa.",
      "Fil de pontage isolé de 0,02 mm en bobine de 40 m pour réparer les pistes coupées et les connexions de pastilles sur les cartes mères de téléphones et autres PCB. Adapté au soudage fin sous microscope ou loupe.",
      "スマートフォン基板などのPCBで、断線したパターンやパッドの接続を修理するための0.02mm絶縁ジャンパー線、40mリール入り。顕微鏡や拡大鏡を使う精密はんだ付けに適しています。",
      "휴대폰 메인보드와 기타 PCB의 끊어진 패턴과 패드 연결을 수리하는 0.02 mm 절연 점퍼 와이어 40 m 릴입니다. 현미경이나 확대경을 사용하는 정밀 납땜에 적합합니다.",
      "Kawat jumper berinsulasi 0,02 mm pada gulungan 40 m untuk memperbaiki jalur putus dan sambungan pad pada motherboard ponsel dan PCB lainnya. Cocok untuk penyolderan halus di bawah mikroskop atau kaca pembesar.",
      "سلك توصيل معزول بقطر 0.02 مم على بكرة 40 م لإصلاح المسارات المقطوعة ووصلات الوسائد في لوحات الهواتف ولوحات PCB الأخرى. مناسب للحام الدقيق تحت المجهر أو العدسة المكبرة.")),
"mat-s120": (
  row("Alfombrilla de reparación electrónica S120 340 × 230 mm", "Tapete para reparo eletrônico S120 340 × 230 mm", "Tapis de réparation électronique S120 340 × 230 mm", "S120 電子機器修理マット 340 × 230 mm", "S120 전자 수리 매트 340 × 230 mm", "Matras Reparasi Elektronik S120 340 × 230 mm", "حصيرة إصلاح إلكترونيات S120 مقاس 340 × 230 مم"),
  row("Alfombrilla azul con bandejas para piezas y regla moldeada.", "Tapete azul com bandejas para peças e régua moldada.", "Tapis bleu avec bacs à pièces et règle moulée.", "部品トレイと目盛り付きの青い修理マット。", "부품 보관 트레이와 눈금자가 있는 파란색 수리 매트.", "Matras biru dengan baki komponen dan penggaris cetak.", "حصيرة زرقاء بأحواض للقطع ومسطرة بارزة."),
  mat("La S120 es una alfombrilla de trabajo de 340 × 230 mm para reparar móviles y PCB. Las bandejas de los bordes mantienen ordenados los tornillos y las piezas pequeñas, y la superficie lleva una regla moldeada.",
      "O S120 é um tapete de trabalho de 340 × 230 mm para reparo de celulares e PCB. As bandejas nas bordas mantêm parafusos e peças pequenas organizados, e há uma régua moldada na superfície.",
      "Le S120 est un tapis de travail de 340 × 230 mm pour la réparation de téléphones et de PCB. Les bacs sur les bords gardent vis et petites pièces triées, et une règle est moulée dans la surface.",
      "S120は、スマートフォンやPCBの修理に使う340 × 230 mmの作業マットです。縁のトレイでネジや小さな部品を整理でき、表面には目盛りが成形されています。",
      "S120은 휴대폰과 PCB 수리용 340 × 230 mm 작업 매트입니다. 가장자리 트레이에 나사와 작은 부품을 정리할 수 있고 표면에 눈금자가 새겨져 있습니다.",
      "S120 adalah matras kerja 340 × 230 mm untuk perbaikan ponsel dan PCB. Baki di tepinya menjaga sekrup dan komponen kecil tetap tertata, dan skala penggaris tercetak di permukaannya.",
      "‏S120 حصيرة عمل بمقاس 340 × 230 مم لإصلاح الهواتف ولوحات PCB. تحافظ الأحواض على الأطراف على ترتيب البراغي والقطع الصغيرة، مع مسطرة بارزة على السطح.")),
"mat-s130": (
  row("Alfombrilla de reparación de silicona S130 350 × 250 mm", "Tapete de reparo de silicone S130 350 × 250 mm", "Tapis de réparation en silicone S130 350 × 250 mm", "S130 シリコン修理マット 350 × 250 mm", "S130 실리콘 수리 매트 350 × 250 mm", "Matras Reparasi Silikon S130 350 × 250 mm", "حصيرة إصلاح من السيليكون S130 مقاس 350 × 250 مم"),
  row("Alfombrilla azul de silicona con casillas numeradas para tornillos y bandejas.", "Tapete azul de silicone com compartimentos numerados para parafusos e bandejas.", "Tapis bleu en silicone avec cases à vis numérotées et bacs à pièces.", "番号付きネジ仕切りと部品トレイを備えた青いシリコンマット。", "번호가 매겨진 나사 칸과 부품 트레이가 있는 파란색 실리콘 매트.", "Matras silikon biru dengan kotak sekrup bernomor dan baki komponen.", "حصيرة سيليكون زرقاء بخانات مرقمة للبراغي وأحواض للقطع."),
  mat("La S130 es una alfombrilla de silicona de 350 × 250 mm para reparar móviles y PCB. Las casillas numeradas mantienen los tornillos en orden durante el desmontaje y las bandejas separadas guardan las piezas pequeñas.",
      "O S130 é um tapete de silicone de 350 × 250 mm para reparo de celulares e PCB. Os compartimentos numerados mantêm os parafusos em ordem durante a desmontagem, e bandejas separadas guardam peças pequenas.",
      "Le S130 est un tapis en silicone de 350 × 250 mm pour la réparation de téléphones et de PCB. Les cases numérotées gardent les vis dans l’ordre pendant le démontage, et des bacs séparés accueillent les petites pièces.",
      "S130は、スマートフォンやPCBの修理に使う350 × 250 mmのシリコン作業マットです。番号付きの仕切りで分解時のネジを順番どおりに保管でき、小さな部品は専用トレイに置けます。",
      "S130은 휴대폰과 PCB 수리용 350 × 250 mm 실리콘 작업 매트입니다. 번호가 매겨진 칸에 분해한 나사를 순서대로 보관하고, 별도 트레이에 작은 부품을 둘 수 있습니다.",
      "S130 adalah matras kerja silikon 350 × 250 mm untuk perbaikan ponsel dan PCB. Kotak bernomor menjaga urutan sekrup saat pembongkaran, dan baki terpisah menampung komponen kecil.",
      "‏S130 حصيرة عمل من السيليكون بمقاس 350 × 250 مم لإصلاح الهواتف ولوحات PCB. تحافظ الخانات المرقمة على ترتيب البراغي أثناء التفكيك، وتحفظ أحواض منفصلة القطع الصغيرة.")),
"mat-bst1": (
  row("Alfombrilla magnética de trabajo BEST BST-1 30 × 25 cm", "Tapete magnético de trabalho BEST BST-1 30 × 25 cm", "Tapis de travail magnétique BEST BST-1 30 × 25 cm", "BEST BST-1 マグネット作業マット 30 × 25 cm", "BEST BST-1 자석 작업 매트 30 × 25 cm", "Matras Kerja Magnetik BEST BST-1 30 × 25 cm", "حصيرة عمل مغناطيسية BEST BST-1 مقاس 30 × 25 سم"),
  row("Alfombrilla magnética con cuadrícula que mantiene los tornillos en orden al reparar móviles.", "Tapete magnético quadriculado que mantém os parafusos em ordem no reparo de celulares.", "Tapis magnétique quadrillé qui garde les vis en ordre pendant la réparation de téléphones.", "スマートフォン修理中のネジを整理できる、マス目付きマグネットマット。", "휴대폰 수리 중 나사를 순서대로 정리하는 격자형 자석 매트.", "Matras magnetik berpetak yang menjaga urutan sekrup saat memperbaiki ponsel.", "حصيرة مغناطيسية مقسمة إلى مربعات تحفظ ترتيب البراغي أثناء إصلاح الهاتف."),
  mat("La BEST BST-1 es una alfombrilla magnética de 30 × 25 cm dividida en cuadrícula. Coloque los tornillos y las piezas metálicas pequeñas por secciones para que sigan en orden mientras desmonta y vuelve a montar un dispositivo.",
      "O BEST BST-1 é um tapete magnético de 30 × 25 cm dividido em quadrículas. Coloque parafusos e pequenas peças metálicas por seção para que fiquem em ordem enquanto você desmonta e remonta um aparelho.",
      "Le BEST BST-1 est un tapis de travail magnétique de 30 × 25 cm divisé en quadrillage. Placez les vis et petites pièces métalliques par section pour qu’elles restent en ordre pendant le démontage et le remontage d’un appareil.",
      "BEST BST-1は、マス目で区切られた30 × 25 cmのマグネット作業マットです。ネジや小さな金属部品を区画ごとに置けば、分解から組み立てまで順番を保てます。",
      "BEST BST-1은 격자로 나뉜 30 × 25 cm 자석 작업 매트입니다. 나사와 작은 금속 부품을 칸별로 놓으면 기기를 분해하고 다시 조립하는 동안 순서가 유지됩니다.",
      "BEST BST-1 adalah matras kerja magnetik 30 × 25 cm yang terbagi menjadi petak. Letakkan sekrup dan komponen logam kecil per petak agar tetap berurutan saat Anda membongkar dan merakit kembali perangkat.",
      "‏BEST BST-1 حصيرة عمل مغناطيسية بمقاس 30 × 25 سم مقسمة إلى مربعات. ضع البراغي والقطع المعدنية الصغيرة في أقسامها لتبقى مرتبة أثناء تفكيك الجهاز وإعادة تجميعه.")),
"holder-bst001d": holder("BST-001D",
  ["Mordaza ajustable para PCB con base metálica y ocho rebajes con forma.", "Suporte ajustável para PCB com base metálica e oito rebaixos moldados.", "Étau réglable pour PCB sur base métallique à huit empreintes.", "8か所の成形くぼみがある金属ベースの調整式PCBクランプ。", "8개의 성형 홈이 있는 금속 베이스의 조절식 PCB 클램프.", "Penjepit PCB yang dapat disetel dengan alas logam dan delapan cekungan.", "مشبك PCB قابل للضبط على قاعدة معدنية بثمانية تجاويف."],
  ["La base metálica tiene ocho rebajes con forma y cuatro patas.", "A base metálica tem oito rebaixos moldados e quatro pés.", "La base métallique comporte huit empreintes et quatre pieds.", "金属ベースには8か所の成形くぼみと4つの脚があります。", "금속 베이스에는 성형 홈 8개와 받침 4개가 있습니다.", "Alas logamnya memiliki delapan cekungan dan empat kaki.", "تضم القاعدة المعدنية ثمانية تجاويف وأربع أقدام."]),
"holder-bst001c": holder("BST-001C",
  ["Mordaza ajustable para PCB con base metálica de color dorado.", "Suporte ajustável para PCB com base metálica dourada.", "Étau réglable pour PCB sur base métallique dorée.", "ゴールドカラーの金属ベースの調整式PCBクランプ。", "골드 색상 금속 베이스의 조절식 PCB 클램프.", "Penjepit PCB yang dapat disetel dengan alas logam warna emas.", "مشبك PCB قابل للضبط على قاعدة معدنية ذهبية اللون."],
  ["La base metálica tiene un acabado dorado.", "A base metálica tem acabamento dourado.", "La base métallique a une finition dorée.", "金属ベースはゴールドカラー仕上げです。", "금속 베이스는 골드 색상으로 마감되었습니다.", "Alas logamnya berwarna emas.", "القاعدة المعدنية بلون ذهبي."]),
"holder-m001": holder("M001",
  ["Mordaza ajustable para PCB con base metálica verde y orificios de montaje.", "Suporte ajustável para PCB com base metálica verde e furos de fixação.", "Étau réglable pour PCB sur base métallique verte avec trous de fixation.", "取付穴付きの緑色金属ベースの調整式PCBクランプ。", "고정용 구멍이 있는 녹색 금속 베이스의 조절식 PCB 클램프.", "Penjepit PCB yang dapat disetel dengan alas logam hijau berlubang pemasangan.", "مشبك PCB قابل للضبط على قاعدة معدنية خضراء بفتحات تثبيت."],
  ["La base metálica verde tiene orificios de montaje.", "A base metálica verde tem furos de fixação.", "La base métallique verte comporte des trous de fixation.", "緑色の金属ベースには取付穴があります。", "녹색 금속 베이스에는 고정용 구멍이 있습니다.", "Alas logam hijaunya memiliki lubang pemasangan.", "تضم القاعدة المعدنية الخضراء فتحات تثبيت."]),
"holder-m001a": holder("M001A",
  ["Mordaza ajustable para PCB con base de acero inoxidable y orificios de montaje.", "Suporte ajustável para PCB com base de aço inoxidável e furos de fixação.", "Étau réglable pour PCB sur base en acier inoxydable avec trous de fixation.", "取付穴付きステンレスベースの調整式PCBクランプ。", "고정용 구멍이 있는 스테인리스 베이스의 조절식 PCB 클램프.", "Penjepit PCB yang dapat disetel dengan alas baja tahan karat berlubang pemasangan.", "مشبك PCB قابل للضبط على قاعدة من الفولاذ المقاوم للصدأ بفتحات تثبيت."],
  ["La base de acero inoxidable tiene orificios de montaje.", "A base de aço inoxidável tem furos de fixação.", "La base en acier inoxydable comporte des trous de fixation.", "ステンレスベースには取付穴があります。", "스테인리스 베이스에는 고정용 구멍이 있습니다.", "Alas baja tahan karatnya memiliki lubang pemasangan.", "تضم القاعدة الفولاذية المقاومة للصدأ فتحات تثبيت."], knob=True),
"tweezers-vetus-esd": (
  row("Pinzas de precisión VETUS ESD (ESD-10 a ESD-17)", "Pinças de precisão VETUS ESD (ESD-10 a ESD-17)", "Pinces de précision VETUS ESD (ESD-10 à ESD-17)", "VETUS ESD 精密ピンセット（ESD-10〜ESD-17）", "VETUS ESD 정밀 핀셋 (ESD-10 ~ ESD-17)", "Pinset Presisi VETUS ESD (ESD-10 hingga ESD-17)", "ملاقط دقيقة VETUS ESD (من ESD-10 إلى ESD-17)"),
  row("Pinzas antiestáticas y antimagnéticas en ocho modelos, se venden por unidad.", "Pinças antiestáticas e antimagnéticas em oito modelos, vendidas por unidade.", "Pinces antistatiques et antimagnétiques en huit modèles, vendues à l’unité.", "静電気防止・非磁性ピンセット。8モデル、1本単位で販売。", "정전기 방지·비자성 핀셋, 8가지 모델, 개별 판매.", "Pinset antistatis dan antimagnetik dalam delapan model, dijual satuan.", "ملاقط مضادة للكهرباء الساكنة والمغناطيسية بثمانية طرازات، تُباع منفردة."),
  row("Pinzas VETUS ESD para manipular componentes pequeños en montaje de PCB y reparación electrónica. Los ocho modelos, de ESD-10 a ESD-17, incluyen puntas rectas, planas, curvas y en ángulo, con unos 110 a 140 mm de largo. Se venden por unidad; indíquenos el modelo que necesita.",
      "Pinças VETUS ESD para manusear componentes pequenos em montagem de PCB e reparo eletrônico. Os oito modelos, de ESD-10 a ESD-17, têm pontas retas, planas, curvas e anguladas, com cerca de 110 a 140 mm de comprimento. Vendidas por unidade; informe o modelo desejado.",
      "Pinces VETUS ESD pour manipuler de petits composants lors de l’assemblage de PCB et de la réparation électronique. Les huit modèles, de ESD-10 à ESD-17, offrent des pointes droites, plates, courbes et coudées, pour une longueur d’environ 110 à 140 mm. Vendues à l’unité ; indiquez-nous le modèle souhaité.",
      "PCB組立や電子機器修理で小さな部品を扱うためのVETUS ESDピンセット。ESD-10〜ESD-17の8モデルに、ストレート・平型・曲げ・角度付きの先端があり、長さは約110〜140mmです。1本単位の販売ですので、ご希望のモデルをお知らせください。",
      "PCB 조립과 전자 수리에서 작은 부품을 다루는 VETUS ESD 핀셋입니다. ESD-10부터 ESD-17까지 8가지 모델에 직선, 평면, 곡선, 각진 팁이 있으며 길이는 약 110~140 mm입니다. 개별 판매이므로 필요한 모델을 알려 주세요.",
      "Pinset VETUS ESD untuk menangani komponen kecil dalam perakitan PCB dan perbaikan elektronik. Delapan model, ESD-10 hingga ESD-17, mencakup ujung lurus, pipih, lengkung, dan bersudut dengan panjang sekitar 110 hingga 140 mm. Dijual satuan; beri tahu kami model yang Anda perlukan.",
      "ملاقط VETUS ESD للتعامل مع المكونات الصغيرة في تجميع لوحات PCB وإصلاح الإلكترونيات. تشمل الطرازات الثمانية من ESD-10 إلى ESD-17 رؤوسًا مستقيمة ومسطحة ومنحنية ومائلة، بطول 110 إلى 140 مم تقريبًا. تُباع منفردة؛ أخبرنا بالطراز المطلوب.")),
"tweezers-bst-c": (
  row("Pinzas de precisión BEST (BST-10C a BST-17C)", "Pinças de precisão BEST (BST-10C a BST-17C)", "Pinces de précision BEST (BST-10C à BST-17C)", "BEST 精密ピンセット（BST-10C〜BST-17C）", "BEST 정밀 핀셋 (BST-10C ~ BST-17C)", "Pinset Presisi BEST (BST-10C hingga BST-17C)", "ملاقط دقيقة BEST (من BST-10C إلى BST-17C)"),
  row("Pinzas de acero inoxidable en ocho modelos y colores, se venden por unidad.", "Pinças de aço inoxidável em oito modelos e cores, vendidas por unidade.", "Pinces en acier inoxydable en huit modèles et couleurs, vendues à l’unité.", "ステンレス製ピンセット。8モデル・8色、1本単位で販売。", "스테인리스 핀셋, 8가지 모델과 색상, 개별 판매.", "Pinset baja tahan karat dalam delapan model dan warna, dijual satuan.", "ملاقط من الفولاذ المقاوم للصدأ بثمانية طرازات وألوان، تُباع منفردة."),
  row("Pinzas de precisión BEST de acero inoxidable para electrónica, montaje de PCB y otras piezas pequeñas. Los ocho modelos, de BST-10C a BST-17C, incluyen puntas rectas, planas, curvas y acodadas, cada uno en su color. Se venden por unidad; indíquenos el modelo que necesita.",
      "Pinças de precisão BEST de aço inoxidável para eletrônica, montagem de PCB e outras peças pequenas. Os oito modelos, de BST-10C a BST-17C, têm pontas retas, planas, curvas e deslocadas, cada um em sua cor. Vendidas por unidade; informe o modelo desejado.",
      "Pinces de précision BEST en acier inoxydable pour l’électronique, l’assemblage de PCB et autres petites pièces. Les huit modèles, de BST-10C à BST-17C, offrent des pointes droites, plates, courbes et déportées, chacun dans sa couleur. Vendues à l’unité ; indiquez-nous le modèle souhaité.",
      "電子機器、PCB組立、その他の小さな部品に使えるBESTのステンレス製精密ピンセット。BST-10C〜BST-17Cの8モデルに、ストレート・平型・曲げ・オフセットの先端があり、それぞれ色が異なります。1本単位の販売ですので、ご希望のモデルをお知らせください。",
      "전자 부품, PCB 조립, 기타 작은 부품용 BEST 스테인리스 정밀 핀셋입니다. BST-10C부터 BST-17C까지 8가지 모델에 직선, 평면, 곡선, 오프셋 팁이 있으며 모델마다 색상이 다릅니다. 개별 판매이므로 필요한 모델을 알려 주세요.",
      "Pinset presisi BEST dari baja tahan karat untuk elektronik, perakitan PCB, dan komponen kecil lainnya. Delapan model, BST-10C hingga BST-17C, mencakup ujung lurus, pipih, lengkung, dan offset, masing-masing dengan warna sendiri. Dijual satuan; beri tahu kami model yang Anda perlukan.",
      "ملاقط دقيقة BEST من الفولاذ المقاوم للصدأ للإلكترونيات وتجميع لوحات PCB والقطع الصغيرة الأخرى. تشمل الطرازات الثمانية من BST-10C إلى BST-17C رؤوسًا مستقيمة ومسطحة ومنحنية ومزاحة، ولكل طراز لونه. تُباع منفردة؛ أخبرنا بالطراز المطلوب.")),
"multimeter-dt9205m": (
  row("Multímetro digital BEST DT-9205M", "Multímetro digital BEST DT-9205M", "Multimètre numérique BEST DT-9205M", "BEST DT-9205M デジタルマルチメーター", "BEST DT-9205M 디지털 멀티미터", "Multimeter Digital BEST DT-9205M", "جهاز قياس رقمي متعدد BEST DT-9205M"),
  row("Multímetro LCD para tensión, corriente, resistencia y capacitancia, con cables y pila.", "Multímetro LCD para tensão, corrente, resistência e capacitância, com cabos e bateria.", "Multimètre LCD pour tension, courant, résistance et capacité, avec cordons et pile.", "電圧・電流・抵抗・静電容量を測定できるLCDマルチメーター。テストリードと電池付き。", "전압·전류·저항·정전용량을 측정하는 LCD 멀티미터, 테스트 리드와 배터리 포함.", "Multimeter LCD untuk tegangan, arus, resistansi, dan kapasitansi, dengan kabel uji dan baterai.", "جهاز قياس بشاشة LCD للجهد والتيار والمقاومة والسعة، مع أسلاك اختبار وبطارية."),
  row("El BEST DT-9205M mide tensión y corriente CA y CC, resistencia y capacitancia, y comprueba diodos, continuidad y transistores (hFE). Tiene pantalla LCD grande, selector manual de rango y apagado automático. Incluye un par de cables de prueba y una pila de 9 V.",
      "O BEST DT-9205M mede tensão e corrente CA e CC, resistência e capacitância, e testa diodos, continuidade e transistores (hFE). Tem visor LCD grande, seletor manual de escala e desligamento automático. Acompanha um par de cabos de teste e uma bateria de 9 V.",
      "Le BEST DT-9205M mesure la tension et le courant CA et CC, la résistance et la capacité, et teste les diodes, la continuité et les transistors (hFE). Il dispose d’un grand écran LCD, d’un sélecteur de calibre manuel et de l’arrêt automatique. Livré avec une paire de cordons de mesure et une pile 9 V.",
      "BEST DT-9205Mは、交流・直流の電圧と電流、抵抗、静電容量を測定し、ダイオード、導通、トランジスタ（hFE）のテストもできます。大型LCD、手動レンジ切替ダイヤル、オートパワーオフを搭載。テストリード1組と9V電池が付属します。",
      "BEST DT-9205M은 교류·직류 전압과 전류, 저항, 정전용량을 측정하고 다이오드, 통전, 트랜지스터(hFE)도 테스트합니다. 대형 LCD, 수동 레인지 다이얼, 자동 전원 꺼짐 기능이 있습니다. 테스트 리드 1쌍과 9V 배터리가 제공됩니다.",
      "BEST DT-9205M mengukur tegangan dan arus AC serta DC, resistansi, dan kapasitansi, serta menguji dioda, kontinuitas, dan transistor (hFE). Memiliki layar LCD besar, dial rentang manual, dan mati otomatis. Dilengkapi sepasang kabel uji dan baterai 9V.",
      "يقيس BEST DT-9205M الجهد والتيار المتردد والمستمر والمقاومة والسعة، ويختبر الدايودات والاستمرارية والترانزستورات (hFE). مزود بشاشة LCD كبيرة ومفتاح يدوي لاختيار المدى وإيقاف تلقائي. يأتي مع زوج من أسلاك الاختبار وبطارية 9 فولت.")),
"test-leads-bst050jp": (
  row("Puntas de prueba para multímetro BEST BST-050-JP", "Pontas de prova para multímetro BEST BST-050-JP", "Cordons de mesure pour multimètre BEST BST-050-JP", "BEST BST-050-JP マルチメーター用テストリード", "BEST BST-050-JP 멀티미터 테스트 리드", "Kabel Uji Multimeter BEST BST-050-JP", "أسلاك اختبار لجهاز القياس BEST BST-050-JP"),
  row("Puntas de aguja finas de 0,1 mm con cable de silicona, un par rojo y negro.", "Pontas de agulha finas de 0,1 mm com cabo de silicone, um par vermelho e preto.", "Pointes aiguilles fines de 0,1 mm sur câble silicone, une paire rouge et noire.", "0.1mmの極細ニードルプローブとシリコンケーブル、赤黒1組。", "0.1 mm 미세 니들 프로브와 실리콘 케이블, 빨강·검정 1쌍.", "Probe jarum halus 0,1 mm dengan kabel silikon, sepasang merah dan hitam.", "مجسات إبرية دقيقة 0.1 مم بكابل سيليكون، زوج أحمر وأسود."),
  row("Las puntas de prueba BEST BST-050-JP tienen agujas finas y reemplazables para llegar a puntos de prueba pequeños en PCB. El cable de silicona mide unos 76 cm y termina en conectores banana acodados. Se suministra un cable rojo y uno negro con capuchones protectores; el multímetro no está incluido.",
      "As pontas de prova BEST BST-050-JP têm agulhas finas e substituíveis para alcançar pontos de teste pequenos em PCB. O cabo de silicone tem cerca de 76 cm e termina em plugues banana em ângulo reto. Acompanha um cabo vermelho e um preto com capas protetoras; o multímetro não está incluído.",
      "Les cordons BEST BST-050-JP ont des pointes aiguilles fines et remplaçables pour atteindre les petits points de test sur PCB. Le câble silicone mesure environ 76 cm et se termine par des fiches bananes coudées. Livrés par paire, un rouge et un noir, avec capuchons de protection ; multimètre non inclus.",
      "BEST BST-050-JPテストリードは、交換可能な極細ニードルプローブでPCBの小さなテストポイントに届きます。シリコンケーブルは約76cmで、先端はL型バナナプラグ。保護キャップ付きの赤黒各1本のセットで、マルチメーターは付属しません。",
      "BEST BST-050-JP 테스트 리드는 교체 가능한 미세 니들 프로브로 PCB의 작은 테스트 포인트에 닿을 수 있습니다. 실리콘 케이블 길이는 약 76 cm이며 끝은 L자형 바나나 플러그입니다. 보호 캡이 있는 빨강·검정 리드 각 1개로 구성되며 멀티미터는 포함되지 않습니다.",
      "Kabel uji BEST BST-050-JP memiliki probe jarum halus yang dapat diganti untuk menjangkau titik uji kecil pada PCB. Kabel silikonnya sepanjang sekitar 76 cm dan berujung steker banana siku. Berisi satu kabel merah dan satu hitam dengan tutup pelindung; multimeter tidak termasuk.",
      "تأتي أسلاك الاختبار BEST BST-050-JP بمجسات إبرية دقيقة قابلة للاستبدال للوصول إلى نقاط الاختبار الصغيرة على لوحات PCB. يبلغ طول كابل السيليكون نحو 76 سم وينتهي بمقابس موزية بزاوية قائمة. تشمل سلكًا أحمر وآخر أسود مع أغطية واقية؛ جهاز القياس غير مشمول.")),
}

SPEC_KEYS = {
 "Power": row("Potencia", "Potência", "Puissance", "消費電力", "소비 전력", "Daya", "القدرة"),
 "Voltage": row("Tensión", "Tensão", "Tension", "電圧", "전압", "Tegangan", "الجهد"),
 "Plug": row("Enchufe", "Plugue", "Prise", "プラグ", "플러그", "Colokan", "القابس"),
 "Width": row("Ancho", "Largura", "Largeur", "幅", "폭", "Lebar", "العرض"),
 "Size": row("Tamaño", "Tamanho", "Dimensions", "サイズ", "크기", "Ukuran", "المقاس"),
 "Base": row("Base", "Base", "Base", "ベース", "베이스", "Alas", "القاعدة"),
 "Tips": row("Puntas", "Pontas", "Pointes", "先端形状", "팁 형태", "Ujung", "الرؤوس"),
 "Measures": row("Mediciones", "Medições", "Mesures", "測定項目", "측정 항목", "Pengukuran", "القياسات"),
 "Tip diameter": row("Diámetro de la punta", "Diâmetro da ponta", "Diamètre de la pointe", "先端径", "팁 직경", "Diameter ujung", "قطر الرأس"),
 "Cable length": row("Longitud del cable", "Comprimento do cabo", "Longueur du câble", "ケーブル長", "케이블 길이", "Panjang kabel", "طول الكابل"),
}
SPEC_VALUES = {
 "Flux (2.0%)": row("Flux (2,0 %)", "Fluxo (2,0%)", "Flux (2,0 %)", "フラックス（2.0%）", "플럭스 (2.0%)", "Fluks (2,0%)", "فلكس (2.0%)"),
 "EU 2-pin": row("UE, 2 clavijas", "UE, 2 pinos", "UE, 2 broches", "EU 2ピン", "EU 2핀", "EU 2 pin", "أوروبي بدبوسين"),
 "220 - 240V AC": row("220 - 240 V CA", "220 - 240 V CA", "220 - 240 V CA", "AC 220 - 240V", "AC 220 - 240V", "220 - 240V AC", "220 - 240 فولت تيار متردد"),
 "280 - 480°C (5 settings)": row("280 - 480 °C (5 ajustes)", "280 - 480 °C (5 ajustes)", "280 - 480 °C (5 réglages)", "280 - 480°C（5段階）", "280 - 480°C (5단계)", "280 - 480°C (5 setelan)", "280 - 480 درجة مئوية (5 إعدادات)"),
 "Iron + 5 spare tips + metal rest": row("Soldador + 5 puntas de repuesto + soporte metálico", "Ferro + 5 pontas extras + apoio metálico", "Fer + 5 pannes de rechange + repose-fer métallique", "はんだごて＋予備こて先5本＋金属製こて台", "인두 + 예비 팁 5개 + 금속 받침대", "Solder + 5 mata cadangan + dudukan logam", "كاوية + 5 رؤوس احتياطية + مسند معدني"),
 "Desoldering braid": row("Malla desoldadora", "Malha dessoldadora", "Tresse à dessouder", "はんだ吸取線", "솔더 위크", "Sumbu penyedot timah", "ضفيرة إزالة اللحام"),
 "Copper": row("Cobre", "Cobre", "Cuivre", "銅", "구리", "Tembaga", "نحاس"),
 "1 roll (selected width)": row("1 rollo (ancho elegido)", "1 rolo (largura escolhida)", "1 rouleau (largeur choisie)", "1巻（選択した幅）", "1롤 (선택한 폭)", "1 gulungan (lebar pilihan)", "لفة واحدة (بالعرض المختار)"),
 "PCB rework & solder removal": row("Retrabajo de PCB y eliminación de soldadura", "Retrabalho de PCB e remoção de solda", "Reprise de PCB et retrait de soudure", "PCBのやり直し・はんだ除去", "PCB 리워크 및 납 제거", "Rework PCB & pengangkatan timah", "إعادة العمل على PCB وإزالة اللحام"),
 "Insulated jumper wire": row("Hilo puente aislado", "Fio jumper isolado", "Fil de pontage isolé", "絶縁ジャンパー線", "절연 점퍼 와이어", "Kawat jumper berinsulasi", "سلك توصيل معزول"),
 "1 reel": row("1 carrete", "1 carretel", "1 bobine", "1リール", "1릴", "1 gulungan", "بكرة واحدة"),
 "Phone motherboard & PCB repair": row("Reparación de placas base de móviles y PCB", "Reparo de placas-mãe de celulares e PCB", "Réparation de cartes mères de téléphones et PCB", "スマートフォン基板・PCBの修理", "휴대폰 메인보드 및 PCB 수리", "Perbaikan motherboard ponsel & PCB", "إصلاح لوحات الهواتف وPCB"),
 "Phone & PCB repair": row("Reparación de móviles y PCB", "Reparo de celulares e PCB", "Réparation de téléphones et PCB", "スマートフォン・PCBの修理", "휴대폰 및 PCB 수리", "Perbaikan ponsel & PCB", "إصلاح الهواتف وPCB"),
 "Repair mat": row("Alfombrilla de reparación", "Tapete de reparo", "Tapis de réparation", "修理マット", "수리 매트", "Matras reparasi", "حصيرة إصلاح"),
 "Magnetic mat": row("Alfombrilla magnética", "Tapete magnético", "Tapis magnétique", "マグネットマット", "자석 매트", "Matras magnetik", "حصيرة مغناطيسية"),
 "Silicone": row("Silicona", "Silicone", "Silicone", "シリコン", "실리콘", "Silikon", "سيليكون"),
 "Adjustable PCB holder": row("Soporte ajustable para PCB", "Suporte ajustável para PCB", "Support de PCB réglable", "調整式PCBホルダー", "조절식 PCB 홀더", "Penjepit PCB yang dapat disetel", "حامل PCB قابل للضبط"),
 "Metal, eight shaped recesses": row("Metal, ocho rebajes con forma", "Metal, oito rebaixos moldados", "Métal, huit empreintes", "金属製、成形くぼみ8か所", "금속, 성형 홈 8개", "Logam, delapan cekungan", "معدن بثمانية تجاويف"),
 "Metal, gold color": row("Metal, color dorado", "Metal, cor dourada", "Métal, couleur dorée", "金属製、ゴールドカラー", "금속, 골드 색상", "Logam, warna emas", "معدن بلون ذهبي"),
 "Metal, green": row("Metal, verde", "Metal, verde", "Métal, vert", "金属製、緑", "금속, 초록", "Logam, hijau", "معدن أخضر"),
 "PCB holder + retail box": row("Soporte para PCB + caja", "Suporte para PCB + caixa", "Support de PCB + boîte", "PCBホルダー＋化粧箱", "PCB 홀더 + 박스", "Penjepit PCB + kotak", "حامل PCB + علبة"),
 "Anti-static, antimagnetic tweezers": row("Pinzas antiestáticas y antimagnéticas", "Pinças antiestáticas e antimagnéticas", "Pinces antistatiques et antimagnétiques", "静電気防止・非磁性ピンセット", "정전기 방지·비자성 핀셋", "Pinset antistatis dan antimagnetik", "ملاقط مضادة للكهرباء الساكنة والمغناطيسية"),
 "Straight / flat / curved / angled": row("Recta / plana / curva / en ángulo", "Reta / plana / curva / angulada", "Droite / plate / courbe / coudée", "ストレート / 平型 / 曲げ / 角度付き", "직선 / 평면 / 곡선 / 각진형", "Lurus / pipih / lengkung / bersudut", "مستقيم / مسطح / منحنٍ / مائل"),
 "Straight / flat / curved / offset": row("Recta / plana / curva / acodada", "Reta / plana / curva / deslocada", "Droite / plate / courbe / déportée", "ストレート / 平型 / 曲げ / オフセット", "직선 / 평면 / 곡선 / 오프셋", "Lurus / pipih / lengkung / offset", "مستقيم / مسطح / منحنٍ / مزاح"),
 "1 pc (selected model)": row("1 ud. (modelo elegido)", "1 un. (modelo escolhido)", "1 pièce (modèle choisi)", "1本（選択したモデル）", "1개 (선택한 모델)", "1 buah (model pilihan)", "قطعة واحدة (الطراز المختار)"),
 "Digital multimeter": row("Multímetro digital", "Multímetro digital", "Multimètre numérique", "デジタルマルチメーター", "디지털 멀티미터", "Multimeter digital", "جهاز قياس رقمي متعدد"),
 "Voltage / current / resistance / capacitance": row("Tensión / corriente / resistencia / capacitancia", "Tensão / corrente / resistência / capacitância", "Tension / courant / résistance / capacité", "電圧 / 電流 / 抵抗 / 静電容量", "전압 / 전류 / 저항 / 정전용량", "Tegangan / arus / resistansi / kapasitansi", "الجهد / التيار / المقاومة / السعة"),
 "Multimeter + test leads + 9V battery": row("Multímetro + cables de prueba + pila de 9 V", "Multímetro + cabos de teste + bateria de 9 V", "Multimètre + cordons de mesure + pile 9 V", "マルチメーター＋テストリード＋9V電池", "멀티미터 + 테스트 리드 + 9V 배터리", "Multimeter + kabel uji + baterai 9V", "جهاز قياس + أسلاك اختبار + بطارية 9 فولت"),
 "Multimeter test leads": row("Puntas de prueba para multímetro", "Pontas de prova para multímetro", "Cordons de mesure pour multimètre", "マルチメーター用テストリード", "멀티미터 테스트 리드", "Kabel uji multimeter", "أسلاك اختبار لجهاز القياس"),
 "76 cm (30 in)": row("76 cm (30 pulg.)", "76 cm (30 pol.)", "76 cm (30 po)", "76 cm（30インチ）", "76 cm (30인치)", "76 cm (30 inci)", "76 سم (30 بوصة)"),
 "1 red + 1 black lead": row("1 cable rojo + 1 negro", "1 cabo vermelho + 1 preto", "1 cordon rouge + 1 noir", "赤1本＋黒1本", "빨강 1개 + 검정 1개", "1 kabel merah + 1 hitam", "سلك أحمر + سلك أسود"),
}


def put(table, en, vals, wrap="%s"):
    assert set(vals) == set(L), en
    table[wrap % esc(en)] = {l: wrap % esc(v) for l, v in vals.items()}


tools, detail = {}, {}
for slug, (title, short, overview) in TR.items():
    p = BY[slug]
    put(tools, p["title"], title)
    put(tools, p["short"], short)
    put(detail, p["overview"], overview)
for en, vals in {**SPEC_KEYS, **SPEC_VALUES}.items():
    put(detail, en, vals, "<td>%s</td>")

for name, add in (("translations_tools.json", tools), ("translations_detail.json", detail)):
    path = os.path.join(HERE, name)
    data = json.load(open(path, encoding="utf-8"))
    data.update(add)
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("merged %d entries -> %s (now %d keys)" % (len(add), name, len(data)))
