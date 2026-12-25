#!/usr/bin/env python3
"""
Generate the Electronics Soldering Materials catalog grid and individual product detail pages.

- Rewrites the filter bar + card grid inside tools/index.html from PRODUCTS.
- Writes tools/p/<slug>/index.html (English) + /<lang>/tools/p/<slug>/ (7 langs).

The catalog mirrors the seller's own AliExpress store (AILI YQW TOOLS Store, 29
products) grouped into four display categories:
    flux   Soldering Flux
    paste  Soldering Paste
    wire   Solder Wire & Ball
    tool   Solder Tool

Images: assets/tools/tool-<...>.webp (card/main) and
assets/tools/gallery/<slug>/g1..gN.webp (detail gallery), scraped from the
seller's listings. Prices for the 12 original items are kept as set; the 17
added items are converted from the store's RM prices.

Run:  python3 tools/build_products.py      (then python3 i18n/build.py)
"""
import os, json, html as _html, urllib.parse, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "i18n")
WA = "8618174278678"
EMAIL = "daisysource6@gmail.com"
STORE = "https://www.aliexpress.com/store/1102898055"  # BUY NOW target on every detail page
BASE = "https://daisysource.vip"

LANGS = [("es", "ltr"), ("pt", "ltr"), ("fr", "ltr"), ("ja", "ltr"),
         ("ko", "ltr"), ("id", "ltr"), ("ar", "rtl")]
ALL_CODES = ["en"] + [c for c, _ in LANGS]

RTL_CSS = ('<style>body{direction:rtl}.crumb,.meta,.price,.acts,.band .wrap,'
           '.foot,.thumbs,.nav{direction:rtl}</style>')

# filter key -> filter-bar label (shown on /tools/)
CATS = [("flux", "Soldering Flux"), ("paste", "Soldering Paste"),
        ("wire", "Solder Wire &amp; Ball"), ("tool", "Solder Tool")]

