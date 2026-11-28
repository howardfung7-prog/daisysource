#!/usr/bin/env python3
"""Translations for products added in store syncs (15 on 2026-11-22, 3 + 2 on 2026-11-28).

English source strings are read from tools/build_products.py (by slug) and
HTML-escaped exactly as the generator does, so keys always match the pages.
Writes titles/short descriptions + the "Solder Mask" badge into
translations_tools.json, and overviews + spec keys/values + the Solder Mask
category label into translations_detail.json. Idempotent.
Run:  python3 i18n/_add_tr_2026_11.py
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

# slug -> (title, short, overview), each a 7-language row
TR = {
 "kek-nc559-5pcs": (
  row("Pasta de flux KEK NC-559-ASM 5 x 10cc, pack mayorista", "Pasta de fluxo KEK NC-559-ASM 5 x 10cc, pacote atacado", "Pâte de flux KEK NC-559-ASM 5 x 10cc, pack de gros", "KEK NC-559-ASM フラックスペースト 5 x 10cc 業務用パック", "KEK NC-559-ASM 플럭스 페이스트 5 x 10cc 도매 팩", "Pasta Fluks KEK NC-559-ASM 5 x 10cc Paket Grosir", "معجون لحام KEK NC-559-ASM 5 x 10cc عبوة جملة"),
  row("Cinco jeringas NC-559-ASM de 10cc con 5 émbolos y 10 puntas dosificadoras.", "Cinco seringas NC-559-ASM de 10cc com 5 êmbolos e 10 pontas dosadoras.", "Cinq seringues NC-559-ASM de 10cc avec 5 pistons et 10 embouts de dosage.", "10ccのNC-559-ASMシリンジ5本、プランジャー5本とディスペンスチップ10個付き。", "10cc NC-559-ASM 주사기 5개, 플런저 5개와 디스펜싱 팁 10개 포함.", "Lima jarum suntik NC-559-ASM 10cc dengan 5 plunger dan 10 tip dispensing.", "خمس حقن NC-559-ASM سعة 10cc مع 5 مكابس و10 أطراف توزيع."),
  row("Pack mayorista directo de fábrica con cinco jeringas de pasta de flux KEK NC-559-ASM (10cc cada una), con cinco émbolos y diez puntas dosificadoras, para reballing de BGA y retrabajo de PCB y SMD. Ideal para talleres que usan flux a diario.",
      "Pacote atacado direto da fábrica com cinco seringas de pasta de fluxo KEK NC-559-ASM (10cc cada), com cinco êmbolos e dez pontas dosadoras, para reballing de BGA e retrabalho de PCB e SMD. Ideal para oficinas que usam fluxo todos os dias.",
      "Pack de gros direct usine de cinq seringues de pâte de flux KEK NC-559-ASM (10cc chacune), livré avec cinq pistons et dix embouts de dosage, pour le rebillage BGA et la reprise PCB et SMD. Adapté aux ateliers qui utilisent du flux au quotidien.",
      "KEK NC-559-ASMフラックスペーストのシリンジ5本（各10cc）に、プランジャー5本とディスペンスチップ10個が付いた工場直送の業務用パック。BGAリボールやPCB・SMDのやり直しに。毎日フラックスを使う修理店に最適です。",
      "KEK NC-559-ASM 플럭스 페이스트 주사기 5개(각 10cc)에 플런저 5개와 디스펜싱 팁 10개가 포함된 공장 직송 도매 팩으로, BGA 리볼링과 PCB·SMD 리워크에 사용합니다. 매일 플럭스를 쓰는 수리점에 적합합니다.",
      "Paket grosir langsung dari pabrik berisi lima jarum suntik pasta fluks KEK NC-559-ASM (masing-masing 10cc), dilengkapi lima plunger dan sepuluh tip dispensing, untuk reballing BGA serta rework PCB dan SMD. Cocok untuk bengkel reparasi yang memakai fluks setiap hari.",
      "عبوة جملة مباشرة من المصنع تضم خمس حقن من معجون لحام KEK NC-559-ASM (10cc لكل منها) مع خمسة مكابس وعشرة أطراف توزيع، لإعادة تكوير BGA وإعادة عمل PCB وSMD. مناسبة لورش الإصلاح التي تستخدم المعجون يوميًا.")),
 "kek-nc559-10pcs": (
  row("Pasta de flux KEK NC-559-ASM 10 x 10cc, pack mayorista", "Pasta de fluxo KEK NC-559-ASM 10 x 10cc, pacote atacado", "Pâte de flux KEK NC-559-ASM 10 x 10cc, pack de gros", "KEK NC-559-ASM フラックスペースト 10 x 10cc 業務用パック", "KEK NC-559-ASM 플럭스 페이스트 10 x 10cc 도매 팩", "Pasta Fluks KEK NC-559-ASM 10 x 10cc Paket Grosir", "معجون لحام KEK NC-559-ASM 10 x 10cc عبوة جملة"),
  row("Diez jeringas NC-559-ASM de 10cc con 10 émbolos y 20 puntas dosificadoras.", "Dez seringas NC-559-ASM de 10cc com 10 êmbolos e 20 pontas dosadoras.", "Dix seringues NC-559-ASM de 10cc avec 10 pistons et 20 embouts de dosage.", "10ccのNC-559-ASMシリンジ10本、プランジャー10本とディスペンスチップ20個付き。", "10cc NC-559-ASM 주사기 10개, 플런저 10개와 디스펜싱 팁 20개 포함.", "Sepuluh jarum suntik NC-559-ASM 10cc dengan 10 plunger dan 20 tip dispensing.", "عشر حقن NC-559-ASM سعة 10cc مع 10 مكابس و20 طرف توزيع."),
  row("Pack mayorista directo de fábrica con diez jeringas de pasta de flux KEK NC-559-ASM (10cc cada una), con diez émbolos y veinte puntas dosificadoras, para reballing de BGA y retrabajo de PCB y SMD. El mejor precio por unidad para talleres con mucho trabajo y revendedores.",
      "Pacote atacado direto da fábrica com dez seringas de pasta de fluxo KEK NC-559-ASM (10cc cada), com dez êmbolos e vinte pontas dosadoras, para reballing de BGA e retrabalho de PCB e SMD. O melhor preço por unidade para oficinas movimentadas e revendedores.",
      "Pack de gros direct usine de dix seringues de pâte de flux KEK NC-559-ASM (10cc chacune), livré avec dix pistons et vingt embouts de dosage, pour le rebillage BGA et la reprise PCB et SMD. Le meilleur prix unitaire pour les ateliers chargés et les revendeurs.",
      "KEK NC-559-ASMフラックスペーストのシリンジ10本（各10cc）に、プランジャー10本とディスペンスチップ20個が付いた工場直送の業務用パック。BGAリボールやPCB・SMDのやり直しに。作業量の多い修理店や販売店にとって最も割安な単価です。",
      "KEK NC-559-ASM 플럭스 페이스트 주사기 10개(각 10cc)에 플런저 10개와 디스펜싱 팁 20개가 포함된 공장 직송 도매 팩으로, BGA 리볼링과 PCB·SMD 리워크에 사용합니다. 작업량이 많은 수리점과 리셀러에게 가장 경제적인 단가입니다.",
      "Paket grosir langsung dari pabrik berisi sepuluh jarum suntik pasta fluks KEK NC-559-ASM (masing-masing 10cc), dilengkapi sepuluh plunger dan dua puluh tip dispensing, untuk reballing BGA serta rework PCB dan SMD. Harga per unit terbaik untuk bengkel sibuk dan reseller.",
      "عبوة جملة مباشرة من المصنع تضم عشر حقن من معجون لحام KEK NC-559-ASM (10cc لكل منها) مع عشرة مكابس وعشرين طرف توزيع، لإعادة تكوير BGA وإعادة عمل PCB وSMD. أفضل سعر للوحدة لورش الإصلاح المزدحمة والموزعين.")),
 "kek-flux-100g-jar": (
  row("Bote de pasta de flux de soldadura 100g (NC-559 / NC-558 / RMA-223 / JP808)", "Pote de pasta de fluxo de solda 100g (NC-559 / NC-558 / RMA-223 / JP808)", "Pot de pâte de flux à souder 100 g (NC-559 / NC-558 / RMA-223 / JP808)", "フラックスペースト 100gジャー（NC-559 / NC-558 / RMA-223 / JP808）", "플럭스 페이스트 100g 용기 (NC-559 / NC-558 / RMA-223 / JP808)", "Toples Pasta Fluks Solder 100g (NC-559 / NC-558 / RMA-223 / JP808)", "علبة معجون لحام 100g (NC-559 / NC-558 / RMA-223 / JP808)"),
  row("Bote de flux de 100 g en fórmula NC-559-ASM, NC-558-ASM, RMA-223-TPF o JP808-RA.", "Pote de fluxo de 100 g na fórmula NC-559-ASM, NC-558-ASM, RMA-223-TPF ou JP808-RA.", "Pot de flux de 100 g en formule NC-559-ASM, NC-558-ASM, RMA-223-TPF ou JP808-RA.", "NC-559-ASM・NC-558-ASM・RMA-223-TPF・JP808-RAから選べる100gフラックスジャー。", "NC-559-ASM, NC-558-ASM, RMA-223-TPF, JP808-RA 중 선택하는 100g 플럭스 용기.", "Toples fluks 100g dalam formula NC-559-ASM, NC-558-ASM, RMA-223-TPF atau JP808-RA.", "علبة معجون 100g بتركيبة NC-559-ASM أو NC-558-ASM أو RMA-223-TPF أو JP808-RA."),
  row("Bote de 100 g de pasta de flux de soldadura disponible en cuatro fórmulas (NC-559-ASM, NC-558-ASM, RMA-223-TPF(VU) y JP808-RA) para reparación y retrabajo electrónico de BGA, PCB y SMD. El bote a granel conviene a bancos con mucho trabajo y al retrabajo en producción.",
      "Pote de 100 g de pasta de fluxo de solda disponível em quatro fórmulas (NC-559-ASM, NC-558-ASM, RMA-223-TPF(VU) e JP808-RA) para reparo e retrabalho eletrônico de BGA, PCB e SMD. O pote a granel é ideal para bancadas movimentadas e retrabalho de produção.",
      "Pot de 100 g de pâte de flux à souder proposé en quatre formules (NC-559-ASM, NC-558-ASM, RMA-223-TPF(VU) et JP808-RA) pour la réparation et la reprise électronique BGA, PCB et SMD. Le pot en vrac convient aux ateliers chargés et à la reprise en production.",
      "NC-559-ASM・NC-558-ASM・RMA-223-TPF(VU)・JP808-RAの4処方から選べる100gジャー入りフラックスペースト。BGA・PCB・SMDの電子機器修理ややり直しに。大容量ジャーで、作業量の多い現場や量産時のやり直しに向いています。",
      "NC-559-ASM, NC-558-ASM, RMA-223-TPF(VU), JP808-RA 네 가지 포뮬러로 제공되는 100g 용기 플럭스 페이스트로, BGA·PCB·SMD 전자 수리와 리워크에 사용합니다. 대용량 용기라 작업량이 많은 현장과 생산 리워크에 적합합니다.",
      "Toples 100g pasta fluks solder yang tersedia dalam empat formula (NC-559-ASM, NC-558-ASM, RMA-223-TPF(VU) dan JP808-RA) untuk perbaikan dan rework elektronik BGA, PCB, dan SMD. Toples besar cocok untuk meja kerja yang sibuk dan rework produksi.",
      "علبة 100g من معجون اللحام متوفرة بأربع تركيبات (NC-559-ASM وNC-558-ASM وRMA-223-TPF(VU) وJP808-RA) لإصلاح وإعادة عمل إلكترونيات BGA وPCB وSMD. العلبة الكبيرة مناسبة لطاولات العمل المزدحمة وإعادة العمل في الإنتاج.")),
 "kek-flux-10ml": (
  row("Pasta de flux de soldadura KEK 10mL (multifórmula)", "Pasta de fluxo de solda KEK 10mL (multifórmula)", "Pâte de flux à souder KEK 10 ml (multi-formule)", "KEK 10mL フラックスペースト（マルチ処方）", "KEK 10mL 플럭스 페이스트 (멀티 포뮬러)", "Pasta Fluks Solder KEK 10mL (Multi-Formula)", "معجون لحام KEK 10mL (متعدد التركيبات)"),
  row("Flux KEK de 10 ml en fórmula NC-559, NC-558, RMA-223 o NC-218 para retrabajo de BGA y PCB.", "Fluxo KEK de 10 ml na fórmula NC-559, NC-558, RMA-223 ou NC-218 para retrabalho de BGA e PCB.", "Flux KEK de 10 ml en formule NC-559, NC-558, RMA-223 ou NC-218 pour la reprise BGA et PCB.", "NC-559・NC-558・RMA-223・NC-218から選べる10mlのKEKフラックス。BGA・PCBのやり直しに。", "NC-559, NC-558, RMA-223, NC-218 중 선택하는 10mL KEK 플럭스, BGA·PCB 리워크용.", "Fluks KEK 10mL dalam formula NC-559, NC-558, RMA-223 atau NC-218 untuk rework BGA dan PCB.", "معجون KEK سعة 10 مل بتركيبة NC-559 أو NC-558 أو RMA-223 أو NC-218 لإعادة عمل BGA وPCB."),
  row("Cartucho de pasta de flux KEK de 10 ml, disponible en cuatro fórmulas (NC-559-ASM, NC-558-ASM, RMA-223-ASM y NC-218-ASM) para reballing de BGA y retrabajo de PCB y SMD. Una fórmula por cartucho, en un tamaño compacto para un uso preciso en el banco de trabajo.",
      "Cartucho de pasta de fluxo KEK de 10 ml, disponível em quatro fórmulas (NC-559-ASM, NC-558-ASM, RMA-223-ASM e NC-218-ASM) para reballing de BGA e retrabalho de PCB e SMD. Uma fórmula por cartucho, em tamanho compacto para uso preciso na bancada.",
      "Cartouche de pâte de flux KEK de 10 ml, proposée en quatre formules (NC-559-ASM, NC-558-ASM, RMA-223-ASM et NC-218-ASM) pour le rebillage BGA et la reprise PCB et SMD. Une formule par cartouche, au format compact pour un travail précis à l'établi.",
      "NC-559-ASM・NC-558-ASM・RMA-223-ASM・NC-218-ASMの4処方から選べる10mlのKEKフラックスペーストカートリッジ。BGAリボールやPCB・SMDのやり直しに。1本につき1処方で、日常作業で精密に扱えるコンパクトサイズです。",
      "NC-559-ASM, NC-558-ASM, RMA-223-ASM, NC-218-ASM 네 가지 포뮬러로 제공되는 10mL KEK 플럭스 페이스트 카트리지로, BGA 리볼링과 PCB·SMD 리워크에 사용합니다. 카트리지당 한 가지 포뮬러이며 일상 작업에 정밀하게 쓰기 좋은 소형 사이즈입니다.",
      "Kartrid pasta fluks KEK 10mL, tersedia dalam empat formula (NC-559-ASM, NC-558-ASM, RMA-223-ASM dan NC-218-ASM) untuk reballing BGA serta rework PCB dan SMD. Satu formula per kartrid, ukuran ringkas untuk kerja presisi sehari-hari.",
      "خرطوشة معجون لحام KEK سعة 10 مل، متوفرة بأربع تركيبات (NC-559-ASM وNC-558-ASM وRMA-223-ASM وNC-218-ASM) لإعادة تكوير BGA وإعادة عمل PCB وSMD. تركيبة واحدة لكل خرطوشة، بحجم صغير للعمل الدقيق اليومي.")),
 "kek-nc559-kit": (
  row("Kit de pasta de flux KEK NC-559-ASM (2 x 10mL)", "Kit de pasta de fluxo KEK NC-559-ASM (2 x 10mL)", "Kit de pâte de flux KEK NC-559-ASM (2 x 10 ml)", "KEK NC-559-ASM フラックスペーストキット（2 x 10mL）", "KEK NC-559-ASM 플럭스 페이스트 키트 (2 x 10mL)", "Kit Pasta Fluks KEK NC-559-ASM (2 x 10mL)", "طقم معجون لحام KEK NC-559-ASM (2 x 10mL)"),
  row("Dos cartuchos NC-559-ASM de 10 ml con un émbolo y dos puntas dosificadoras.", "Dois cartuchos NC-559-ASM de 10 ml com um êmbolo e duas pontas dosadoras.", "Deux cartouches NC-559-ASM de 10 ml avec un piston et deux embouts de dosage.", "10mlのNC-559-ASMカートリッジ2本、プランジャー1本とディスペンスチップ2個付き。", "10mL NC-559-ASM 카트리지 2개, 플런저 1개와 디스펜싱 팁 2개 포함.", "Dua kartrid NC-559-ASM 10mL dengan satu plunger dan dua tip dispensing.", "خرطوشتان NC-559-ASM سعة 10 مل مع مكبس واحد وطرفي توزيع."),
  row("Kit de pasta de flux KEK NC-559-ASM con dos cartuchos de 10 ml, un émbolo y dos puntas dosificadoras, para reballing de BGA y retrabajo de PCB. El pack doble deja siempre un repuesto a mano en talleres con mucho trabajo.",
      "Kit de pasta de fluxo KEK NC-559-ASM com dois cartuchos de 10 ml, um êmbolo e duas pontas dosadoras, para reballing de BGA e retrabalho de PCB. O pacote duplo mantém uma reserva à mão em bancadas movimentadas.",
      "Kit de pâte de flux KEK NC-559-ASM avec deux cartouches de 10 ml, un piston et deux embouts de dosage, pour le rebillage BGA et la reprise PCB. Le double pack garde une recharge sous la main dans les ateliers chargés.",
      "10mlカートリッジ2本、プランジャー1本、ディスペンスチップ2個がセットになったKEK NC-559-ASMフラックスペーストキット。BGAリボールやPCBのやり直しに。2本組なので、作業量の多い現場でも予備を常備できます。",
      "10mL 카트리지 2개, 플런저 1개, 디스펜싱 팁 2개로 구성된 KEK NC-559-ASM 플럭스 페이스트 키트로, BGA 리볼링과 PCB 리워크에 사용합니다. 2개 세트라 작업량이 많은 현장에서도 예비분을 확보할 수 있습니다.",
      "Kit pasta fluks KEK NC-559-ASM berisi dua kartrid 10mL, satu plunger dan dua tip dispensing, untuk reballing BGA dan rework PCB. Paket ganda memastikan selalu ada cadangan di meja reparasi yang sibuk.",
      "طقم معجون لحام KEK NC-559-ASM يضم خرطوشتين سعة 10 مل ومكبسًا وطرفي توزيع، لإعادة تكوير BGA وإعادة عمل PCB. تضمن العبوة المزدوجة وجود احتياطي دائم على طاولات الإصلاح المزدحمة.")),
 "kek-nc218-100g": (
  row("Pasta de flux de soldadura KEK NC-218-ASM bote de 100g", "Pasta de fluxo de solda KEK NC-218-ASM pote de 100g", "Pâte de flux à souder KEK NC-218-ASM pot de 100 g", "KEK NC-218-ASM フラックスペースト 100gジャー", "KEK NC-218-ASM 플럭스 페이스트 100g 용기", "Pasta Fluks Solder KEK NC-218-ASM Toples 100g", "معجون لحام KEK NC-218-ASM علبة 100g"),
  row("Bote de flux NC-218-ASM de 100 g para retrabajo de BGA y PCB, eficaz en superficies oxidadas.", "Pote de fluxo NC-218-ASM de 100 g para retrabalho de BGA e PCB, eficaz em superfícies oxidadas.", "Pot de flux NC-218-ASM de 100 g pour la reprise BGA et PCB, efficace sur surfaces oxydées.", "BGA・PCBのやり直し向けNC-218-ASMフラックス100gジャー。酸化面にも効果的。", "BGA·PCB 리워크용 NC-218-ASM 플럭스 100g 용기, 산화된 표면에도 효과적.", "Toples fluks NC-218-ASM 100g untuk rework BGA dan PCB, efektif pada permukaan teroksidasi.", "علبة معجون NC-218-ASM بوزن 100g لإعادة عمل BGA وPCB، فعّالة على الأسطح المؤكسدة."),
  row("Pasta de flux KEK NC-218-ASM en bote de 100 g para retrabajo de BGA y PCB. Su fórmula activa ayuda a que la soldadura moje pads y terminales oxidados; informe de ensayo REACH disponible bajo petición.",
      "Pasta de fluxo KEK NC-218-ASM em pote de 100 g para retrabalho de BGA e PCB. Sua fórmula ativa ajuda a solda a molhar pads e terminais oxidados; relatório de teste REACH disponível mediante solicitação.",
      "Pâte de flux KEK NC-218-ASM en pot de 100 g pour la reprise BGA et PCB. Sa formule active aide la soudure à mouiller les pastilles et pattes oxydées ; rapport d'essai REACH disponible sur demande.",
      "BGA・PCBのやり直し向け、100gジャー入りのKEK NC-218-ASMフラックスペースト。活性処方で酸化したパッドやリードにもはんだがなじみます。REACH試験報告書はご要望に応じて提供可能です。",
      "BGA·PCB 리워크용 100g 용기의 KEK NC-218-ASM 플럭스 페이스트입니다. 활성 포뮬러로 산화된 패드와 리드에도 납이 잘 젖으며, REACH 시험 성적서는 요청 시 제공됩니다.",
      "Pasta fluks KEK NC-218-ASM dalam toples 100g untuk rework BGA dan PCB. Formula aktifnya membantu solder membasahi pad dan kaki komponen yang teroksidasi; laporan uji REACH tersedia atas permintaan.",
      "معجون لحام KEK NC-218-ASM في علبة 100g لإعادة عمل BGA وPCB. تساعد تركيبته النشطة اللحام على ترطيب الوسادات والأطراف المؤكسدة؛ ويتوفر تقرير اختبار REACH عند الطلب.")),
 "dp6040-200g": (
  row("Pasta de soldadura DP6040-T46 Sn60Pb40 bote de 200g", "Pasta de solda DP6040-T46 Sn60Pb40 pote de 200g", "Pâte à souder DP6040-T46 Sn60Pb40 pot de 200 g", "DP6040-T46 Sn60Pb40 ソルダーペースト 200gジャー", "DP6040-T46 Sn60Pb40 솔더 페이스트 200g 용기", "Pasta Solder DP6040-T46 Sn60Pb40 Toples 200g", "معجون لحام DP6040-T46 Sn60Pb40 علبة 200g"),
  row("Pasta estaño-plomo Sn60/Pb40, polvo de malla -400/+635, bote de 200 g para montaje de PCB.", "Pasta estanho-chumbo Sn60/Pb40, pó de malha -400/+635, pote de 200 g para montagem de PCB.", "Pâte étain-plomb Sn60/Pb40, poudre maille -400/+635, pot de 200 g pour l'assemblage PCB.", "Sn60/Pb40 スズ鉛ペースト、-400/+635メッシュ粉末、PCB実装向け200gジャー。", "Sn60/Pb40 주석-납 페이스트, -400/+635 메시 분말, PCB 조립용 200g 용기.", "Pasta timah-timbal Sn60/Pb40, bubuk mesh -400/+635, toples 200g untuk perakitan PCB.", "معجون قصدير-رصاص Sn60/Pb40، مسحوق شبكة -400/+635، علبة 200g لتجميع PCB."),
  row("DP6040-T46 es una pasta de soldadura de estaño-plomo Sn60/Pb40 con polvo de malla -400/+635, en bote de 200 g para montaje y reparación de PCB. Una aleación con plomo que fluye con facilidad a bajas temperaturas de reflujo.",
      "DP6040-T46 é uma pasta de solda estanho-chumbo Sn60/Pb40 com pó de malha -400/+635, em pote de 200 g para montagem e reparo de PCB. Uma liga com chumbo que flui facilmente em baixas temperaturas de refluxo.",
      "DP6040-T46 est une pâte à souder étain-plomb Sn60/Pb40 à poudre maille -400/+635, en pot de 200 g pour l'assemblage et la réparation de PCB. Un alliage au plomb qui s'écoule facilement à basse température de refusion.",
      "DP6040-T46は、-400/+635メッシュ粉末を用いたSn60/Pb40スズ鉛ソルダーペースト。PCBの実装・修理向けの200gジャー入りで、低いリフロー温度でもよく流れる有鉛合金です。",
      "DP6040-T46은 -400/+635 메시 분말을 사용한 Sn60/Pb40 주석-납 솔더 페이스트로, PCB 조립 및 수리용 200g 용기에 담겨 있습니다. 낮은 리플로우 온도에서도 잘 흐르는 유연 합금입니다.",
      "DP6040-T46 adalah pasta solder timah-timbal Sn60/Pb40 dengan bubuk mesh -400/+635, dalam toples 200g untuk perakitan dan perbaikan PCB. Paduan bertimbal yang mudah mengalir pada suhu reflow rendah.",
      "DP6040-T46 معجون لحام قصدير-رصاص Sn60/Pb40 بمسحوق شبكة -400/+635، في علبة 200g لتجميع وإصلاح PCB. سبيكة رصاصية تنساب بسهولة عند درجات إعادة انصهار منخفضة.")),
 "dp0307-500g": (
  row("Pasta de soldadura DP0307-8011 Sn99Ag0.3Cu0.7 bote de 500g", "Pasta de solda DP0307-8011 Sn99Ag0.3Cu0.7 pote de 500g", "Pâte à souder DP0307-8011 Sn99Ag0.3Cu0.7 pot de 500 g", "DP0307-8011 Sn99Ag0.3Cu0.7 ソルダーペースト 500gジャー", "DP0307-8011 Sn99Ag0.3Cu0.7 솔더 페이스트 500g 용기", "Pasta Solder DP0307-8011 Sn99Ag0.3Cu0.7 Toples 500g", "معجون لحام DP0307-8011 Sn99Ag0.3Cu0.7 علبة 500g"),
  row("Pasta SAC0307 sin plomo, bote de 500 g para impresión por estarcido SMT y montaje.", "Pasta SAC0307 sem chumbo, pote de 500 g para impressão por estêncil SMT e montagem.", "Pâte SAC0307 sans plomb, pot de 500 g pour l'impression au pochoir SMT et l'assemblage.", "無鉛SAC0307ペースト、SMTステンシル印刷・実装向け500gジャー。", "무연 SAC0307 페이스트, SMT 스텐실 인쇄·조립용 500g 용기.", "Pasta SAC0307 bebas timbal, toples 500g untuk pencetakan stensil SMT dan perakitan.", "معجون SAC0307 خالٍ من الرصاص، علبة 500g لطباعة استنسل SMT والتجميع."),
  row("DP0307-8011 es un bote de 500 g de pasta de soldadura sin plomo Sn99.0 / Ag0.3 / Cu0.7 (SAC0307) con polvo de malla -400/+635, para impresión por estarcido SMT y montaje electrónico. Una aleación sin plomo de bajo contenido en plata y económica, dimensionada para producción.",
      "DP0307-8011 é um pote de 500 g de pasta de solda sem chumbo Sn99.0 / Ag0.3 / Cu0.7 (SAC0307) com pó de malha -400/+635, para impressão por estêncil SMT e montagem eletrônica. Uma liga sem chumbo de baixo teor de prata e econômica, dimensionada para produção.",
      "DP0307-8011 est un pot de 500 g de pâte à souder sans plomb Sn99.0 / Ag0.3 / Cu0.7 (SAC0307) à poudre maille -400/+635, pour l'impression au pochoir SMT et l'assemblage électronique. Un alliage sans plomb à faible teneur en argent et économique, dimensionné pour la production.",
      "DP0307-8011は、-400/+635メッシュ粉末の無鉛Sn99.0 / Ag0.3 / Cu0.7（SAC0307）ソルダーペースト500gジャー。SMTステンシル印刷や電子機器の実装向けで、低銀・低コストの無鉛合金を量産向け容量で提供します。",
      "DP0307-8011은 -400/+635 메시 분말을 사용한 무연 Sn99.0 / Ag0.3 / Cu0.7(SAC0307) 솔더 페이스트 500g 용기로, SMT 스텐실 인쇄와 전자 조립에 사용합니다. 은 함량이 낮아 경제적인 무연 합금이며 양산용 용량입니다.",
      "DP0307-8011 adalah toples 500g pasta solder bebas timbal Sn99.0 / Ag0.3 / Cu0.7 (SAC0307) dengan bubuk mesh -400/+635, untuk pencetakan stensil SMT dan perakitan elektronik. Paduan bebas timbal rendah perak yang hemat biaya, berukuran untuk produksi.",
      "DP0307-8011 علبة 500g من معجون لحام خالٍ من الرصاص Sn99.0 / Ag0.3 / Cu0.7 (SAC0307) بمسحوق شبكة -400/+635، لطباعة استنسل SMT وتجميع الإلكترونيات. سبيكة خالية من الرصاص منخفضة الفضة واقتصادية بحجم مناسب للإنتاج.")),
 "ink-sfder": (
  row("Tinta de máscara de soldadura UV SFDER 10cc", "Tinta de máscara de solda UV SFDER 10cc", "Encre de vernis épargne UV SFDER 10cc", "SFDER UV硬化ソルダーレジストインク 10cc", "SFDER UV 경화 솔더 마스크 잉크 10cc", "Tinta Solder Mask UV SFDER 10cc", "حبر قناع اللحام بالأشعة فوق البنفسجية SFDER 10cc"),
  row("Máscara de soldadura UV para PCB, 10cc, en azul, verde, rojo, blanco, negro o amarillo.", "Máscara de solda UV para PCB, 10cc, em azul, verde, vermelho, branco, preto ou amarelo.", "Vernis épargne UV pour PCB, 10cc, en bleu, vert, rouge, blanc, noir ou jaune.", "UV硬化型PCBソルダーレジスト、10cc。青・緑・赤・白・黒・黄から選択。", "UV 경화 PCB 솔더 마스크, 10cc, 파랑·초록·빨강·흰색·검정·노랑.", "Solder mask PCB UV, 10cc, warna biru, hijau, merah, putih, hitam atau kuning.", "قناع لحام PCB يتصلب بالأشعة فوق البنفسجية، 10cc، بالأزرق أو الأخضر أو الأحمر أو الأبيض أو الأسود أو الأصفر."),
  row("Tinta de máscara de soldadura de curado UV SFDER en jeringa de 10cc para reparar y proteger pistas y pads de PCB. Se aplica y se cura con luz UV para formar un recubrimiento aislante duro; disponible en azul, verde, rojo, blanco, negro y amarillo.",
      "Tinta de máscara de solda de cura UV SFDER em seringa de 10cc para reparar e proteger trilhas e pads de PCB. Aplique e cure sob luz UV para formar um revestimento isolante rígido; disponível em azul, verde, vermelho, branco, preto e amarelo.",
      "Encre de vernis épargne à polymérisation UV SFDER en seringue de 10cc pour réparer et protéger les pistes et pastilles de PCB. Appliquez-la puis polymérisez sous UV pour former un revêtement isolant dur ; disponible en bleu, vert, rouge, blanc, noir et jaune.",
      "PCBのパターンやパッドの補修・保護に使う、10ccシリンジ入りのSFDER UV硬化ソルダーレジストインク。塗布後にUV光で硬化させると硬い絶縁膜になります。青・緑・赤・白・黒・黄の6色。",
      "PCB 패턴과 패드의 수리·보호용 10cc 주사기형 SFDER UV 경화 솔더 마스크 잉크입니다. 바른 뒤 UV 빛으로 경화하면 단단한 절연 코팅이 형성되며, 파랑·초록·빨강·흰색·검정·노랑이 있습니다.",
      "Tinta solder mask UV SFDER dalam jarum suntik 10cc untuk memperbaiki dan melindungi jalur serta pad PCB. Oleskan lalu keraskan dengan sinar UV untuk membentuk lapisan isolasi yang keras; tersedia biru, hijau, merah, putih, hitam dan kuning.",
      "حبر قناع لحام SFDER يتصلب بالأشعة فوق البنفسجية في حقنة 10cc لإصلاح وحماية مسارات ووسادات PCB. يُطبَّق ثم يُصلَّب بالأشعة فوق البنفسجية ليكوّن طبقة عازلة صلبة؛ متوفر بالأزرق والأخضر والأحمر والأبيض والأسود والأصفر.")),
 "ink-bst-uvh900": (
  row("Tinta de máscara de soldadura UV BEST BST-UVH900 10cc", "Tinta de máscara de solda UV BEST BST-UVH900 10cc", "Encre de vernis épargne UV BEST BST-UVH900 10cc", "BEST BST-UVH900 UVソルダーレジストインク 10cc", "BEST BST-UVH900 UV 솔더 마스크 잉크 10cc", "Tinta Solder Mask UV BEST BST-UVH900 10cc", "حبر قناع اللحام UV من BEST BST-UVH900 10cc"),
  row("Máscara de soldadura UV para PCB, 10cc, en amarillo, negro, azul o rojo.", "Máscara de solda UV para PCB, 10cc, em amarelo, preto, azul ou vermelho.", "Vernis épargne UV pour PCB, 10cc, en jaune, noir, bleu ou rouge.", "UV硬化型PCBソルダーレジスト、10cc。黄・黒・青・赤から選択。", "UV 경화 PCB 솔더 마스크, 10cc, 노랑·검정·파랑·빨강.", "Solder mask PCB UV, 10cc, warna kuning, hitam, biru atau merah.", "قناع لحام PCB يتصلب بالأشعة فوق البنفسجية، 10cc، بالأصفر أو الأسود أو الأزرق أو الأحمر."),
  row("Tinta de máscara de soldadura de curado UV BEST BST-UVH900 en jeringa de 10cc para reparar la máscara de soldadura de PCB. Se cura con luz UV formando una capa aislante duradera que protege las pistas expuestas; disponible en amarillo, negro, azul y rojo.",
      "Tinta de máscara de solda de cura UV BEST BST-UVH900 em seringa de 10cc para reparo da máscara de solda de PCB. Cura sob luz UV formando uma camada isolante durável que protege as trilhas expostas; disponível em amarelo, preto, azul e vermelho.",
      "Encre de vernis épargne à polymérisation UV BEST BST-UVH900 en seringue de 10cc pour réparer le vernis épargne des PCB. Elle polymérise sous UV en une couche isolante durable qui protège les pistes exposées ; disponible en jaune, noir, bleu et rouge.",
      "PCBのソルダーレジスト補修用、10ccシリンジ入りのBEST BST-UVH900 UV硬化インク。UV光で硬化して耐久性のある絶縁層となり、露出したパターンを保護します。黄・黒・青・赤の4色。",
      "PCB 솔더 마스크 수리용 10cc 주사기형 BEST BST-UVH900 UV 경화 잉크입니다. UV 빛으로 경화되어 노출된 패턴을 보호하는 내구성 있는 절연층을 만들며, 노랑·검정·파랑·빨강이 있습니다.",
      "Tinta solder mask UV BEST BST-UVH900 dalam jarum suntik 10cc untuk perbaikan solder mask PCB. Mengeras di bawah sinar UV menjadi lapisan isolasi tahan lama yang melindungi jalur terbuka; tersedia kuning, hitam, biru dan merah.",
      "حبر قناع لحام BEST BST-UVH900 يتصلب بالأشعة فوق البنفسجية في حقنة 10cc لإصلاح قناع اللحام في PCB. يتصلب بالأشعة فوق البنفسجية ليكوّن طبقة عازلة متينة تحمي المسارات المكشوفة؛ متوفر بالأصفر والأسود والأزرق والأحمر.")),
 "ink-relife-uvh901g": (
  row("Tinta de máscara de soldadura UV RELIFE RL-UVH901G 10cc (verde)", "Tinta de máscara de solda UV RELIFE RL-UVH901G 10cc (verde)", "Encre de vernis épargne UV RELIFE RL-UVH901G 10cc (vert)", "RELIFE RL-UVH901G UVソルダーレジストインク 10cc（グリーン）", "RELIFE RL-UVH901G UV 솔더 마스크 잉크 10cc (그린)", "Tinta Solder Mask UV RELIFE RL-UVH901G 10cc (Hijau)", "حبر قناع اللحام UV من RELIFE RL-UVH901G 10cc (أخضر)"),
  row("Máscara de soldadura UV verde para PCB, frasco de 10cc, para reparación y protección.", "Máscara de solda UV verde para PCB, frasco de 10cc, para reparo e proteção.", "Vernis épargne UV vert pour PCB, flacon de 10cc, pour la réparation et la protection.", "緑色のUV硬化型PCBソルダーレジスト、10ccボトル。修理と保護に。", "녹색 UV 경화 PCB 솔더 마스크, 10cc 병, 수리 및 보호용.", "Solder mask PCB UV hijau, botol 10cc, untuk perbaikan dan perlindungan.", "قناع لحام PCB أخضر يتصلب بالأشعة فوق البنفسجية، زجاجة 10cc، للإصلاح والحماية."),
  row("Tinta de máscara de soldadura verde de curado UV RELIFE RL-UVH901G en frasco de 10cc para reparación y recubrimiento protector de PCB. Devuelve el acabado verde habitual sobre las pistas reparadas y cura rápidamente con luz UV.",
      "Tinta de máscara de solda verde de cura UV RELIFE RL-UVH901G em frasco de 10cc para reparo e revestimento protetor de PCB. Restaura o acabamento verde familiar sobre as trilhas reparadas e cura rapidamente sob luz UV.",
      "Encre de vernis épargne verte à polymérisation UV RELIFE RL-UVH901G en flacon de 10cc pour la réparation et le revêtement protecteur des PCB. Elle restaure la finition verte habituelle sur les pistes réparées et polymérise rapidement sous UV.",
      "PCBの修理と保護コーティング用、10ccボトル入りのRELIFE RL-UVH901G緑色UV硬化ソルダーレジストインク。補修したパターンを見慣れた緑のレジスト仕上げに戻し、UV光ですばやく硬化します。",
      "PCB 수리와 보호 코팅용 10cc 병에 담긴 RELIFE RL-UVH901G 녹색 UV 경화 솔더 마스크 잉크입니다. 수리한 패턴 위에 익숙한 녹색 마스크 마감을 되살리며 UV 빛으로 빠르게 경화됩니다.",
      "Tinta solder mask UV hijau RELIFE RL-UVH901G dalam botol 10cc untuk perbaikan dan lapisan pelindung PCB. Mengembalikan lapisan mask hijau yang familier pada jalur yang diperbaiki dan cepat mengeras di bawah sinar UV.",
      "حبر قناع لحام أخضر RELIFE RL-UVH901G يتصلب بالأشعة فوق البنفسجية في زجاجة 10cc لإصلاح PCB وطلائها الواقي. يعيد اللمسة الخضراء المعتادة فوق المسارات المُصلحة ويتصلب بسرعة بالأشعة فوق البنفسجية.")),
 "solderball-25000": (
  row("Bolas de soldadura BGA sin plomo SAC305, 25.000 uds (11 tamaños)", "Esferas de solda BGA sem chumbo SAC305, 25.000 unid. (11 tamanhos)", "Billes de soudure BGA sans plomb SAC305, 25 000 pcs (11 tailles)", "SAC305 無鉛BGAはんだボール 25,000個（11サイズ）", "SAC305 무연 BGA 솔더 볼 25,000개 (11가지 크기)", "Bola Solder BGA Bebas Timbal SAC305 25.000 pcs (11 Ukuran)", "كرات لحام BGA خالية من الرصاص SAC305، 25,000 قطعة (11 مقاسًا)"),
  row("Bolas de reballing Sn96.5Ag3Cu0.5, 0,2-0,76 mm, 25.000 uds en 11 tamaños.", "Esferas de reballing Sn96.5Ag3Cu0.5, 0,2-0,76 mm, 25.000 unid. em 11 tamanhos.", "Billes de rebillage Sn96.5Ag3Cu0.5, 0,2-0,76 mm, 25 000 pcs en 11 tailles.", "Sn96.5Ag3Cu0.5 リボール用ボール、0.2-0.76mm、11サイズ計25,000個。", "Sn96.5Ag3Cu0.5 리볼링 볼, 0.2-0.76mm, 11가지 크기 25,000개.", "Bola reballing Sn96.5Ag3Cu0.5, 0,2-0,76mm, 25.000 pcs dalam 11 ukuran.", "كرات إعادة تكوير Sn96.5Ag3Cu0.5، 0.2-0.76 مم، 25,000 قطعة بـ11 مقاسًا."),
  row("Bolas de soldadura BGA sin plomo SAC305 (Sn96.5 / Ag3.0 / Cu0.5) suministradas en 25.000 unidades de 11 tamaños, de 0,2 a 0,76 mm, para reballing de chips y retrabajo de PCB. Una gama completa de tamaños para talleres de reparación.",
      "Esferas de solda BGA sem chumbo SAC305 (Sn96.5 / Ag3.0 / Cu0.5) fornecidas em 25.000 unidades de 11 tamanhos, de 0,2 a 0,76 mm, para reballing de chips e retrabalho de PCB. Uma linha completa de tamanhos para oficinas de reparo.",
      "Billes de soudure BGA sans plomb SAC305 (Sn96.5 / Ag3.0 / Cu0.5) fournies par 25 000 pièces en 11 tailles de 0,2 à 0,76 mm, pour le rebillage de puces et la reprise PCB. Une gamme complète de tailles pour les ateliers de réparation.",
      "無鉛SAC305（Sn96.5 / Ag3.0 / Cu0.5）BGAはんだボール。0.2〜0.76mmの11サイズで計25,000個入り、チップのリボールやPCBのやり直しに。修理店向けに全サイズを揃えたセットです。",
      "무연 SAC305(Sn96.5 / Ag3.0 / Cu0.5) BGA 솔더 볼로, 0.2~0.76mm 11가지 크기로 총 25,000개가 제공되어 칩 리볼링과 PCB 리워크에 사용합니다. 수리점을 위한 전 사이즈 구성입니다.",
      "Bola solder BGA bebas timbal SAC305 (Sn96.5 / Ag3.0 / Cu0.5) berisi 25.000 butir dalam 11 ukuran dari 0,2 hingga 0,76 mm, untuk reballing chip dan rework PCB. Rangkaian ukuran lengkap untuk bengkel reparasi.",
      "كرات لحام BGA خالية من الرصاص SAC305 (Sn96.5 / Ag3.0 / Cu0.5) تُورَّد بـ25,000 قطعة في 11 مقاسًا من 0.2 إلى 0.76 مم، لإعادة تكوير الرقاقات وإعادة عمل PCB. تشكيلة مقاسات كاملة لورش الإصلاح.")),
 "stripper-bst318": (
  row("Pelacables y cortador autoajustable BST-318 (0,5-6 mm²)", "Descascador e cortador de fios autoajustável BST-318 (0,5-6 mm²)", "Pince à dénuder et coupe-fil autoréglable BST-318 (0,5-6 mm²)", "BST-318 自動調整ワイヤーストリッパー＆カッター（0.5-6mm²）", "BST-318 자동 조절 와이어 스트리퍼 및 커터 (0.5-6mm²)", "Pengupas dan Pemotong Kabel Otomatis BST-318 (0,5-6mm²)", "قشّارة وقاطعة أسلاك ذاتية الضبط BST-318 (0.5-6 مم²)"),
  row("Pelacables autoajustable para cable de 0,5-6 mm², con cortador integrado.", "Alicate descascador autoajustável para cabo de 0,5-6 mm², com cortador integrado.", "Pince à dénuder autoréglable pour câble de 0,5-6 mm², avec coupe-fil intégré.", "0.5-6mm²ケーブル対応の自動調整ストリッパー、カッター内蔵。", "0.5-6mm² 케이블용 자동 조절 스트리퍼, 커터 내장.", "Tang pengupas otomatis untuk kabel 0,5-6mm², dengan pemotong terpadu.", "زرادية تقشير ذاتية الضبط لكابلات 0.5-6 مم² مع قاطعة مدمجة."),
  row("Los pelacables autoajustables BST-318 pelan cable de 0,5-6 mm² de un solo apretón e incluyen un cortador integrado, para cableado eléctrico y electrónico. La mordaza ajustable sujeta con firmeza sin dañar el conductor.",
      "O alicate descascador autoajustável BST-318 descasca cabos de 0,5-6 mm² com um só aperto e inclui cortador integrado, para fiação elétrica e eletrônica. A mandíbula ajustável prende firme sem danificar o condutor.",
      "La pince à dénuder autoréglable BST-318 dénude les câbles de 0,5-6 mm² d'une seule pression et intègre un coupe-fil, pour le câblage électrique et électronique. La mâchoire réglable serre fermement sans entailler le conducteur.",
      "BST-318は、0.5〜6mm²のケーブルをひと握りで剥けるカッター内蔵の自動調整ワイヤーストリッパー。電気・電子配線に。調整式ジョーが導体を傷つけずしっかりつかみます。",
      "BST-318 자동 조절 와이어 스트리퍼는 0.5~6mm² 케이블을 한 번에 벗기며 커터가 내장되어 전기·전자 배선 작업에 적합합니다. 조절식 조가 도체를 손상시키지 않고 단단히 잡아 줍니다.",
      "Tang pengupas kabel otomatis BST-318 mengupas kabel 0,5-6 mm² dalam sekali tekan dan dilengkapi pemotong terpadu, untuk pengkabelan listrik dan elektronik. Rahang yang dapat diatur mencengkeram kuat tanpa melukai konduktor.",
      "تقشر زرادية BST-318 ذاتية الضبط كابلات 0.5-6 مم² بضغطة واحدة وتضم قاطعة مدمجة، لأعمال التمديدات الكهربائية والإلكترونية. يمسك الفك القابل للضبط بإحكام دون خدش الموصل.")),
 "stripper-bst1042": (
  row("Pelacables con resorte BEST BST-1042", "Descascador de fios com mola BEST BST-1042", "Pince à dénuder à ressort BEST BST-1042", "BEST BST-1042 スプリング式ワイヤーストリッパー", "BEST BST-1042 스프링식 와이어 스트리퍼", "Pengupas Kabel Pegas BEST BST-1042", "قشّارة أسلاك بنابض BEST BST-1042"),
  row("Pelacables manual con resorte para reparación electrónica y cableado DIY.", "Alicate descascador manual com mola para reparo eletrônico e fiação DIY.", "Pince à dénuder manuelle à ressort pour la réparation électronique et le câblage DIY.", "電子機器修理やDIY配線向けのスプリング式手動ワイヤーストリッパー。", "전자 수리 및 DIY 배선용 스프링식 수동 와이어 스트리퍼.", "Tang pengupas kabel manual berpegas untuk perbaikan elektronik dan kabel DIY.", "زرادية تقشير أسلاك يدوية بنابض لإصلاح الإلكترونيات والتمديدات اليدوية."),
  row("Pelacables con resorte BEST BST-1042 para reparación electrónica y cableado DIY. El retorno por resorte agiliza el trabajo repetitivo y las muescas de precisión retiran el aislante limpiamente.",
      "Alicate descascador com mola BEST BST-1042 para reparo eletrônico e fiação DIY. O retorno por mola agiliza o trabalho repetitivo e os entalhes de precisão removem o isolamento de forma limpa.",
      "Pince à dénuder à ressort BEST BST-1042 pour la réparation électronique et le câblage DIY. Le retour par ressort accélère les tâches répétitives et les encoches de précision retirent l'isolant proprement.",
      "電子機器修理やDIY配線向けのBEST BST-1042スプリング式ワイヤーストリッパー。スプリングの戻りで繰り返し作業がはかどり、精密な刃溝で被覆をきれいに剥けます。",
      "전자 수리 및 DIY 배선용 BEST BST-1042 스프링식 와이어 스트리퍼입니다. 스프링 복귀로 반복 작업이 빨라지고, 정밀한 홈이 피복을 깔끔하게 벗겨 줍니다.",
      "Tang pengupas kabel berpegas BEST BST-1042 untuk perbaikan elektronik dan pengkabelan DIY. Pegas pembalik mempercepat pekerjaan berulang, dan takik presisi mengupas isolasi dengan bersih.",
      "زرادية تقشير أسلاك بنابض BEST BST-1042 لإصلاح الإلكترونيات والتمديدات اليدوية. يسرّع ارتداد النابض العمل المتكرر، وتزيل الحزوز الدقيقة العازل بنظافة.")),
 "cutter-red": (
  row("Mini alicates de corte diagonal BEST (mango rojo)", "Mini alicate de corte diagonal BEST (cabo vermelho)", "Mini pince coupante diagonale BEST (manche rouge)", "BEST ミニニッパー（赤ハンドル）", "BEST 미니 니퍼 (빨간 손잡이)", "Tang Potong Diagonal Mini BEST (Gagang Merah)", "زرادية قطع قطرية صغيرة BEST (مقبض أحمر)"),
  row("Cortador al ras compacto con resorte y empuñaduras rojas texturizadas para reparación electrónica.", "Cortador rente compacto com mola e empunhaduras vermelhas texturizadas para reparo eletrônico.", "Pince coupante compacte à ressort avec poignées rouges texturées pour la réparation électronique.", "滑りにくい赤グリップのコンパクトなスプリング式ニッパー。電子機器修理に。", "질감 있는 빨간 그립의 소형 스프링식 니퍼, 전자 수리용.", "Pemotong rata ringkas berpegas dengan pegangan merah bertekstur untuk perbaikan elektronik.", "قاطعة مسطحة صغيرة بنابض ومقابض حمراء محكمة لإصلاح الإلكترونيات."),
  row("Mini alicates de corte diagonal BEST con diseño de resorte y empuñaduras rojas texturizadas, para recortar terminales de componentes y cable fino en reparación electrónica y DIY. La mordaza compacta llega a placas muy pobladas. No aislados: desconecte la alimentación antes de usar.",
      "Mini alicate de corte diagonal BEST com mola e empunhaduras vermelhas texturizadas, para aparar terminais de componentes e fios finos em reparo eletrônico e DIY. A mandíbula compacta alcança placas congestionadas. Não isolado: desligue a energia antes de usar.",
      "Mini pince coupante diagonale BEST à ressort et poignées rouges texturées, pour couper les pattes de composants et les fils fins en réparation électronique et DIY. La mâchoire compacte atteint les cartes encombrées. Non isolée : coupez l'alimentation avant usage.",
      "スプリング式で滑りにくい赤グリップのBEST ミニニッパー。電子機器修理やDIYで部品のリードや細線のカットに。コンパクトな刃先で部品の密集した基板にも届きます。絶縁仕様ではないため、使用前に電源を切ってください。",
      "스프링식 구조와 미끄럼 방지 빨간 그립을 갖춘 BEST 미니 니퍼로, 전자 수리와 DIY 작업에서 부품 리드와 가는 전선을 자르는 데 사용합니다. 소형 날이 부품이 밀집된 기판에도 닿습니다. 비절연 공구이므로 사용 전 전원을 차단하세요.",
      "Tang potong diagonal mini BEST dengan desain berpegas dan pegangan merah bertekstur, untuk memotong kaki komponen dan kawat halus dalam perbaikan elektronik dan DIY. Rahang ringkas menjangkau papan yang padat. Tidak berisolasi: putuskan daya sebelum digunakan.",
      "زرادية قطع قطرية صغيرة BEST بتصميم نابضي ومقابض حمراء محكمة، لقص أطراف المكونات والأسلاك الرفيعة في إصلاح الإلكترونيات والأعمال اليدوية. يصل الفك الصغير إلى اللوحات المزدحمة. غير معزولة: افصل الطاقة قبل الاستخدام.")),
 "cutter-bst107f1": (
  row("Mini cortador para electrónica BEST BST-107F1 (mango azul)", "Mini cortador para eletrônica BEST BST-107F1 (cabo azul)", "Mini pince coupante électronique BEST BST-107F1 (manche bleu)", "BEST BST-107F1 ミニ精密ニッパー（青ハンドル）", "BEST BST-107F1 미니 전자 니퍼 (파란 손잡이)", "Pemotong Elektronik Mini BEST BST-107F1 (Gagang Biru)", "قاطعة إلكترونيات صغيرة BEST BST-107F1 (مقبض أزرق)"),
  row("Mini alicates de corte con mangos azules para reparación electrónica y DIY.", "Mini alicate de corte com cabos azuis para reparo eletrônico e DIY.", "Mini pince coupante à poignées bleues pour la réparation électronique et le DIY.", "青いグリップのミニニッパー。電子機器修理やDIYに。", "파란 손잡이 미니 니퍼, 전자 수리 및 DIY용.", "Tang potong kawat mini dengan gagang biru untuk perbaikan elektronik dan DIY.", "زرادية قطع أسلاك صغيرة بمقابض زرقاء لإصلاح الإلكترونيات والأعمال اليدوية."),
  row("Mini cortador para electrónica BEST BST-107F1 con mangos azules, para cortar limpiamente terminales de componentes y cable fino en reparación electrónica y proyectos DIY. Ligero para un trabajo preciso en el banco.",
      "Mini cortador para eletrônica BEST BST-107F1 com cabos azuis, para cortar com precisão terminais de componentes e fios finos em reparo eletrônico e projetos DIY. Leve para trabalho preciso na bancada.",
      "Mini pince coupante électronique BEST BST-107F1 à poignées bleues, pour couper net les pattes de composants et les fils fins en réparation électronique et projets DIY. Légère pour un travail précis à l'établi.",
      "青いグリップのBEST BST-107F1ミニ精密ニッパー。電子機器修理やDIYで部品のリードや細線をきれいにカットできます。軽量で精密な作業に向いています。",
      "파란 손잡이의 BEST BST-107F1 미니 전자 니퍼로, 전자 수리와 DIY 프로젝트에서 부품 리드와 가는 전선을 깔끔하게 자릅니다. 가벼워 정밀한 작업에 적합합니다.",
      "Pemotong elektronik mini BEST BST-107F1 dengan gagang biru, untuk memotong rapi kaki komponen dan kawat tipis dalam perbaikan elektronik dan proyek DIY. Ringan untuk kerja presisi di meja.",
      "قاطعة إلكترونيات صغيرة BEST BST-107F1 بمقابض زرقاء، لقص أطراف المكونات والأسلاك الرفيعة بنظافة في إصلاح الإلكترونيات والمشاريع اليدوية. خفيفة الوزن للعمل الدقيق.")),
 "blower-bst1888": (
  row("Soplador de aire de goma BEST BST-1888", "Soprador de ar de borracha BEST BST-1888", "Poire soufflante en caoutchouc BEST BST-1888", "BEST BST-1888 ブロアー（エアダスター）", "BEST BST-1888 고무 에어 블로워", "Peniup Debu Karet BEST BST-1888", "منفاخ غبار مطاطي BEST BST-1888"),
  row("Soplador manual de presión con boquilla metálica para limpiar PCB y piezas.", "Soprador manual de apertar com bico metálico para limpar PCBs e peças.", "Poire soufflante manuelle avec buse métallique pour nettoyer PCB et composants.", "金属ノズル付き手動ブロアー。PCBや部品の清掃に。", "금속 노즐이 달린 수동 에어 블로워, PCB·부품 청소용.", "Peniup udara manual dengan nozel logam untuk membersihkan PCB dan komponen.", "منفاخ هواء يدوي بفوهة معدنية لتنظيف لوحات PCB والقطع."),
  row("Soplador de aire de goma BEST BST-1888 con boquilla metálica, para eliminar polvo y residuos de PCB, conectores y componentes durante la reparación electrónica. Funciona a presión, sin productos químicos ni electricidad.",
      "Soprador de ar de borracha BEST BST-1888 com bico metálico, para remover poeira e resíduos de PCBs, conectores e componentes durante o reparo eletrônico. Funciona apertando, sem produtos químicos nem energia.",
      "Poire soufflante en caoutchouc BEST BST-1888 à buse métallique, pour chasser poussière et débris des PCB, connecteurs et composants lors de la réparation électronique. Actionnée à la main, sans produit chimique ni alimentation.",
      "金属ノズル付きのBEST BST-1888ゴム製ブロアー。電子機器修理の際にPCBやコネクター、部品のほこりやごみを吹き飛ばします。握るだけで使え、薬剤も電源も不要です。",
      "금속 노즐이 달린 BEST BST-1888 고무 에어 블로워로, 전자 수리 중 PCB·커넥터·부품의 먼지와 이물질을 불어 냅니다. 손으로 눌러 쓰며 화학약품이나 전원이 필요 없습니다.",
      "Peniup debu karet BEST BST-1888 dengan nozel logam, untuk meniup debu dan kotoran dari PCB, konektor dan komponen saat perbaikan elektronik. Cukup ditekan, tanpa bahan kimia atau listrik.",
      "منفاخ غبار مطاطي BEST BST-1888 بفوهة معدنية، لإزالة الغبار والشوائب عن لوحات PCB والموصلات والمكونات أثناء إصلاح الإلكترونيات. يعمل بالضغط اليدوي دون مواد كيميائية أو كهرباء.")),
 "caliper-150mm": (
  row("Calibre digital de acero inoxidable 150mm", "Paquímetro digital de aço inoxidável 150mm", "Pied à coulisse numérique inox 150 mm", "ステンレス製デジタルノギス 150mm", "스테인리스 디지털 캘리퍼 150mm", "Jangka Sorong Digital Stainless Steel 150mm", "قدمة رقمية من الفولاذ المقاوم للصدأ 150 مم"),
  row("Calibre digital de acero inoxidable de 150 mm con pantalla LCD y estuche protector.", "Paquímetro digital de aço inoxidável de 150 mm com visor LCD e estojo protetor.", "Pied à coulisse numérique inox de 150 mm avec écran LCD et étui de protection.", "LCD表示・保護ケース付きのステンレス製150mmデジタルノギス。", "LCD 표시와 보호 케이스가 포함된 150mm 스테인리스 디지털 캘리퍼.", "Jangka sorong digital stainless steel 150mm dengan layar LCD dan kotak pelindung.", "قدمة رقمية من الفولاذ المقاوم للصدأ 150 مم بشاشة LCD وحقيبة واقية."),
  row("Calibre digital de acero inoxidable de 150 mm (6 pulgadas) con pantalla LCD, para medir dimensiones exteriores, interiores y de profundidad en uso industrial y de taller. Se entrega con estuche protector.",
      "Paquímetro digital de aço inoxidável de 150 mm (6 polegadas) com visor LCD, para medir dimensões externas, internas e de profundidade em uso industrial e de oficina. Acompanha estojo protetor.",
      "Pied à coulisse numérique inox de 150 mm (6 pouces) à écran LCD, pour mesurer les dimensions extérieures, intérieures et de profondeur en usage industriel et en atelier. Livré avec un étui de protection.",
      "LCD表示付き、150mm（6インチ）のステンレス製デジタルノギス。外径・内径・深さを測定でき、工場や作業場での使用に適しています。保護ケース付き。",
      "LCD 표시가 있는 150mm(6인치) 스테인리스 디지털 캘리퍼로, 산업 현장과 작업장에서 외경·내경·깊이를 측정합니다. 보호 케이스가 함께 제공됩니다.",
      "Jangka sorong digital stainless steel 150 mm (6 inci) dengan layar LCD, untuk mengukur dimensi luar, dalam dan kedalaman di industri dan bengkel. Dilengkapi kotak pelindung.",
      "قدمة رقمية من الفولاذ المقاوم للصدأ 150 مم (6 بوصات) بشاشة LCD، لقياس الأبعاد الخارجية والداخلية والعمق في الاستخدام الصناعي والورش. تأتي مع حقيبة واقية.")),
"ink-mechanic-10cc": (
  row("Tinta de máscara de soldadura UV MECHANIC UVH900 10cc", "Tinta de máscara de solda UV MECHANIC UVH900 10cc", "Encre de vernis épargne UV MECHANIC UVH900 10cc", "MECHANIC UVH900 UV硬化ソルダーレジストインク 10cc", "MECHANIC UVH900 UV 경화 솔더 마스크 잉크 10cc", "Tinta Solder Mask UV MECHANIC UVH900 10cc", "حبر قناع لحام MECHANIC UVH900 يتصلب بالأشعة فوق البنفسجية 10cc"),
  row("Máscara de soldadura UV para PCB, 10cc, en rojo, verde, amarillo, negro, azul o blanco.", "Máscara de solda UV para PCB, 10cc, em vermelho, verde, amarelo, preto, azul ou branco.", "Vernis épargne UV pour PCB, 10cc, en rouge, vert, jaune, noir, bleu ou blanc.", "UV硬化型PCBソルダーレジスト、10cc。赤・緑・黄・黒・青・白から選べます。", "UV 경화 PCB 솔더 마스크, 10cc, 빨강·초록·노랑·검정·파랑·흰색.", "Solder mask PCB curing UV, 10cc, warna merah, hijau, kuning, hitam, biru atau putih.", "قناع لحام PCB يتصلب بالأشعة فوق البنفسجية، 10cc، بالأحمر أو الأخضر أو الأصفر أو الأسود أو الأزرق أو الأبيض."),
  row("Tinta de máscara de soldadura de curado UV MECHANIC UVH900 en cartucho de 10cc para la reparación localizada de la máscara de soldadura de PCB. Cura con luz UV formando una capa aislante dura sobre pistas y pads reparados. Seis colores, se venden por separado; émbolo, aguja y lámpara UV no incluidos.",
      "Tinta de máscara de solda de cura UV MECHANIC UVH900 em cartucho de 10cc para reparo localizado da máscara de solda de PCB. Cura sob luz UV formando uma camada isolante rígida sobre trilhas e pads reparados. Seis cores, vendidas separadamente; êmbolo, agulha e lâmpada UV não incluídos.",
      "Encre de vernis épargne à polymérisation UV MECHANIC UVH900 en cartouche de 10cc pour la réparation localisée du vernis épargne des PCB. Elle polymérise sous UV en une couche isolante dure sur les pistes et pastilles réparées. Six couleurs, vendues à l'unité ; piston, aiguille et lampe UV non inclus.",
      "PCBのソルダーレジストを部分補修するための、10ccカートリッジ入りMECHANIC UVH900 UV硬化ソルダーレジストインク。UV光で硬化し、補修したパターンやパッドの上に硬い絶縁層を形成します。全6色・各色単品販売。プランジャー、ニードル、UVランプは付属しません。",
      "PCB 솔더 마스크 부분 수리용 10cc 카트리지 MECHANIC UVH900 UV 경화 솔더 마스크 잉크입니다. UV 빛으로 경화되어 수리한 패턴과 패드 위에 단단한 절연층을 형성합니다. 6가지 색상, 개별 판매이며 플런저, 니들, UV 램프는 포함되지 않습니다.",
      "Tinta solder mask curing UV MECHANIC UVH900 dalam kartrid 10cc untuk perbaikan lokal solder mask PCB. Mengeras di bawah sinar UV menjadi lapisan isolasi keras di atas jalur dan pad yang diperbaiki. Enam warna, dijual satuan; plunger, jarum dan lampu UV tidak termasuk.",
      "حبر قناع لحام MECHANIC UVH900 يتصلب بالأشعة فوق البنفسجية في خرطوشة 10cc لإصلاح قناع اللحام موضعيًا في لوحات PCB. يتصلب تحت الأشعة فوق البنفسجية مكوّنًا طبقة عازلة صلبة فوق المسارات والوسائد المُصلحة. ستة ألوان تُباع منفردة؛ لا يشمل المكبس والإبرة ومصباح الأشعة فوق البنفسجية.")),
"tip-refresher-bst5g": (
  row("Reactivador de puntas de soldador BEST BST-5G", "Revitalizador de pontas de ferro de solda BEST BST-5G", "Régénérateur de pannes de fer à souder BEST BST-5G", "BEST BST-5G はんだごてチップリフレッシャー", "BEST BST-5G 인두 팁 리프레셔", "Pembersih Mata Solder BEST BST-5G", "مُجدِّد رؤوس الكاوية BEST BST-5G"),
  row("Compuesto reactivador que elimina el óxido de las puntas de soldador, en un bote compacto.", "Composto revitalizador que remove a oxidação das pontas de ferro de solda, em pote compacto.", "Pâte régénérante qui élimine l'oxydation des pannes de fer à souder, en pot compact.", "はんだごてチップの酸化膜を除去するチップリフレッシャー。コンパクトなジャー入り。", "인두 팁의 산화막을 제거하는 팁 리프레셔 컴파운드, 소형 용기 포장.", "Senyawa pembersih yang menghilangkan oksida dari mata solder, dalam wadah ringkas.", "مركّب لتجديد رؤوس الكاوية يزيل الأكسدة، في علبة صغيرة."),
  row("Compuesto reactivador BEST BST-5G para eliminar el óxido de las puntas de soldador y prepararlas para volver a estañarlas. Caliente la punta a 300-360 °C, sumérjala brevemente en el compuesto, límpiela con lana de latón o una esponja y vuelva a estañarla con soldadura. Se presenta en un bote compacto de unos 35 × 27 mm.",
      "Composto revitalizador BEST BST-5G para remover a oxidação das pontas de ferro de solda e prepará-las para nova estanhagem. Aqueça a ponta a 300-360 °C, mergulhe-a rapidamente no composto, limpe-a na lã de latão ou esponja e estanhe novamente com solda. Fornecido em pote compacto de cerca de 35 × 27 mm.",
      "Pâte régénérante BEST BST-5G pour éliminer l'oxydation des pannes de fer à souder et les préparer à un nouvel étamage. Chauffez la panne à 300-360 °C, trempez-la brièvement dans la pâte, essuyez-la sur de la laine de laiton ou une éponge, puis réétamez-la. Livrée en pot compact d'environ 35 × 27 mm.",
      "はんだごてチップの酸化膜を除去し、再はんだメッキの準備をするBEST BST-5Gチップリフレッシャー。チップを300〜360°Cに加熱し、リフレッシャーに軽く浸してから真鍮ワイヤーやスポンジで拭き取り、はんだで再メッキします。約35×27mmのコンパクトなジャー入り。",
      "인두 팁의 산화막을 제거하고 다시 납도금할 수 있도록 준비하는 BEST BST-5G 팁 리프레셔 컴파운드입니다. 팁을 300~360°C로 가열한 뒤 컴파운드에 잠깐 담그고, 황동 수세미나 스펀지로 닦은 다음 납으로 다시 도금하세요. 약 35 × 27 mm 소형 용기에 담겨 있습니다.",
      "Senyawa pembersih BEST BST-5G untuk menghilangkan oksida dari mata solder dan menyiapkannya untuk dilapisi timah kembali. Panaskan mata solder hingga 300-360°C, celupkan sebentar ke senyawa, usap pada wol kuningan atau spons, lalu lapisi kembali dengan timah. Dikemas dalam wadah ringkas sekitar 35 × 27 mm.",
      "مركّب BEST BST-5G لتجديد رؤوس الكاوية وإزالة الأكسدة عنها وتهيئتها لإعادة القصدرة. سخّن الرأس إلى 300-360 درجة مئوية، واغمسه لحظة في المركّب، ثم امسحه بصوف النحاس أو الإسفنجة وأعد قصدرته باللحام. يأتي في علبة صغيرة بمقاس 35 × 27 مم تقريبًا.")),
}

# category label shown as card chip and detail breadcrumb
SOLDER_MASK = row("Máscara de soldadura", "Máscara de solda", "Vernis épargne", "ソルダーレジスト", "솔더 마스크", "Solder Mask", "قناع اللحام")

SPEC_KEYS = {
 "Tip temperature": row("Temperatura de la punta", "Temperatura da ponta", "Température de la panne", "チップ温度", "팁 온도", "Suhu mata solder", "درجة حرارة الرأس"),
 "Jar size": row("Tamaño del bote", "Tamanho do pote", "Taille du pot", "ジャーサイズ", "용기 크기", "Ukuran wadah", "مقاس العلبة"),
 "Colors": row("Colores", "Cores", "Couleurs", "カラー", "색상", "Warna", "الألوان"),
 "Wire range": row("Rango de cable", "Faixa de cabo", "Section de câble", "対応線径", "적용 전선 규격", "Rentang kabel", "نطاق الأسلاك"),
 "Handle": row("Mango", "Cabo", "Manche", "ハンドル", "손잡이", "Gagang", "المقبض"),
 "Nozzle": row("Boquilla", "Bico", "Buse", "ノズル", "노즐", "Nozel", "الفوهة"),
 "Range": row("Rango", "Faixa", "Plage", "測定範囲", "측정 범위", "Rentang", "النطاق"),
 "Material": row("Material", "Material", "Matériau", "素材", "재질", "Bahan", "المادة"),
 "Display": row("Pantalla", "Visor", "Affichage", "表示", "디스플레이", "Layar", "الشاشة"),
}
SPEC_VALUES = {
 "Red / Green / Yellow / Black / Blue / White": row("Rojo / Verde / Amarillo / Negro / Azul / Blanco", "Vermelho / Verde / Amarelo / Preto / Azul / Branco", "Rouge / Vert / Jaune / Noir / Bleu / Blanc", "赤 / 緑 / 黄 / 黒 / 青 / 白", "빨강 / 초록 / 노랑 / 검정 / 파랑 / 흰색", "Merah / Hijau / Kuning / Hitam / Biru / Putih", "أحمر / أخضر / أصفر / أسود / أزرق / أبيض"),
 "Tip refresher compound": row("Compuesto reactivador de puntas", "Composto revitalizador de pontas", "Pâte régénérante pour pannes", "チップリフレッシャー", "팁 리프레셔 컴파운드", "Senyawa pembersih mata solder", "مركّب تجديد الرؤوس"),
 "300 - 360°C": row("300 - 360 °C", "300 - 360 °C", "300 - 360 °C", "300 - 360°C", "300 - 360°C", "300 - 360°C", "300 - 360 درجة مئوية"),
 "Approx. 35 × 27 mm": row("Aprox. 35 × 27 mm", "Aprox. 35 × 27 mm", "Env. 35 × 27 mm", "約35 × 27 mm", "약 35 × 27 mm", "Sekitar 35 × 27 mm", "حوالي 35 × 27 مم"),
 "1 jar": row("1 bote", "1 pote", "1 pot", "ジャー1個", "용기 1개", "1 wadah", "علبة واحدة"),
 "Soldering iron tip maintenance": row("Mantenimiento de puntas de soldador", "Manutenção de pontas de ferro de solda", "Entretien des pannes de fer à souder", "はんだごてチップのメンテナンス", "인두 팁 관리", "Perawatan mata solder", "صيانة رؤوس الكاوية"),
 "5 syringes + 5 plungers + 10 tips": row("5 jeringas + 5 émbolos + 10 puntas", "5 seringas + 5 êmbolos + 10 pontas", "5 seringues + 5 pistons + 10 embouts", "シリンジ5本＋プランジャー5本＋チップ10個", "주사기 5개 + 플런저 5개 + 팁 10개", "5 jarum suntik + 5 plunger + 10 tip", "5 حقن + 5 مكابس + 10 أطراف"),
 "10 syringes + 10 plungers + 20 tips": row("10 jeringas + 10 émbolos + 20 puntas", "10 seringas + 10 êmbolos + 20 pontas", "10 seringues + 10 pistons + 20 embouts", "シリンジ10本＋プランジャー10本＋チップ20個", "주사기 10개 + 플런저 10개 + 팁 20개", "10 jarum suntik + 10 plunger + 20 tip", "10 حقن + 10 مكابس + 20 طرفًا"),
 "1 cartridge (one formula)": row("1 cartucho (una fórmula)", "1 cartucho (uma fórmula)", "1 cartouche (une formule)", "カートリッジ1本（1処方）", "카트리지 1개 (포뮬러 1종)", "1 kartrid (satu formula)", "خرطوشة واحدة (تركيبة واحدة)"),
 "2 cartridges + 1 plunger + 2 tips": row("2 cartuchos + 1 émbolo + 2 puntas", "2 cartuchos + 1 êmbolo + 2 pontas", "2 cartouches + 1 piston + 2 embouts", "カートリッジ2本＋プランジャー1本＋チップ2個", "카트리지 2개 + 플런저 1개 + 팁 2개", "2 kartrid + 1 plunger + 2 tip", "خرطوشتان + مكبس + طرفان"),
 "-400/+635 mesh": row("malla -400/+635", "malha -400/+635", "maille -400/+635", "-400/+635メッシュ", "-400/+635 메시", "mesh -400/+635", "شبكة -400/+635"),
 "UV-curing solder mask": row("Máscara de soldadura de curado UV", "Máscara de solda de cura UV", "Vernis épargne à polymérisation UV", "UV硬化型ソルダーレジスト", "UV 경화 솔더 마스크", "Solder mask curing UV", "قناع لحام يتصلب بالأشعة فوق البنفسجية"),
 "Blue / Green / Red / White / Black / Yellow": row("Azul / Verde / Rojo / Blanco / Negro / Amarillo", "Azul / Verde / Vermelho / Branco / Preto / Amarelo", "Bleu / Vert / Rouge / Blanc / Noir / Jaune", "青 / 緑 / 赤 / 白 / 黒 / 黄", "파랑 / 초록 / 빨강 / 흰색 / 검정 / 노랑", "Biru / Hijau / Merah / Putih / Hitam / Kuning", "أزرق / أخضر / أحمر / أبيض / أسود / أصفر"),
 "Yellow / Black / Blue / Red": row("Amarillo / Negro / Azul / Rojo", "Amarelo / Preto / Azul / Vermelho", "Jaune / Noir / Bleu / Rouge", "黄 / 黒 / 青 / 赤", "노랑 / 검정 / 파랑 / 빨강", "Kuning / Hitam / Biru / Merah", "أصفر / أسود / أزرق / أحمر"),
 "Green": row("Verde", "Verde", "Vert", "緑", "초록", "Hijau", "أخضر"),
 "PCB repair & protection": row("Reparación y protección de PCB", "Reparo e proteção de PCB", "Réparation et protection de PCB", "PCBの修理・保護", "PCB 수리 및 보호", "Perbaikan & perlindungan PCB", "إصلاح وحماية PCB"),
 "0.2 - 0.76 mm (11 sizes)": row("0,2 - 0,76 mm (11 tamaños)", "0,2 - 0,76 mm (11 tamanhos)", "0,2 - 0,76 mm (11 tailles)", "0.2 - 0.76 mm（11サイズ）", "0.2 - 0.76 mm (11가지 크기)", "0,2 - 0,76 mm (11 ukuran)", "0.2 - 0.76 مم (11 مقاسًا)"),
 "25,000 pcs": row("25.000 uds", "25.000 unid.", "25 000 pcs", "25,000個", "25,000개", "25.000 pcs", "25,000 قطعة"),
 "Wire stripper / cutter": row("Pelacables / cortador", "Descascador / cortador", "Pince à dénuder / coupe-fil", "ワイヤーストリッパー／カッター", "와이어 스트리퍼 / 커터", "Pengupas / pemotong kabel", "قشّارة / قاطعة أسلاك"),
 "Cable stripping & cutting": row("Pelado y corte de cables", "Descascar e cortar cabos", "Dénudage et coupe de câbles", "ケーブルの被覆剥き・切断", "케이블 피복 제거 및 절단", "Pengupasan & pemotongan kabel", "تقشير وقطع الكابلات"),
 "Wire stripper": row("Pelacables", "Descascador de fios", "Pince à dénuder", "ワイヤーストリッパー", "와이어 스트리퍼", "Pengupas kabel", "قشّارة أسلاك"),
 "Electronics repair / DIY wiring": row("Reparación electrónica / cableado DIY", "Reparo eletrônico / fiação DIY", "Réparation électronique / câblage DIY", "電子機器修理・DIY配線", "전자 수리 / DIY 배선", "Perbaikan elektronik / kabel DIY", "إصلاح الإلكترونيات / التمديدات اليدوية"),
 "Diagonal cutter": row("Alicate de corte diagonal", "Alicate de corte diagonal", "Pince coupante diagonale", "ニッパー", "니퍼", "Tang potong diagonal", "زرادية قطع قطرية"),
 "Red, spring-loaded": row("Rojo, con resorte", "Vermelho, com mola", "Rouge, à ressort", "赤、スプリング式", "빨강, 스프링식", "Merah, berpegas", "أحمر، بنابض"),
 "Electronics repair / DIY": row("Reparación electrónica / DIY", "Reparo eletrônico / DIY", "Réparation électronique / DIY", "電子機器修理・DIY", "전자 수리 / DIY", "Perbaikan elektronik / DIY", "إصلاح الإلكترونيات / أعمال يدوية"),
 "Wire cutter": row("Cortador de cable", "Cortador de fios", "Pince coupante", "ニッパー（線材用）", "와이어 커터", "Pemotong kawat", "قاطعة أسلاك"),
 "Blue": row("Azul", "Azul", "Bleu", "青", "파랑", "Biru", "أزرق"),
 "Manual air blower": row("Soplador de aire manual", "Soprador de ar manual", "Poire soufflante manuelle", "手動ブロアー", "수동 에어 블로워", "Peniup udara manual", "منفاخ هواء يدوي"),
 "Metal": row("Metálica", "Metálico", "Métallique", "金属製", "금속", "Logam", "معدنية"),
 "PCB / electronics cleaning": row("Limpieza de PCB / electrónica", "Limpeza de PCB / eletrônica", "Nettoyage PCB / électronique", "PCB・電子機器の清掃", "PCB / 전자 부품 청소", "Pembersihan PCB / elektronik", "تنظيف PCB / الإلكترونيات"),
 "0 - 150 mm (6 in)": row("0 - 150 mm (6 pulg.)", "0 - 150 mm (6 pol.)", "0 - 150 mm (6 po)", "0 - 150 mm（6インチ）", "0 - 150 mm (6인치)", "0 - 150 mm (6 inci)", "0 - 150 مم (6 بوصات)"),
 "Stainless steel": row("Acero inoxidable", "Aço inoxidável", "Acier inoxydable", "ステンレス鋼", "스테인리스강", "Baja tahan karat", "فولاذ مقاوم للصدأ"),
 "LCD digital": row("Digital LCD", "Digital LCD", "Numérique LCD", "LCDデジタル", "LCD 디지털", "Digital LCD", "رقمية LCD"),
 "Caliper + case": row("Calibre + estuche", "Paquímetro + estojo", "Pied à coulisse + étui", "ノギス＋ケース", "캘리퍼 + 케이스", "Jangka sorong + kotak", "قدمة + حقيبة"),
 "Workshop measurement": row("Medición en taller", "Medição em oficina", "Mesure en atelier", "作業場での測定", "작업장 측정", "Pengukuran bengkel", "القياس في الورشة"),
}


def put(table, en, vals, wrap="%s"):
    table[wrap % esc(en)] = {l: wrap % esc(v) for l, v in vals.items()}


tools, detail = {}, {}
for slug, (title, short, overview) in TR.items():
    p = BY[slug]
    put(tools, p["title"], title)
    put(tools, p["short"], short)
    put(detail, p["overview"], overview)
put(tools, "Solder Mask", SOLDER_MASK, '<span class="cat">%s</span>')
put(detail, "Solder Mask", SOLDER_MASK, 'class="cat">%s</span>')
put(detail, "Solder Mask", SOLDER_MASK, '#catalog">%s</a>')
for en, vals in {**SPEC_KEYS, **SPEC_VALUES}.items():
    put(detail, en, vals, "<td>%s</td>")

for name, add in (("translations_tools.json", tools), ("translations_detail.json", detail)):
    path = os.path.join(HERE, name)
    data = json.load(open(path, encoding="utf-8"))
    data.update(add)
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("merged %d entries -> %s (now %d keys)" % (len(add), name, len(data)))