# Each product: dict with
#   slug, img (basename, no .webp), cat (filter key), badge (card chip + detail
#   breadcrumb label), title, now, was, save, sold, galn, short, overview, specs
P = lambda **k: k
PRODUCTS = [
 # ---------------- Soldering Flux ----------------
 P(slug="s800-flux", ali="1005005721698145", img="tool-01-s800-flux", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="S800 10cc Soldering Flux Paste",
   now="2.05", was="2.53", save="19", sold="303 sold", galn=6,
   short="Syringe with dispensing needle for BGA, PCB & SMD IC repair and rework.",
   overview="S800 is a ready-to-use soldering flux paste in a 10cc syringe with a dispensing needle, made for BGA, PCB and SMD IC repair and rework. It holds components in place and promotes clean, even solder wetting during reballing and chip-level work, on both leaded and lead-free joints.",
   specs=[("Model","S800"),("Net content","10cc"),("Form","Paste (syringe)"),("Application","BGA / PCB / SMD IC repair & rework"),("Package","1 x flux syringe + push rod + needle")]),
 P(slug="nc559-noclean", ali="1005005724314076", img="tool-04-nc559-noclean", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="NC-559-ASM 10cc No-Clean Flux",
   now="1.17", was="1.94", save="40", sold="71 sold", galn=6,
   short="No-clean BGA flux paste syringe for PCB & SMD IC repair and rework.",
   overview="The no-clean version of NC-559-ASM in a 10cc syringe. Its low-residue formula means boards can often be used without a cleaning step, while still giving strong wetting for BGA reballing and SMD rework.",
   specs=[("Model","NC-559-ASM"),("Net content","10cc"),("Type","No-clean paste"),("Application","BGA / PCB / SMD IC rework"),("Package","1 x syringe + push rod + needles")]),
 P(slug="nc559-10ml", ali="1005013215077561", img="tool-nc559-10ml", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="NC-559-ASM 10ml No-Clean Soldering Flux",
   now="2.20", was="3.77", save="42", sold="23 sold", galn=6,
   short="10ml no-clean flux for BGA, PCB & SMD IC rework and electronics repair.",
   overview="NC-559-ASM in a larger 10ml applicator, a no-clean soldering flux for BGA, PCB and SMD IC rework and general electronics repair. It wets quickly and leaves low residue, so boards can usually be used without a cleaning step.",
   specs=[("Model","NC-559-ASM"),("Net content","10ml"),("Type","No-clean flux"),("Application","BGA / PCB / SMD IC rework"),("Package","1 x flux + plunger + tips")]),
 P(slug="nc559-bga", ali="1005005739132280", img="tool-03-nc559-flux", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="NC-559-ASM 10cc BGA Flux Paste",
   now="2.24", was="3.73", save="40", sold="15 sold", galn=6,
   short="Welding flux syringe for PCB & SMD IC repair and rework work.",
   overview="NC-559-ASM is a BGA soldering flux paste in a 10cc syringe for PCB and SMD IC repair and rework. It wets quickly and helps solder flow evenly during reballing and fine-pitch soldering.",
   specs=[("Model","NC-559-ASM"),("Net content","10cc"),("Form","Paste (syringe)"),("Application","BGA / PCB / SMD IC rework"),("Package","1 x syringe + push rod + needles")]),
 P(slug="flux-100g", ali="1005005724968686", img="tool-05-flux-100g", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="100g Soldering Flux Paste (223/558/559/808)",
   now="5.75", was="9.13", save="37", sold="20 sold", galn=5,
   short="Bulk flux tub for BGA, PCB & SMD electronics repair and rework.",
   overview="A 100g tub of soldering flux paste for BGA, PCB and SMD electronics repair and rework, available in the popular 223, 558, 559 and 808 formulas. The bulk size suits busy repair benches and production rework.",
   specs=[("Net content","100g"),("Formulas","223 / 558 / 559 / 808"),("Form","Paste (tub)"),("Application","BGA / PCB / SMD repair & rework")]),
 P(slug="kek-flux-30ml", ali="1005013501976426", img="tool-kek-flux-30ml", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="KEK 30mL Soldering Flux Paste (Multi-Formula)",
   now="3.43", was="5.38", save="36", sold="2 sold", galn=6,
   short="30mL flux in NC-559/558, RMA-223 and NC-218 formulas, with plunger & tips.",
   overview="A 30mL KEK soldering flux paste available in the popular NC-559-ASM, NC-558-ASM, RMA-223-ASM and NC-218-ASM formulas, supplied with a plunger and two tips for BGA and PCB repair. The larger volume suits busy repair benches.",
   specs=[("Model","KEK 30mL"),("Net content","30ml"),("Formulas","NC-559 / NC-558 / RMA-223 / NC-218"),("Application","BGA / PCB repair"),("Package","Flux + plunger + 2 tips")]),
 P(slug="rosin-30g", ali="1005005754560048", img="tool-07-rosin-30g", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="30g Rosin Soldering Flux Paste",
   now="1.15", was="1.83", save="37", sold="12 sold", galn=6,
   short="General-purpose rosin flux for soldering and tinning.",
   overview="A compact 30g tin of general-purpose rosin soldering flux paste for soldering and tinning. A low-cost staple for hobby and repair benches.",
   specs=[("Net content","30g"),("Type","Rosin paste"),("Application","General soldering & tinning")]),
 P(slug="hb18-rosin", ali="1005013410273578", img="tool-hb18-rosin", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="HB-18 30g Rosin Soldering Flux Paste",
   now="0.94", was="1.62", save="42", sold="New", galn=4,
   short="30g rosin flux paste for PCB repair, wire tinning and soldering.",
   overview="HB-18 is a 30g rosin soldering flux paste for PCB repair, wire tinning and electronic-component soldering. The rosin base gives dependable wetting for everyday bench work while leaving minimal residue.",
   specs=[("Model","HB-18"),("Net content","30g"),("Type","Rosin paste"),("Application","PCB repair / tinning / soldering")]),
 P(slug="zj18-rosin", ali="1005005753275000", img="tool-06-zj18-rosin", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="ZJ-18 50g Rosin Flux Paste",
   now="1.29", was="1.67", save="23", sold="19 sold", galn=6,
   short="No-clean rosin paste for PCB & SMD soldering and tinning.",
   overview="ZJ-18 is a 50g no-clean rosin flux paste for PCB and SMD soldering and tinning. The rosin base gives reliable wetting for general bench soldering while leaving minimal residue.",
   specs=[("Model","ZJ-18"),("Net content","50g"),("Type","No-clean rosin paste"),("Application","PCB / SMD soldering & tinning")]),
 P(slug="solid-rosin", ali="1005013429475930", img="tool-solid-rosin", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="Solid Rosin Soldering Flux Box",
   now="0.64", was="0.94", save="32", sold="New", galn=6,
   short="Traditional solid rosin block for wire tinning and DIY soldering.",
   overview="A box of traditional solid rosin soldering flux for PCB electronics repair, wire tinning and DIY soldering projects. Draw hot, tinned wire across the block for clean, low-cost fluxing.",
   specs=[("Type","Solid rosin"),("Form","Block (boxed)"),("Application","Wire tinning / general soldering")]),
 P(slug="kek-flux-10ml", ali="1005013536813649", img="tool-kek-flux-10ml", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="KEK 10mL Soldering Flux Paste (Multi-Formula)",
   now="1.85", was="2.68", save="31", sold="New", galn=6,
   short="10mL KEK flux in NC-559, NC-558, RMA-223 or NC-218 formula for BGA & PCB rework.",
   overview="A 10mL KEK soldering flux paste cartridge, offered in four formulas - NC-559-ASM, NC-558-ASM, RMA-223-ASM and NC-218-ASM - for BGA reballing, PCB and SMD rework. One formula per cartridge, in a compact size for precise everyday bench use.",
   specs=[("Brand","KEK"),("Net content","10ml"),("Formulas","NC-559 / NC-558 / RMA-223 / NC-218"),("Application","BGA / PCB repair"),("Package","1 cartridge (one formula)")]),
 P(slug="kek-nc559-kit", ali="1005013554673830", img="tool-kek-nc559-kit", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="KEK NC-559-ASM Flux Paste Kit (2 x 10mL)",
   now="3.31", was="4.80", save="31", sold="New", galn=6,
   short="Two 10mL NC-559-ASM cartridges with one plunger and two dispensing tips.",
   overview="A KEK NC-559-ASM soldering flux paste kit with two 10mL cartridges, one plunger and two dispensing tips, for BGA reballing and PCB rework. The twin pack keeps a spare on hand for busy repair benches.",
   specs=[("Brand","KEK"),("Model","NC-559-ASM"),("Net content","2 x 10ml"),("Package","2 cartridges + 1 plunger + 2 tips"),("Application","BGA / PCB repair")]),
 P(slug="kek-nc218-100g", ali="1005013570750343", img="tool-kek-nc218-100g", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="KEK NC-218-ASM Soldering Flux Paste 100g Jar",
   now="4.19", was="6.06", save="31", sold="New", galn=6,
   short="100g NC-218-ASM flux jar for BGA and PCB rework, effective on oxidized surfaces.",
   overview="KEK NC-218-ASM soldering flux paste in a 100g jar for BGA and PCB rework. Its active formula helps solder wet oxidized pads and leads; a REACH test report is available on request.",
   specs=[("Brand","KEK"),("Model","NC-218-ASM"),("Net content","100g"),("Form","Jar"),("Application","BGA / PCB repair")]),
 P(slug="kek-nc559-5pcs", ali="1005013683009468", img="tool-kek-nc559-5pcs", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="KEK NC-559-ASM Flux Paste 5 x 10cc Wholesale Pack",
   now="5.57", was="8.07", save="31", sold="New", galn=6,
   short="Five 10cc NC-559-ASM syringes with 5 plungers and 10 dispensing tips.",
   overview="A factory-direct wholesale pack of five KEK NC-559-ASM soldering flux paste syringes (10cc each), supplied with five plungers and ten dispensing tips, for BGA reballing, PCB and SMD rework. Suited to repair shops that use flux every day.",
   specs=[("Brand","KEK"),("Model","NC-559-ASM"),("Net content","5 x 10cc"),("Package","5 syringes + 5 plungers + 10 tips"),("Application","BGA / PCB / SMD IC rework")]),
 P(slug="kek-nc559-10pcs", ali="1005013696490518", img="tool-kek-nc559-10pcs", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="KEK NC-559-ASM Flux Paste 10 x 10cc Wholesale Pack",
   now="10.22", was="14.81", save="31", sold="New", galn=6,
   short="Ten 10cc NC-559-ASM syringes with 10 plungers and 20 dispensing tips.",
   overview="A factory-direct wholesale pack of ten KEK NC-559-ASM soldering flux paste syringes (10cc each), supplied with ten plungers and twenty dispensing tips, for BGA reballing, PCB and SMD rework. The best per-unit value for busy repair shops and resellers.",
   specs=[("Brand","KEK"),("Model","NC-559-ASM"),("Net content","10 x 10cc"),("Package","10 syringes + 10 plungers + 20 tips"),("Application","BGA / PCB / SMD IC rework")]),
 P(slug="kek-flux-100g-jar", ali="1005013682574555", img="tool-kek-flux-100g-jar", cat="flux", badge="Flux",
   catlabel="Soldering Flux", title="100g Soldering Flux Paste Jar (NC-559 / NC-558 / RMA-223 / JP808)",
   now="4.27", was="6.19", save="31", sold="New", galn=6,
   short="100g flux jar in NC-559-ASM, NC-558-ASM, RMA-223-TPF or JP808-RA formula.",
   overview="A 100g jar of soldering flux paste offered in four formulas - NC-559-ASM, NC-558-ASM, RMA-223-TPF(VU) and JP808-RA - for BGA, PCB and SMD electronics repair and rework. The bulk jar suits busy benches and production rework.",
   specs=[("Net content","100g"),("Formulas","NC-559 / NC-558 / RMA-223 / JP808"),("Form","Jar"),("Application","BGA / PCB / SMD repair & rework")]),
 # ---------------- Soldering Paste ----------------
 P(slug="rl403-lowtemp", ali="1005010538062922", img="tool-11-rl403-lowtemp", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="RL-403 10cc Low-Temp Solder Paste 183°C",
   now="5.45", was="8.13", save="33", sold="New", galn=5,
   short="No-clean syringe for BGA, PCB & SMD mobile-phone repair.",
   overview="RL-403 is a low-temperature, no-clean solder paste in a 10cc syringe that reflows around 183°C, reducing thermal stress during BGA, PCB and SMD mobile-phone repair.",
   specs=[("Model","RL-403"),("Net content","10cc"),("Melting point","183°C"),("Type","No-clean solder paste"),("Application","BGA / PCB / SMD phone repair")]),
 P(slug="sac0307-50g", ali="1005013392641549", img="tool-sac0307-50g", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="SAC0307 Lead-Free Solder Paste 50g (227°C)",
   now="9.11", was="13.34", save="32", sold="New", galn=6,
   short="Sn99Ag0.3Cu0.7 lead-free paste, 50g syringe with needles & push rod.",
   overview="SAC0307 lead-free solder paste (Sn99.0 / Ag0.3 / Cu0.7) with a reflow range around 227 °C, in a 50 g syringe supplied with two needles and a push rod for PCB and SMD rework.",
   specs=[("Alloy","Sn99Ag0.3Cu0.7 (SAC0307)"),("Melting point","227°C"),("Net content","50g"),("Type","Lead-free solder paste"),("Package","Syringe + 2 needles + push rod")]),
 P(slug="sac0307-35g", ali="1005013405108933", img="tool-sac0307-35g", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="SAC0307 Lead-Free Solder Paste 35g (227°C)",
   now="6.36", was="11.44", save="44", sold="6 sold", galn=6,
   short="Sn99Ag0.3Cu0.7 lead-free paste, 35g syringe with needles & push rod.",
   overview="SAC0307 lead-free solder paste (Sn99.0 / Ag0.3 / Cu0.7) with a reflow range around 227 °C, in a 35 g syringe supplied with two needles and a push rod for PCB and SMD rework.",
   specs=[("Alloy","Sn99Ag0.3Cu0.7 (SAC0307)"),("Melting point","227°C"),("Net content","35g"),("Type","Lead-free solder paste"),("Package","Syringe + 2 needles + push rod")]),
 P(slug="sac0307-20g", ali="1005013405146193", img="tool-sac0307-20g", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="SAC0307 Lead-Free Solder Paste 20g (227°C)",
   now="5.25", was="7.68", save="32", sold="New", galn=6,
   short="Sn99Ag0.3Cu0.7 lead-free paste, 20g syringe with needles & push rod.",
   overview="SAC0307 lead-free solder paste (Sn99.0 / Ag0.3 / Cu0.7) with a reflow range around 227 °C, in a 20 g syringe supplied with two needles and a push rod for PCB and SMD rework.",
   specs=[("Alloy","Sn99Ag0.3Cu0.7 (SAC0307)"),("Melting point","227°C"),("Net content","20g"),("Type","Lead-free solder paste"),("Package","Syringe + 2 needles + push rod")]),
 P(slug="sac305-jar", ali="1005013461246831", img="tool-sac305-jar", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="KEK SAC305 Solder Paste 50g Jar",
   now="7.08", was="12.12", save="42", sold="New", galn=6,
   short="Sn96.5Ag3.0Cu0.5, 20-38µm powder, 50g jar for SMT & PCB assembly.",
   overview="KEK SAC305 solder paste (Sn96.5 / Ag3.0 / Cu0.5) with a 20-38µm powder, in a 50g jar for SMT, SMD and PCB assembly and rework. A mainstream lead-free alloy for stencil printing and reflow.",
   specs=[("Alloy","SAC305 (Sn96.5/Ag3.0/Cu0.5)"),("Powder","20-38µm"),("Net content","50g"),("Form","Jar"),("Application","SMT / PCB assembly & rework")]),
 P(slug="dp305-500g", ali="1005013401561979", img="tool-dp305-500g", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="DP305-8010 SAC305 Solder Paste 500g (217-220°C)",
   now="71.73", was="121.17", save="41", sold="1 sold", galn=6,
   short="Lead-free SAC305, 500g, for SMT stencil printing & reflow (RoHS).",
   overview="DP305-8010 is a 500g lead-free SAC305 solder paste (Sn96.5 / Ag3.0 / Cu0.5) with a 217-220°C reflow range, for SMT stencil printing and reflow assembly. RoHS-compliant and sized for production lines.",
   specs=[("Model","DP305-8010"),("Alloy","SAC305 (Sn96.5/Ag3.0/Cu0.5)"),("Melting point","217-220°C"),("Net content","500g"),("Application","SMT stencil printing / reflow")]),
 P(slug="paste-6337-500g", ali="1005013239926081", img="tool-paste-6337-500g", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="Sn63Pb37 Solder Paste 500g (6337)",
   now="50.44", was="60.65", save="17", sold="New", galn=3,
   short="Leaded 63/37 solder paste, 500g, for PCB, SMT, BGA & IC repair.",
   overview="A 500g tub of Sn63/Pb37 (6337) leaded solder paste for PCB, SMT, BGA and IC electronics repair and rework. The classic eutectic alloy offers a low, forgiving melting point and reliable joints; bulk size for production use.",
   specs=[("Alloy","Sn63Pb37 (6337)"),("Type","Leaded solder paste"),("Net content","500g"),("Application","PCB / SMT / BGA / IC rework")]),
 P(slug="pcb-redglue", ali="1005006011834562", img="tool-09-pcb-redglue", cat="paste", badge="Adhesive",
   catlabel="Adhesive", title="30g PCB Red Glue (SMT)",
   now="9.45", was="18.90", save="50", sold="3 sold", galn=6,
   short="High-temperature curing SMT/BGA patch dispensing glue for screen printing.",
   overview="A 30g syringe of SMT/BGA red adhesive (PCB red glue) that cures at high temperature to hold components before reflow. Suited to stencil / screen-printing and dispensing on steel and copper screens.",
   specs=[("Net content","30g"),("Type","SMT / BGA red adhesive"),("Cure","High-temperature"),("Use","Screen / stencil dispensing")]),
 P(slug="dp6040-200g", ali="1005013551063673", img="tool-dp6040-200g", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="DP6040-T46 Sn60Pb40 Solder Paste 200g Jar",
   now="12.93", was="18.73", save="31", sold="New", galn=6,
   short="Sn60/Pb40 tin-lead paste, -400/+635 mesh powder, 200g jar for PCB assembly.",
   overview="DP6040-T46 is a Sn60/Pb40 tin-lead solder paste with -400/+635 mesh powder, in a 200g jar for PCB assembly and repair. A leaded alloy that flows easily at low reflow temperatures.",
   specs=[("Model","DP6040-T46"),("Alloy","Sn60Pb40"),("Powder","-400/+635 mesh"),("Net content","200g"),("Type","Leaded solder paste")]),
 P(slug="dp0307-500g", ali="1005013553178156", img="tool-dp0307-500g", cat="paste", badge="Solder Paste",
   catlabel="Solder Paste", title="DP0307-8011 Sn99Ag0.3Cu0.7 Solder Paste 500g Jar",
   now="43.61", was="63.21", save="31", sold="New", galn=6,
   short="Lead-free SAC0307 paste, 500g jar for SMT stencil printing and assembly.",
   overview="DP0307-8011 is a 500g jar of lead-free Sn99.0 / Ag0.3 / Cu0.7 (SAC0307) solder paste with -400/+635 mesh powder, for SMT stencil printing and electronics assembly. A low-silver, cost-effective lead-free alloy sized for production use.",
   specs=[("Model","DP0307-8011"),("Alloy","Sn99Ag0.3Cu0.7 (SAC0307)"),("Powder","-400/+635 mesh"),("Net content","500g"),("Type","Lead-free solder paste"),("Application","SMT stencil printing / reflow")]),
 P(slug="ink-sfder", ali="1005013567489226", img="tool-ink-sfder", cat="paste", badge="Solder Mask",
   catlabel="Solder Mask", title="SFDER UV Curing Solder Mask Ink 10cc",
   now="1.60", was="2.68", save="40", sold="3 sold", galn=6,
   short="UV-curing PCB solder mask, 10cc, in blue, green, red, white, black or yellow.",
   overview="SFDER UV-curing solder mask ink in a 10cc syringe for repairing and protecting PCB traces and pads. Apply, then cure under UV light to form a hard insulating coating; available in blue, green, red, white, black and yellow.",
   specs=[("Brand","SFDER"),("Net content","10cc"),("Type","UV-curing solder mask"),("Colors","Blue / Green / Red / White / Black / Yellow"),("Application","PCB repair & protection")]),
 P(slug="ink-bst-uvh900", ali="1005013567127565", img="tool-ink-bst-uvh900", cat="paste", badge="Solder Mask",
   catlabel="Solder Mask", title="BEST BST-UVH900 UV Solder Mask Ink 10cc",
   now="1.60", was="2.68", save="40", sold="2 sold", galn=6,
   short="UV-curing PCB solder mask, 10cc, in yellow, black, blue or red.",
   overview="BEST BST-UVH900 UV-curing solder mask ink in a 10cc syringe for PCB solder-mask repair. It cures under UV light into a durable insulating layer that protects exposed traces; available in yellow, black, blue and red.",
   specs=[("Brand","BEST"),("Model","BST-UVH900"),("Net content","10cc"),("Type","UV-curing solder mask"),("Colors","Yellow / Black / Blue / Red"),("Application","PCB repair & protection")]),
 P(slug="ink-relife-uvh901g", ali="1005013572083597", img="tool-ink-relife-uvh901g", cat="paste", badge="Solder Mask",
   catlabel="Solder Mask", title="RELIFE RL-UVH901G UV Solder Mask Ink 10cc (Green)",
   now="1.80", was="4.01", save="55", sold="New", galn=6,
   short="Green UV-curing PCB solder mask, 10cc bottle, for repair and protection.",
   overview="RELIFE RL-UVH901G green UV-curing solder mask ink in a 10cc bottle for PCB repair and protective coating. It restores the familiar green mask finish over repaired traces and cures quickly under UV light.",
   specs=[("Brand","RELIFE"),("Model","RL-UVH901G"),("Net content","10cc"),("Type","UV-curing solder mask"),("Colors","Green"),("Application","PCB repair & protection")]),
 P(slug="ink-mechanic-10cc", ali="1005013618347368", img="tool-ink-mechanic-10cc", cat="paste", badge="Solder Mask",
   catlabel="Solder Mask", title="MECHANIC UVH900 UV Curing Solder Mask Ink 10cc",
   now="1.97", was="2.21", save="11", sold="New", galn=6,
   short="UV-curing PCB solder mask, 10cc, in red, green, yellow, black, blue or white.",
   overview="MECHANIC UVH900 UV-curing solder mask ink in a 10cc cartridge for local PCB solder-mask repair. It cures under UV light into a hard insulating layer over repaired traces and pads. Six colors, sold individually; plunger, needle and UV lamp are not included.",
   specs=[("Brand","MECHANIC"),("Model","UVH900"),("Net content","10cc"),("Type","UV-curing solder mask"),("Colors","Red / Green / Yellow / Black / Blue / White"),("Application","PCB repair & protection")]),
# ---------------- Solder Wire & Ball ----------------
 P(slug="solderwire-300cm", ali="1005005768669573", img="tool-08-solderwire-300cm", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="Multi-Function Solder Wire 300cm Ø1.0mm",
   now="2.99", was="4.15", save="28", sold="28 sold", galn=6,
   short="Special-core wire for stainless steel, aluminum and nickel soldering.",
   overview="A 300cm length of 1.0mm multi-function solder wire with a special core that lets it bond stainless steel, aluminum and nickel as well as standard electronics work - useful where ordinary solder will not wet the metal.",
   specs=[("Diameter","1.0 mm"),("Length","300 cm"),("Core","Special multi-metal core"),("Works on","Stainless steel / aluminum / nickel")]),
 P(slug="wire-sn63-50g", ali="1005013433156467", img="tool-wire-sn63-50g", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK Sn63 Rosin-Core Solder Wire 50g",
   now="2.14", was="2.43", save="12", sold="New", galn=6,
   short="Sn63 rosin-core wire, Ø0.8/1.0mm, 50g, for PCB & electronics repair.",
   overview="KEK Sn63 solder wire with a rosin flux core, available in 0.8 mm and 1.0 mm diameters, supplied as a 50 g roll for PCB and electronics repair and DIY soldering.",
   specs=[("Brand","KEK"),("Alloy","Sn63"),("Diameter","0.8 / 1.0 mm"),("Core","Rosin flux (2.2%)"),("Net content","50g"),("Application","PCB / electronics soldering")]),
 P(slug="wire-sn63-3m", ali="1005013470808212", img="tool-wire-sn63-3m", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK Sn63 Solder Wire 3m Tube",
   now="2.38", was="3.49", save="32", sold="New", galn=6,
   short="Sn63 rosin-core wire, Ø0.8/1.0mm, 3m tube, for PCB & electronics repair.",
   overview="KEK Sn63 solder wire with a rosin flux core, available in 0.8 mm and 1.0 mm diameters, supplied as a 3 m tube for PCB and electronics repair and DIY soldering.",
   specs=[("Brand","KEK"),("Alloy","Sn63"),("Diameter","0.8 / 1.0 mm"),("Core","Rosin flux (2.2%)"),("Length","3 m (tube)"),("Application","PCB / electronics soldering")]),
 P(slug="wire-sn993-3m", ali="1005013457509823", img="tool-wire-sn993-3m", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK Sn99.3Cu0.7 Solder Wire 3m Tube",
   now="2.66", was="3.90", save="32", sold="New", galn=6,
   short="Lead-free Sn99.3Cu0.7 wire, Ø0.8/1.0mm, 3m tube, rosin flux core.",
   overview="KEK Sn99.3Cu0.7 lead-free solder wire with a rosin flux core, available in 0.8 mm and 1.0 mm diameters, supplied as a 3 m tube for PCB and electronics repair and DIY soldering.",
   specs=[("Brand","KEK"),("Alloy","Sn99.3Cu0.7 (lead-free)"),("Diameter","0.8 / 1.0 mm"),("Core","Rosin flux (2.2%)"),("Length","3 m (tube)"),("Application","PCB / electronics soldering")]),
 P(slug="wire-sn993-100g", ali="1005013433317023", img="tool-wire-sn993-100g", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK Sn99.3Cu0.7 Solder Wire 100g",
   now="7.91", was="11.58", save="32", sold="New", galn=5,
   short="Lead-free Sn99.3Cu0.7 wire, Ø1.0mm, 100g roll, rosin flux core.",
   overview="KEK Sn99.3Cu0.7 lead-free solder wire with a rosin flux core, available in 0.8 mm and 1.0 mm diameters, supplied as a 100 g roll for PCB and electronics repair and DIY soldering.",
   specs=[("Brand","KEK"),("Alloy","Sn99.3Cu0.7 (lead-free)"),("Diameter","1.0 mm"),("Core","Rosin flux (2.2%)"),("Net content","100g"),("Application","PCB / electronics soldering")]),
 P(slug="wire-sn99-100g", ali="1005013469016325", img="tool-wire-sn99-100g", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK Sn99 Ag0.3 Cu0.7 Solder Wire 100g",
   now="8.28", was="12.12", save="32", sold="New", galn=4,
   short="Lead-free Sn99Ag0.3Cu0.7 wire, Ø0.8/1.0mm, 100g, rosin flux core.",
   overview="KEK Sn99Ag0.3Cu0.7 lead-free solder wire with a rosin flux core, available in 0.8 mm and 1.0 mm diameters, supplied as a 100 g roll for PCB and electronics repair and DIY soldering.",
   specs=[("Brand","KEK"),("Alloy","Sn99Ag0.3Cu0.7 (lead-free)"),("Diameter","0.8 / 1.0 mm"),("Core","Rosin flux (2.2%)"),("Net content","100g"),("Application","PCB / electronics soldering")]),
 P(slug="wire-63-100g", ali="1005013428989577", img="tool-wire-63-100g", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK 63% Tin Solder Wire 100g",
   now="3.67", was="5.38", save="32", sold="New", galn=6,
   short="63% tin alloy wire, Ø0.8/1.0mm, 100g roll, 2.0% rosin flux core.",
   overview="KEK 63% tin solder wire with a rosin flux core, available in 0.8 mm and 1.0 mm diameters, supplied as a 100 g roll for PCB and electronics repair and DIY soldering.",
   specs=[("Brand","KEK"),("Alloy","63% tin"),("Diameter","0.8 / 1.0 mm"),("Core","Rosin flux (2.0%)"),("Net content","100g"),("Application","PCB / electronics soldering")]),
 P(slug="wire-6040-50g", ali="1005013447679141", img="tool-wire-6040-50g", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK 60/40 Solder Wire 50g",
   now="2.70", was="3.90", save="31", sold="New", galn=5,
   short="60/40 tin-lead wire, Ø0.8/1.0mm, 50g roll, 2.0% rosin flux core.",
   overview="KEK 60/40 tin-lead solder wire with a rosin flux core, available in 0.8 mm and 1.0 mm diameters, supplied as a 50 g roll for PCB and electronics repair and DIY soldering.",
   specs=[("Brand","KEK"),("Alloy","60/40 Sn-Pb"),("Diameter","0.8 / 1.0 mm"),("Core","Rosin flux (2.0%)"),("Net content","50g"),("Application","PCB / electronics soldering")]),
 P(slug="solderball-sac305", ali="1005006355219659", img="tool-02-solderball-sac305", cat="wire", badge="Solder Balls",
   catlabel="Solder Balls", title="Lead-Free BGA Solder Balls (SAC305)",
   now="3.36", was="5.33", save="37", sold="24 sold", galn=6,
   short="0.25–0.76mm leadless tin beads, 2,500 pcs bottled, for BGA reballing.",
   overview="Lead-free BGA reballing solder balls in SAC305 alloy (Sn96.5 / Ag3.0 / Cu0.5). Supplied bottled in roughly 2,500-piece quantities across common diameters, for reballing BGA chips during board-level and phone repair.",
   specs=[("Alloy","SAC305 (Sn96.5/Ag3.0/Cu0.5)"),("Diameters","0.25 - 0.76 mm"),("Quantity","approx. 2,500 pcs / bottle"),("Type","Lead-free"),("Application","BGA reballing")]),
 P(slug="solderball-25000", ali="1005013557195148", img="tool-solderball-25000", cat="wire", badge="Solder Balls",
   catlabel="Solder Balls", title="SAC305 Lead-Free BGA Solder Balls 25,000 pcs (11 Sizes)",
   now="2.51", was="3.64", save="31", sold="1 sold", galn=6,
   short="Sn96.5Ag3Cu0.5 reballing balls, 0.2-0.76mm, 25,000 pcs in 11 sizes.",
   overview="Lead-free SAC305 (Sn96.5 / Ag3.0 / Cu0.5) BGA solder balls supplied as 25,000 pieces in 11 sizes from 0.2 to 0.76 mm, for chip reballing and PCB rework. A full size range for repair shops.",
   specs=[("Alloy","SAC305 (Sn96.5/Ag3.0/Cu0.5)"),("Diameters","0.2 - 0.76 mm (11 sizes)"),("Quantity","25,000 pcs"),("Type","Lead-free"),("Application","BGA reballing")]),
  P(slug="wire-sn993-50g", ali="1005013857636007", img="tool-wire-sn993-50g", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="Sn99.3Cu0.7 Lead-Free Solder Wire 50g",
   now="5.57", was="8.07", save="31", sold="New", galn=6,
   short="Lead-free Sn99.3Cu0.7 solder wire, 50g reel, in 0.6, 0.8, 1.0 or 2.0 mm.",
   overview="Lead-free tin-copper solder wire (Sn99.3Cu0.7) on a 50g reel for PCB assembly, electronics repair and terminal soldering. Choose a diameter of 0.6, 0.8, 1.0 or 2.0 mm.",
   specs=[("Alloy","Sn99.3Cu0.7 (lead-free)"),("Diameter","0.6 / 0.8 / 1.0 / 2.0 mm"),("Net content","50g"),("Application","PCB / electronics soldering")]),
 P(slug="wire-sn60-100g", ali="1005013776693424", img="tool-wire-sn60-100g", cat="wire", badge="Solder Wire",
   catlabel="Solder Wire", title="KEK 60/40 Solder Wire 100g",
   now="4.64", was="6.73", save="31", sold="New", galn=6,
   short="60/40 tin-lead wire, Ø0.8/1.0/1.2mm, 100g roll, 2.0% flux core.",
   overview="KEK 60/40 tin-lead solder wire with a 2.0% flux core, supplied as a 100g roll for PCB repair, assembly and cable soldering. Choose a diameter of 0.8, 1.0 or 1.2 mm.",
   specs=[("Brand","KEK"),("Alloy","60/40 Sn-Pb"),("Diameter","0.8 / 1.0 / 1.2 mm"),("Core","Flux (2.0%)"),("Net content","100g"),("Application","PCB / electronics soldering")]),
# ---------------- Solder Tool ----------------
 P(slug="usb-iron", ali="1005006820240917", img="tool-10-usb-iron", cat="tool", badge="Tool",
   catlabel="Tool", title="USB Wireless Soldering Iron Set (USB-102)",
   now="19.09", was="32.91", save="42", sold="13 sold", galn=6,
   short="Mini 18650-battery iron, 1500mA removable, large-capacity portable kit.",
   overview="USB-102 is a cordless mini soldering iron set powered by a removable 18650 battery (1500mA), for soldering away from a bench or mains outlet. The large-capacity kit is built for portable field and hobby repair.",
   specs=[("Model","USB-102"),("Power source","18650 battery (removable)"),("Battery","1500mA"),("Type","Cordless / USB-charge portable kit")]),
 P(slug="magnifier", ali="1005013343104380", img="tool-12-magnifier", cat="tool", badge="Optics",
   catlabel="Optics", title="You Qian Magnifier 1x / 2x / 3x",
   now="4.29", was="5.43", save="21", sold="New", galn=4,
   short="Optical instrument for reading and close-up repair and inspection work.",
   overview="A You Qian optical magnifier offering 1x, 2x and 3x views for reading and close-up repair and inspection work - handy for checking solder joints, fine print and small components.",
   specs=[("Magnification","1x / 2x / 3x"),("Type","Optical magnifier"),("Use","Reading / close-up repair & inspection")]),
 P(slug="stripper-bst318", ali="1005013627905541", img="tool-stripper-bst318", cat="tool", badge="Tool",
   catlabel="Tool", title="BST-318 Self-Adjusting Wire Stripper and Cutter (0.5-6mm²)",
   now="3.65", was="6.19", save="41", sold="New", galn=6,
   short="Self-adjusting stripping pliers for 0.5-6mm² cable, with built-in cutter.",
   overview="BST-318 self-adjusting wire stripping pliers strip 0.5-6 mm² cable in a single squeeze and include a built-in cutter, for electrical and electronics wiring. The adjustable jaw grips firmly without nicking the conductor.",
   specs=[("Model","BST-318"),("Type","Wire stripper / cutter"),("Wire range","0.5 - 6 mm²"),("Use","Cable stripping & cutting")]),
 P(slug="stripper-bst1042", ali="1005013631093881", img="tool-stripper-bst1042", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-1042 Spring-Loaded Wire Stripper",
   now="2.78", was="4.03", save="31", sold="New", galn=6,
   short="Spring-loaded manual wire stripping pliers for electronics repair and DIY wiring.",
   overview="BEST BST-1042 spring-loaded wire stripping pliers for electronics repair and DIY wiring. The spring return speeds up repetitive work, and precision notches remove insulation cleanly.",
   specs=[("Brand","BEST"),("Model","BST-1042"),("Type","Wire stripper"),("Use","Electronics repair / DIY wiring")]),
 P(slug="cutter-red", ali="1005013649216788", img="tool-cutter-red", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST Mini Diagonal Cutting Pliers (Red Handle)",
   now="4.27", was="6.19", save="31", sold="New", galn=6,
   short="Compact spring-loaded flush cutter with textured red grips for electronics repair.",
   overview="BEST mini diagonal cutting pliers with a spring-loaded design and textured red grips, for trimming component leads and fine wire in electronics repair and DIY work. The compact jaw reaches into crowded boards. Non-insulated: disconnect power before use.",
   specs=[("Brand","BEST"),("Type","Diagonal cutter"),("Handle","Red, spring-loaded"),("Use","Electronics repair / DIY")]),
 P(slug="cutter-bst107f1", ali="1005013645029791", img="tool-cutter-bst107f1", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-107F1 Mini Electronics Cutter (Blue Handle)",
   now="2.78", was="4.03", save="31", sold="New", galn=6,
   short="Mini wire-cutting pliers with blue handle grips for electronic repair and DIY.",
   overview="BEST BST-107F1 mini electronics cutter with blue handle grips, for cleanly snipping component leads and thin wire in electronic repair and DIY projects. Lightweight for precise bench work.",
   specs=[("Brand","BEST"),("Model","BST-107F1"),("Type","Wire cutter"),("Handle","Blue"),("Use","Electronics repair / DIY")]),
 P(slug="blower-bst1888", ali="1005013613204343", img="tool-blower-bst1888", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-1888 Rubber Air Dust Blower",
   now="2.79", was="4.04", save="31", sold="New", galn=6,
   short="Manual squeeze air blower with metal nozzle for cleaning PCBs and parts.",
   overview="BEST BST-1888 rubber air dust blower with a metal nozzle, for blowing dust and debris off PCBs, connectors and components during electronics repair. Squeeze-operated, with no chemicals or power needed.",
   specs=[("Brand","BEST"),("Model","BST-1888"),("Type","Manual air blower"),("Nozzle","Metal"),("Use","PCB / electronics cleaning")]),
 P(slug="caliper-150mm", ali="1005013659723396", img="tool-caliper-150mm", cat="tool", badge="Tool",
   catlabel="Tool", title="Stainless Steel Digital Caliper 150mm",
   now="23.84", was="32.21", save="26", sold="New", galn=6,
   short="150mm stainless-steel digital caliper with LCD readout and protective case.",
   overview="A 150 mm (6-inch) stainless-steel digital caliper with an LCD readout, for measuring outside, inside and depth dimensions in industrial and workshop use. Supplied with a protective case.",
   specs=[("Range","0 - 150 mm (6 in)"),("Material","Stainless steel"),("Display","LCD digital"),("Package","Caliper + case"),("Use","Workshop measurement")]),
 P(slug="tip-refresher-bst5g", ali="1005013683946720", img="tool-tip-refresher-bst5g", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-5G Soldering Iron Tip Refresher",
   now="2.77", was="", save="", sold="New", galn=6,
   short="Tip refresher compound that removes oxide from soldering iron tips, in a compact jar.",
   overview="BEST BST-5G tip refresher compound for removing oxide from soldering iron tips and preparing them for re-tinning. Heat the tip to 300-360°C, dip it briefly into the compound, wipe it on brass wool or a sponge, then re-tin with solder. Supplied in a compact jar of about 35 × 27 mm.",
   specs=[("Brand","BEST"),("Model","BST-5G"),("Type","Tip refresher compound"),("Tip temperature","300 - 360°C"),("Jar size","Approx. 35 × 27 mm"),("Package","1 jar"),("Use","Soldering iron tip maintenance")]),
 P(slug="iron-cj126", ali="1005013863089245", img="tool-iron-cj126", cat="tool", badge="Tool",
   catlabel="Tool", title="CJ-126 30W Soldering Iron Kit (EU Plug)",
   now="5.25", was="8.07", save="35", sold="New", galn=6,
   short="30W, 220-240V soldering iron with five spare tips and a metal rest.",
   overview="The CJ-126 is a 30W corded soldering iron for PCB, wire and DIY repair work. It runs on 220-240V AC with an EU two-pin plug and comes with one fitted tip, five spare tips and a metal rest.",
   specs=[("Model","CJ-126"),("Power","30W"),("Voltage","220 - 240V AC"),("Plug","EU 2-pin"),("Package","Iron + 5 spare tips + metal rest")]),
 P(slug="iron-bst102c", ali="1005013773042410", img="tool-iron-bst102c", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-102C Adjustable Soldering Iron",
   now="12.08", was="17.51", save="31", sold="New", galn=6,
   short="Soldering iron with five temperature settings from 280 to 480°C, 60W or 90W.",
   overview="The BEST BST-102C soldering iron has an inline controller with five temperature settings: 280, 330, 380, 430 and 480°C. It comes in 60W and 90W versions for a 220V supply, with an EU plug and a foam grip. Check your supply voltage before use.",
   specs=[("Brand","BEST"),("Model","BST-102C"),("Power","60W / 90W"),("Voltage","220V"),("Tip temperature","280 - 480°C (5 settings)"),("Plug","EU 2-pin")]),
 P(slug="wick-cp-1m5", ali="1005013765615964", img="tool-wick-cp-1m5", cat="tool", badge="Tool",
   catlabel="Tool", title="Desoldering Wick CP Series 1.5 m",
   now="2.78", was="4.03", save="31", sold="New", galn=6,
   short="Flat copper braid for removing solder, five widths, 1.5 m roll.",
   overview="Flat woven copper braid for removing excess solder during PCB rework and electronics repair. The CP series comes in five widths from 1.5 to 3.5 mm (CP-1515 to CP-3515), with 1.5 m per roll in its own bag. One roll in the selected width.",
   specs=[("Model","CP-1515 / 2015 / 2515 / 3015 / 3515"),("Type","Desoldering braid"),("Width","1.5 / 2.0 / 2.5 / 3.0 / 3.5 mm"),("Length","1.5 m"),("Material","Copper"),("Package","1 roll (selected width)"),("Use","PCB rework & solder removal")]),
 P(slug="wick-braid-1m5", ali="1005013756889860", img="tool-wick-braid-1m5", cat="tool", badge="Tool",
   catlabel="Tool", title="Desoldering Wick Copper Braid 1.5 m",
   now="1.78", was="2.59", save="31", sold="New", galn=6,
   short="Copper braid solder remover on a compact reel, five widths, 1.5 m roll.",
   overview="Copper desoldering braid on a compact transparent reel, for clearing excess solder from pads and joints. Choose a width of 1.5, 2.0, 2.5, 3.0 or 3.5 mm; each roll is 1.5 m long. One roll in the selected width.",
   specs=[("Type","Desoldering braid"),("Width","1.5 / 2.0 / 2.5 / 3.0 / 3.5 mm"),("Length","1.5 m"),("Material","Copper"),("Package","1 roll (selected width)"),("Use","PCB rework & solder removal")]),
 P(slug="jumper-wire-002", ali="1005013850335195", img="tool-jumper-wire-002", cat="tool", badge="Tool",
   catlabel="Tool", title="Insulated Jumper Wire 0.02 mm, 40 m Reel",
   now="2.54", was="3.62", save="30", sold="New", galn=6,
   short="Ultra-fine insulated wire for phone motherboard and PCB trace repair.",
   overview="Insulated 0.02 mm jumper wire on a 40 m reel for repairing broken traces and pad connections on phone motherboards and other PCBs. Suited to fine soldering under a microscope or magnifier.",
   specs=[("Brand","MaYuan"),("Type","Insulated jumper wire"),("Diameter","0.02 mm"),("Length","40 m"),("Package","1 reel"),("Use","Phone motherboard & PCB repair")]),
 P(slug="mat-s120", ali="1005013871960712", img="tool-mat-s120", cat="tool", badge="Tool",
   catlabel="Tool", title="S120 Electronics Repair Mat 340 × 230 mm",
   now="3.49", was="5.38", save="35", sold="New", galn=6,
   short="Blue repair mat with parts storage trays and a molded ruler.",
   overview="The S120 is a 340 × 230 mm work mat for phone and PCB repair. Trays along the edges keep screws and small parts sorted, and a ruler scale is molded into the surface. Mat only; tools and parts are not included.",
   specs=[("Model","S120"),("Type","Repair mat"),("Size","340 × 230 mm"),("Colors","Blue"),("Use","Phone & PCB repair")]),
 P(slug="mat-s130", ali="1005013867900745", img="tool-mat-s130", cat="tool", badge="Tool",
   catlabel="Tool", title="S130 Silicone Repair Mat 350 × 250 mm",
   now="3.77", was="5.38", save="30", sold="New", galn=6,
   short="Blue silicone mat with numbered screw compartments and parts trays.",
   overview="The S130 is a 350 × 250 mm silicone work mat for phone and PCB repair. Numbered compartments keep screws in order during disassembly, and separate trays hold small parts. Mat only; tools and parts are not included.",
   specs=[("Model","S130"),("Type","Repair mat"),("Size","350 × 250 mm"),("Material","Silicone"),("Colors","Blue"),("Use","Phone & PCB repair")]),
 P(slug="mat-bst1", ali="1005013759858921", img="tool-mat-bst1", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-1 Magnetic Project Mat 30 × 25 cm",
   now="3.71", was="5.38", save="31", sold="New", galn=6,
   short="Magnetic grid mat that keeps screws in order during phone repair.",
   overview="The BEST BST-1 is a 30 × 25 cm magnetic work mat divided into a grid. Place screws and small metal parts by section so they stay in order while you take a device apart and put it back together. Mat only; tools and parts are not included.",
   specs=[("Brand","BEST"),("Model","BST-1"),("Type","Magnetic mat"),("Size","30 × 25 cm"),("Use","Phone & PCB repair")]),
 P(slug="holder-bst001d", ali="1005013726015935", img="tool-holder-bst001d", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-001D Adjustable PCB Holder",
   now="3.71", was="5.38", save="31", sold="New", galn=6,
   short="Adjustable PCB clamp on a metal base with eight shaped recesses.",
   overview="The BEST BST-001D holds small boards steady for soldering and phone motherboard repair. Its spring-loaded arm and sliding clamps adjust to the board, and a metal screw sets the position. The metal base has eight shaped recesses and four feet. Supplied as one holder in a retail box.",
   specs=[("Brand","BEST"),("Model","BST-001D"),("Type","Adjustable PCB holder"),("Base","Metal, eight shaped recesses"),("Package","PCB holder + retail box"),("Use","Phone motherboard & PCB repair")]),
 P(slug="holder-bst001c", ali="1005013725273525", img="tool-holder-bst001c", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-001C Adjustable PCB Holder",
   now="3.71", was="5.38", save="31", sold="New", galn=6,
   short="Adjustable PCB clamp on a gold-color metal base.",
   overview="The BEST BST-001C holds small boards steady for soldering and phone motherboard repair. Its spring-loaded arm and sliding clamps adjust to the board, and a metal screw sets the position. The metal base has a gold-color finish. Supplied as one holder in a retail box.",
   specs=[("Brand","BEST"),("Model","BST-001C"),("Type","Adjustable PCB holder"),("Base","Metal, gold color"),("Package","PCB holder + retail box"),("Use","Phone motherboard & PCB repair")]),
 P(slug="holder-m001", ali="1005013738256549", img="tool-holder-m001", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST M001 Adjustable PCB Holder",
   now="2.28", was="3.30", save="31", sold="New", galn=6,
   short="Adjustable PCB clamp on a green metal base with mounting holes.",
   overview="The BEST M001 holds small boards steady for soldering and phone motherboard repair. Its spring-loaded arm and sliding clamps adjust to the board, and a metal screw sets the position. The green metal base has mounting holes. Supplied as one holder in a retail box.",
   specs=[("Brand","BEST"),("Model","M001"),("Type","Adjustable PCB holder"),("Base","Metal, green"),("Package","PCB holder + retail box"),("Use","Phone motherboard & PCB repair")]),
 P(slug="holder-m001a", ali="1005013724619494", img="tool-holder-m001a", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST M001A Adjustable PCB Holder",
   now="2.88", was="4.18", save="31", sold="New", galn=6,
   short="Adjustable PCB clamp on a stainless-steel base with mounting holes.",
   overview="The BEST M001A holds small boards steady for soldering and phone motherboard repair. Its spring-loaded arm and sliding clamps adjust to the board, and an adjustment knob sets the position. The stainless-steel base has mounting holes. Supplied as one holder in a retail box.",
   specs=[("Brand","BEST"),("Model","M001A"),("Type","Adjustable PCB holder"),("Base","Stainless steel"),("Package","PCB holder + retail box"),("Use","Phone motherboard & PCB repair")]),
 P(slug="tweezers-vetus-esd", ali="1005013751606184", img="tool-tweezers-vetus-esd", cat="tool", badge="Tool",
   catlabel="Tool", title="VETUS ESD Precision Tweezers (ESD-10 to ESD-17)",
   now="3.71", was="5.38", save="31", sold="New", galn=6,
   short="Anti-static, antimagnetic tweezers in eight models, sold individually.",
   overview="VETUS ESD tweezers for handling small components in PCB assembly and electronics repair. The eight models, ESD-10 to ESD-17, cover straight, flat, curved and angled tips and are about 110 to 140 mm long. Sold individually; tell us the model you need.",
   specs=[("Brand","VETUS"),("Model","ESD-10 / 11 / 12 / 13 / 14 / 15 / 16 / 17"),("Type","Anti-static, antimagnetic tweezers"),("Tips","Straight / flat / curved / angled"),("Length","110 - 140 mm"),("Package","1 pc (selected model)")]),
 P(slug="tweezers-bst-c", ali="1005013746232080", img="tool-tweezers-bst-c", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST Precision Tweezers (BST-10C to BST-17C)",
   now="2.62", was="4.44", save="41", sold="New", galn=6,
   short="Stainless-steel tweezers in eight models and colors, sold individually.",
   overview="BEST stainless-steel precision tweezers for electronics, PCB assembly and other small parts. The eight models, BST-10C to BST-17C, cover straight, flat, curved and offset tips, each in its own color. Sold individually; tell us the model you need.",
   specs=[("Brand","BEST"),("Model","BST-10C / 11C / 12C / 13C / 14C / 15C / 16C / 17C"),("Material","Stainless steel"),("Tips","Straight / flat / curved / offset"),("Package","1 pc (selected model)")]),
 P(slug="multimeter-dt9205m", ali="1005013732199551", img="tool-multimeter-dt9205m", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST DT-9205M Digital Multimeter",
   now="6.50", was="9.42", save="31", sold="1 sold", galn=6,
   short="LCD multimeter for voltage, current, resistance and capacitance, with leads and battery.",
   overview="The BEST DT-9205M measures AC and DC voltage and current, resistance and capacitance, and tests diodes, continuity and transistors (hFE). It has a large LCD, a manual range dial and auto power off. Supplied with a pair of test leads and a 9V battery.",
   specs=[("Brand","BEST"),("Model","DT-9205M"),("Type","Digital multimeter"),("Display","LCD"),("Measures","Voltage / current / resistance / capacitance"),("Package","Multimeter + test leads + 9V battery")]),
 P(slug="test-leads-bst050jp", ali="1005013748805853", img="tool-test-leads-bst050jp", cat="tool", badge="Tool",
   catlabel="Tool", title="BEST BST-050-JP Multimeter Test Leads",
   now="9.29", was="13.47", save="31", sold="New", galn=6,
   short="Fine 0.1 mm needle probes on silicone cable, one red and black pair.",
   overview="BEST BST-050-JP test leads have fine, replaceable needle probes for reaching small test points on PCBs. The silicone cable is about 76 cm long and ends in right-angle banana plugs. Supplied as one red and one black lead with protective caps; the multimeter is not included.",
   specs=[("Brand","BEST"),("Model","BST-050-JP"),("Type","Multimeter test leads"),("Tip diameter","0.1 mm"),("Cable length","76 cm (30 in)"),("Package","1 red + 1 black lead")]),
]

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>@@TITLE@@ — Daisysource Electronics Soldering Materials</title>
<meta name="description" content="@@SHORT@@">
<link rel="canonical" href="https://daisysource.vip/tools/p/@@SLUG@@/">
<meta name="theme-color" content="#14161a">
<link rel="icon" type="image/svg+xml" href="/assets/logo-a-icon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>
  :root { --bg:#eef0f2; --surface:#fff; --ink:#15181d; --ink-soft:#596273; --line:#d9dde3; --graphite:#14161a; --amber:#ef6a24; --amber-deep:#d2520f; --ok:#15a35b; --disp:"Space Grotesk",system-ui,sans-serif; --sans:"Inter",system-ui,sans-serif; --mono:"JetBrains Mono",ui-monospace,monospace; }
  @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg:#0f1114; --surface:#171a1f; --ink:#e9edf2; --ink-soft:#9aa3b2; --line:#272b33; } }
  :root[data-theme="dark"] { --bg:#0f1114; --surface:#171a1f; --ink:#e9edf2; --ink-soft:#9aa3b2; --line:#272b33; }
  * { box-sizing:border-box; margin:0; padding:0; }
  body { background:var(--bg); color:var(--ink); font-family:var(--sans); font-size:16px; line-height:1.6; -webkit-font-smoothing:antialiased; }
  .wrap { width:min(1180px,92vw); margin:0 auto; }
  a { color:inherit; text-decoration:none; }
  h1,h2,h3 { font-family:var(--disp); font-weight:600; line-height:1.15; letter-spacing:-.01em; }
  .mono { font-family:var(--mono); }
  .hazard { height:5px; background:repeating-linear-gradient(135deg,var(--amber) 0 16px,var(--graphite) 16px 32px); }
  header { background:color-mix(in srgb,var(--bg) 90%,transparent); backdrop-filter:blur(12px); border-bottom:1px solid var(--line); position:sticky; top:0; z-index:50; }
  .nav { display:flex; align-items:center; justify-content:space-between; height:64px; gap:18px; }
  .brand { display:flex; align-items:center; gap:11px; }
  .brand .mark { width:30px; height:30px; border-radius:8px; background:var(--graphite); display:grid; place-items:center; color:var(--amber); flex:none; }
  .brand b { font-family:var(--disp); font-size:17px; font-weight:700; letter-spacing:-.02em; display:block; line-height:1.05; }
  .brand small { font-size:11px; letter-spacing:.14em; text-transform:uppercase; color:var(--ink-soft); font-weight:600; }
  .nav-links { display:flex; gap:24px; font-size:14.5px; font-weight:600; }
  .nav-links a { color:var(--ink-soft); } .nav-links a:hover { color:var(--amber); }
  .nav-back { font-size:13px; color:var(--ink-soft); } .nav-back:hover { color:var(--ink); }
  @media (max-width:820px) { .nav-links { display:none; } }
  .crumb { font-family:var(--mono); font-size:12.5px; color:var(--ink-soft); padding:22px 0 6px; }
  .crumb a:hover { color:var(--amber); }
  .top { display:grid; grid-template-columns:1fr 1fr; gap:38px; padding:12px 0 46px; }
  @media (max-width:820px) { .top { grid-template-columns:1fr; gap:26px; } }
  .gal .main { background:#fff; border:1px solid var(--line); border-radius:14px; aspect-ratio:1/1; display:grid; place-items:center; overflow:hidden; }
  .gal .main img { width:100%; height:100%; object-fit:contain; padding:18px; }
  .thumbs { display:flex; gap:9px; margin-top:12px; flex-wrap:wrap; }
  .thumbs button { width:62px; height:62px; border:1px solid var(--line); border-radius:9px; background:#fff; padding:4px; cursor:pointer; overflow:hidden; }
  .thumbs button.active { border-color:var(--amber); }
  .thumbs img { width:100%; height:100%; object-fit:contain; }
  .cat { font-family:var(--mono); font-size:11px; text-transform:uppercase; letter-spacing:.08em; background:var(--graphite); color:#fff; padding:5px 10px; border-radius:6px; display:inline-block; }
  .info h1 { font-size:clamp(24px,3.4vw,33px); margin:14px 0 10px; }
  .meta { display:flex; gap:14px; align-items:center; font-family:var(--mono); font-size:12.5px; color:var(--ink-soft); }
  .meta .sold { color:var(--ok); font-weight:700; }
  .price { display:flex; align-items:baseline; gap:12px; margin:20px 0; padding:18px 0; border-top:1px solid var(--line); border-bottom:1px solid var(--line); }
  .price .now { font-family:var(--disp); font-size:38px; font-weight:700; color:var(--amber-deep); }
  .price .was { font-size:16px; color:var(--ink-soft); text-decoration:line-through; }
  .price .save { font-family:var(--mono); font-size:12px; font-weight:700; color:var(--ok); background:rgba(21,163,91,.12); padding:4px 9px; border-radius:6px; }
  .lede { color:var(--ink-soft); font-size:15.5px; }
  .acts { display:flex; gap:11px; margin:22px 0 12px; flex-wrap:wrap; }
  .btn { display:inline-flex; align-items:center; gap:8px; padding:14px 22px; border-radius:9px; font-family:var(--disp); font-weight:700; font-size:15px; transition:transform .18s; }
  .btn:hover { transform:translateY(-2px); }
  .btn-wa { background:#25d366; color:#0a3d20; } .btn-am { background:var(--graphite); color:#fff; }
  .cta { display:inline-flex; flex-direction:column; max-width:100%; margin:22px 0 12px; }
  .cta .acts { margin:0 0 11px; }
  .btn-buy { justify-content:center; background:#e11d2e; color:#fff; letter-spacing:.06em; }
  .btn-buy:hover { background:#c4121f; }
  .note { font-family:var(--mono); font-size:12px; color:var(--ink-soft); }
  section.block { padding:40px 0; border-top:1px solid var(--line); }
  section.block h2 { font-size:24px; margin-bottom:18px; }
  .overview { max-width:70ch; color:var(--ink); font-size:16px; }
  table.specs { width:100%; max-width:640px; border-collapse:collapse; font-size:14.5px; }
  table.specs td { padding:11px 14px; border:1px solid var(--line); }
  table.specs td:first-child { font-family:var(--mono); font-size:12.5px; color:var(--ink-soft); width:40%; background:color-mix(in srgb,var(--ink) 3%,transparent); }
  .detail-imgs { display:flex; flex-direction:column; gap:14px; max-width:820px; margin:0 auto; }
  .detail-imgs img { width:100%; border:1px solid var(--line); border-radius:12px; background:#fff; }
  .band { background:var(--graphite); color:#eef1f5; padding:54px 0; margin-top:10px; }
  .band .wrap { display:flex; justify-content:space-between; align-items:center; gap:24px; flex-wrap:wrap; }
  .band h2 { color:#fff; font-size:clamp(22px,3vw,30px); max-width:20ch; }
  .band .mono { color:var(--amber); font-size:14px; margin-top:8px; }
  footer { background:var(--bg); border-top:1px solid var(--line); padding:34px 0; }
  .foot { display:flex; justify-content:space-between; gap:16px; flex-wrap:wrap; font-size:13.5px; color:var(--ink-soft); }
  .foot a:hover { color:var(--amber); }
  .disc { font-family:var(--mono); font-size:12px; color:var(--ink-soft); opacity:.8; margin-top:14px; }
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
  <path id="petal" d="M0,-11 C4.5,-16 5.5,-30 0.5,-41 C-5,-31 -4.5,-16 0,-11 Z"/>
  <g id="daisy"><use href="#petal"/><use href="#petal" transform="rotate(30)"/><use href="#petal" transform="rotate(60)"/><use href="#petal" transform="rotate(90)"/><use href="#petal" transform="rotate(120)"/><use href="#petal" transform="rotate(150)"/><use href="#petal" transform="rotate(180)"/><use href="#petal" transform="rotate(210)"/><use href="#petal" transform="rotate(240)"/><use href="#petal" transform="rotate(270)"/><use href="#petal" transform="rotate(300)"/><use href="#petal" transform="rotate(330)"/></g>
</defs></svg>
<div class="hazard"></div>
<header><div class="wrap nav">
  <a class="brand" href="/"><span class="mark"><svg width="18" height="18" viewBox="-46 -46 92 92"><use href="#daisy" fill="currentColor"/><circle r="8" fill="#ef6a24"/></svg></span><span><b>Daisysource</b><small>Electronics Soldering Materials</small></span></a>
  <nav class="nav-links"><a href="/tools/">Electronics Soldering Materials</a><a href="/lashes/">Beauty &amp; Lashes</a><a href="#contact">Contact</a></nav>
  <a class="nav-back" href="/tools/">← Catalog</a>
</div></header>

<div class="wrap">
  <div class="crumb"><a href="/tools/">Electronics Soldering Materials</a> / <a href="/tools/#catalog">@@CAT@@</a> / @@TITLE@@</div>
  <div class="top">
    <div class="gal">
      <div class="main"><img id="mainimg" src="@@G1@@" alt="@@TITLE@@"></div>
      <div class="thumbs">@@THUMBS@@</div>
    </div>
    <div class="info">
      <span class="cat">@@CAT@@</span>
      <h1>@@TITLE@@</h1>
      <div class="meta"><span class="sold">@@SOLD@@</span><span>·</span><span>Factory-direct · wholesale</span></div>
      <div class="price"><span class="now">$@@NOW@@</span><span class="was">$@@WAS@@</span><span class="save">-@@SAVE@@%</span></div>
      <p class="lede">@@SHORT@@</p>
      <div class="cta">
        <div class="acts">
          <a class="btn btn-wa" href="https://wa.me/@@WA@@?text=Inquiry%3A%20@@Q@@" target="_blank" rel="noopener">WhatsApp inquiry</a>
          <a class="btn btn-am" href="mailto:@@EMAIL@@?subject=Inquiry%3A%20@@Q@@">Email us</a>
        </div>
        <a class="btn btn-buy" href="@@STORE@@" target="_blank" rel="noopener">BUY NOW</a>
      </div>
      <p class="note">// Retail: buy direct on our AliExpress store. Wholesale: contact us for a quote. Prices shown are for reference.</p>
    </div>
  </div>
</div>

<div class="wrap">
  <section class="block"><h2>Product overview</h2><p class="overview">@@OVERVIEW@@</p></section>
  <section class="block"><h2>Specifications</h2><table class="specs">@@SPECROWS@@</table></section>
  <section class="block"><h2>Product gallery</h2><div class="detail-imgs">@@DETAILIMGS@@</div></section>
</div>

<section class="band" id="contact"><div class="wrap">
  <div><h2>Interested in this item?</h2><p style="color:#b4bcc8;margin-top:8px">Ask for a wholesale quote — email or WhatsApp only.</p><div class="mono">@@EMAIL@@</div></div>
  <div class="acts">
    <a class="btn btn-wa" href="https://wa.me/@@WA@@?text=Inquiry%3A%20@@Q@@" target="_blank" rel="noopener">WhatsApp us</a>
    <a class="btn btn-am" style="background:var(--amber);color:#fff" href="mailto:@@EMAIL@@?subject=Inquiry%3A%20@@Q@@">Email us</a>
  </div>
</div></section>

<footer><div class="wrap">
  <div class="foot"><span>© 2026 Daisysource · Electronics Soldering Materials</span><span><a href="/tools/">← Back to catalog</a> &nbsp;·&nbsp; <a href="/">Daisysource</a> &nbsp;·&nbsp; <a href="/privacy/">Privacy Policy</a></span></div>
  <p class="disc">// Product specs and reference pricing are indicative and subject to confirmation on inquiry. Images for reference.</p>
</div></footer>
<script>
  var mi=document.getElementById('mainimg');
  document.querySelectorAll('.thumbs button').forEach(function(b){
    b.addEventListener('click',function(){
      document.querySelectorAll('.thumbs button').forEach(function(x){x.classList.remove('active');});
      b.classList.add('active'); mi.src=b.getAttribute('data-src');
    });
  });
</script>
</body>
</html>
"""


def _load(name):
    p = os.path.join(I18N, name)
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def apply_table(html, table, code):
    for en, vals in sorted(table.items(), key=lambda kv: len(kv[0]), reverse=True):
        tr = vals.get(code)
        if tr:
            html = html.replace(en, tr)
    return html


# "N sold" badge, for any N (counts change on every store sync).
# Same word list as i18n/build.py.
SOLD_WORD = {"es": "vendidos", "pt": "vendidos", "fr": "vendus", "ja": "販売",
             "ko": "판매", "id": "terjual", "ar": "مُباع"}


def localize_sold(html, code):
    word = SOLD_WORD.get(code)
    if not word:
        return html
    return re.sub(r'<span class="sold">([\d,]+) sold</span>',
                  lambda m: '<span class="sold">%s %s</span>' % (m.group(1), word), html)


def relink_detail(html, code):
    html = html.replace('href="/tools/', 'href="/%s/tools/' % code)
    html = html.replace('href="/lashes/', 'href="/%s/lashes/' % code)
    html = html.replace('href="/"', 'href="/%s/"' % code)
    return html


def head_block(slug, cur):
    def url(c):
        pre = "" if c == "en" else "/" + c
        return "%s%s/tools/p/%s/" % (BASE, pre, slug)
    lines = ['<link rel="canonical" href="%s">' % url(cur),
             '<link rel="alternate" hreflang="x-default" href="%s">' % url("en")]
    for c in ALL_CODES:
        lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (c, url(c)))
    return "\n".join(lines)


def esc(s):
    return _html.escape(s, quote=True)


def _write(d, html):
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def gen():
    for p in PRODUCTS:
        slug, title = p["slug"], p["title"]
        gbase = "/assets/tools/gallery/" + slug
        imgs = [gbase + "/g%d.webp" % i for i in range(1, p["galn"] + 1)]
        thumbs = "".join(
            '<button class="%s" data-src="%s"><img src="%s" alt="view %d"></button>'
            % ("active" if i == 0 else "", u, u, i + 1) for i, u in enumerate(imgs))
        detailimgs = "".join('<img src="%s" alt="%s detail %d" loading="lazy">' % (u, esc(title), i + 1) for i, u in enumerate(imgs))
        specrows = "".join("<tr><td>%s</td><td>%s</td></tr>" % (esc(k), esc(v)) for k, v in p["specs"])
        repl = {
            "@@SLUG@@": slug, "@@CAT@@": esc(p["catlabel"]), "@@TITLE@@": esc(title),
            "@@NOW@@": p["now"], "@@WAS@@": p["was"], "@@SAVE@@": p["save"], "@@SOLD@@": esc(p["sold"]),
            "@@SHORT@@": esc(p["short"]), "@@OVERVIEW@@": esc(p["overview"]),
            "@@G1@@": imgs[0], "@@THUMBS@@": thumbs, "@@DETAILIMGS@@": detailimgs, "@@SPECROWS@@": specrows,
            "@@WA@@": WA, "@@EMAIL@@": EMAIL, "@@STORE@@": STORE, "@@Q@@": urllib.parse.quote(title),
        }
        page = PAGE
        for k, v in repl.items():
            page = page.replace(k, v)
        page = page.replace('<span class="was">$</span><span class="save">-%</span>', "")  # no list price -> show current price only
        page_en = page.replace(
            '<link rel="canonical" href="%s/tools/p/%s/">' % (BASE, slug),
            head_block(slug, "en"), 1)
        _write(os.path.join(ROOT, "tools", "p", slug), page_en)
        for code, direction in LANGS:
            h = page
            h = apply_table(h, NAV, code)
            h = apply_table(h, TOOLS, code)
            h = apply_table(h, DETAIL, code)
            h = localize_sold(h, code)
            if direction == "rtl":
                h = h.replace('<html lang="en">', '<html lang="%s" dir="rtl">' % code, 1)
            else:
                h = h.replace('<html lang="en">', '<html lang="%s">' % code, 1)
            h = relink_detail(h, code)
            h = h.replace(
                '<link rel="canonical" href="%s/tools/p/%s/">' % (BASE, slug),
                head_block(slug, code), 1)
            if direction == "rtl":
                h = h.replace("</head>", RTL_CSS + "</head>", 1)
            _write(os.path.join(ROOT, code, "tools", "p", slug), h)
    print("generated detail pages (en + %d langs) for %d products" % (len(LANGS), len(PRODUCTS)))


def _card(p):
    q = urllib.parse.quote(p["title"])
    sold = ('<span class="sold">%s</span>' % esc(p["sold"])) if "sold" in p["sold"] else ""
    return ((
        '      <article class="card" data-cat="%s">\n'
        '        <a class="ph" href="/tools/p/%s/" aria-label="View details"><span class="cat">%s</span>%s<img src="/assets/tools/%s.webp" alt="%s" loading="lazy"></a>\n'
        '        <div class="body">\n'
        '          <h3><a href="/tools/p/%s/">%s</a></h3>\n'
        '          <p class="desc">%s</p>\n'
        '          <div class="price"><span class="now">$%s</span><span class="was">$%s</span><span class="save">-%s%%</span></div>\n'
        '          <div class="acts"><a class="wa" href="https://wa.me/%s?text=Inquiry%%3A%%20%s" target="_blank" rel="noopener">WhatsApp</a><a class="em" href="mailto:%s?subject=Inquiry%%3A%%20%s">Email</a></div>\n'
        '        </div>\n'
        '      </article>\n'
    ) % (p["cat"], p["slug"], esc(p["badge"]), sold, p["img"], esc(p["title"]),
         p["slug"], esc(p["title"]), esc(p["short"]), p["now"], p["was"], p["save"],
         WA, q, EMAIL, q)).replace('<span class="was">$</span><span class="save">-%</span>', "")


def build_grid():
    """Regenerate the filter bar + card grid inside tools/index.html."""
    path = os.path.join(ROOT, "tools", "index.html")
    with open(path, encoding="utf-8") as f:
        s = f.read()

    # filter bar
    counts = {k: sum(1 for p in PRODUCTS if p["cat"] == k) for k, _ in CATS}
    chips = ['    <span class="lab">Filter</span>',
             '    <button class="chip active" data-cat="all">All <span class="ct">%d</span></button>' % len(PRODUCTS)]
    for key, label in CATS:
        chips.append('    <button class="chip" data-cat="%s">%s <span class="ct">%d</span></button>'
                     % (key, label, counts[key]))
    filters_html = ('<div class="wrap filters" id="filters">\n' + "\n".join(chips) + "\n  </div>")
    s = re.sub(r'<div class="wrap filters" id="filters">.*?</div>', lambda m: filters_html, s, count=1, flags=re.S)

    # card grid (everything between grid open and the empty-state div)
    cards = "".join(_card(p) for p in PRODUCTS)
    start = s.index('<div class="grid" id="grid">')
    empty = s.index('<div class="empty"', start)
    new = '<div class="grid" id="grid">\n\n' + cards + '\n    </div>\n    '
    s = s[:start] + new + s[empty:]

    # card link styles (idempotent)
    if 'a.ph{display:block}' not in s:
        s = s.replace('</style>', '  a.ph{display:block} .card h3 a{color:inherit} .card h3 a:hover{color:var(--amber-deep)}\n</style>', 1)

    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("rebuilt catalog grid: %d cards, counts %s" % (len(PRODUCTS), counts))


if __name__ == "__main__":
    NAV = _load("translations_nav.json")
    TOOLS = _load("translations_tools.json")
    DETAIL = _load("translations_detail.json")
    build_grid()
    gen()
