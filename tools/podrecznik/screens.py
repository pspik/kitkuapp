from base import page
T = lambda n: f' data-tap="{n}"'
AV = lambda l, c, s=44: f'<div class="av" style="background:{c};width:{s}px;height:{s}px;font-size:{s*0.42:.0f}px">{l}</div>'
M, P, L = ("M", "#6B4BA6"), ("P", "#A4460C"), ("L", "#0F6E8C")

PHOTO = {"Mruczek": ("pets/mruczek.jpg", "#6B4BA6"), "Pestka": ("pets/pestka.jpg", "#A4460C"), "Luna": ("pets/luna.jpg", "#0F6E8C")}
IMGBASE = "file:///home/claude/kitkuapp/podrecznik/img/"
def petchips(sel, names=("Mruczek", "Pestka", "Luna"), tap=""):
    out = []
    for n in names:
        img, c = PHOTO[n]; on = n == sel
        bg = c if on else c + "29"
        out.append(f'<span style="display:inline-flex;align-items:center;gap:6px;padding:4px 10px 4px 4px;border-radius:999px;background:{bg};color:{"#fff" if on else "#16201C"};font-weight:600;font-size:14px"><img src="{IMGBASE}{img}" style="width:28px;height:28px;border-radius:50%"> {n}</span>')
    return f'<div style="display:flex;gap:6px;margin:8px 0;flex-wrap:wrap"{tap}>' + "".join(out) + "</div>"
def petcard(n, sub):
    img, c = PHOTO[n]
    return f'<div class="card" style="display:flex;align-items:center;gap:12px;padding:10px 12px"><img src="{IMGBASE}{img}" style="width:52px;height:52px;border-radius:50%"><div><div class="b" style="font-size:22px">{n}</div><div class="mut sm">{sub}</div></div></div>'
def stabs(active):
    t = [("🔔", "Powiadomienia"), ("💾", "Kopia"), ("👥", "Współpraca"), ("📱", "Aplikacja")]
    return '<div style="display:flex;border-bottom:1px solid #DDE3E0;margin:6px -16px 8px">' + "".join(
        f'<div style="flex:1;text-align:center;padding:6px 0 7px;font-size:12px;{"color:#0F6B5C;font-weight:600;border-bottom:2.5px solid #0F6B5C" if n == active else "color:#56635D"}"><div style="font-size:17px">{i}</div>{n}</div>' for i, n in t) + "</div>"
S = []

# 1. Pulpit
S.append(("pulpit", "Pulpit", "Pulpit to ekran startowy. Od razu widać, które zwierzaki wymagają uwagi, co trzeba zrobić i co czeka w kalendarzu.", page(f'''
<div class="pad">
 <div class="row"><div class="h1 grow">KitkuApp</div><span style="width:30px;height:30px;border-radius:15px;border:1.5px solid #0F6B5C;color:#0F6B5C;font-weight:700;display:inline-flex;align-items:center;justify-content:center;margin-right:10px"{T(8)}>?</span><span class="tb" style="font-size:20px"{T(1)}>⚙️</span></div>
 <div class="mut">poniedziałek, 23 listopada 2026</div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px">
  <div class="card" style="padding:10px;margin:0"{T(2)}><div class="row">{AV(*M,22)}<span class="b">Mruczek</span></div><div class="mut sm" style="margin:4px 0">8 lat 6 mies.</div><span class="pill over">Zaległe: 2</span></div>
  <div class="card" style="padding:10px;margin:0"><div class="row">{AV(*P,22)}<span class="b">Pestka</span></div><div class="mut sm" style="margin:4px 0">4 lata</div><span class="pill over">Zaległe: 1</span></div>
  <div class="card" style="padding:10px;margin:0"><div class="row">{AV(*L,22)}<span class="b">Luna</span></div><div class="mut sm" style="margin:4px 0">2 lata 3 mies.</div><span class="pill ok">OK</span></div>
 </div>
 <h2>Wymaga uwagi <span class="mut">2 pozycje</span></h2>
 <div class="card"><div class="row" style="align-items:flex-start">{AV(*M)}<div class="grow"><div class="b">Morfologia krwi</div><div class="mut">Ostatnio 02.05.2026 · co 6 mies.</div>
  <div class="row" style="margin-top:8px"><span class="btn o"{T(7)}>Przesuń</span><span style="font-size:18px;color:#56635D;margin-left:14px"{T(9)}>🔕</span></div></div><span class="pill over">po terminie</span></div></div>
 <div class="card"><div class="row" style="align-items:flex-start">{AV(*M)}<div class="grow"><div class="b">Kończy się Gastricaid – zapas na 5 dni</div><div class="mut">Zostało 22,5 ml · 4,5 ml dziennie · Mruczek, Pestka</div>
  <div class="row" style="margin-top:8px"><span class="btn"{T(5)}>Leki</span></div></div><span class="pill soon">wkrótce</span></div></div>
 <h2>▾ Przypomnienia jednorazowe <span class="tb" style="font-size:14px"{T(4)}>+ Przypomnienie</span></h2>
 <div class="card" style="padding:4px 12px"{T(3)}>
  <div class="row" style="align-items:flex-start;padding:8px 0;border-bottom:1px solid #EDF0EE">{AV(*P,32)}<div class="grow"><div class="b">Pestka: Kontrola USG</div><div class="mut sm">Zalecenie z wizyty 20.05.2026</div><div class="b sm" style="color:#C2410C">termin minął 20.11.2026</div><div class="row tb sm" style="gap:14px;margin-top:4px"><span>Zmień termin</span><span>Edytuj</span><span style="color:#C2410C">Usuń</span></div></div></div>
  <div class="row" style="align-items:flex-start;padding:8px 0;border-bottom:1px solid #EDF0EE">{AV(*M,32)}<div class="grow"><div class="b">Mruczek: mocz</div><div class="mut sm">Jednorazowe, dodane 01.11.2026</div><div class="b sm">termin 12.12.2026</div><div class="row tb sm" style="gap:14px;margin-top:4px"><span>Zmień termin</span><span>Edytuj</span><span style="color:#C2410C">Usuń</span></div></div></div>
  <div class="row" style="padding:8px 0"><span class="tb sm grow"{T(6)}>Pokaż wszystkie (4)</span><span class="mut sm">Zamknięte: 1</span></div></div>
</div>''', "Pulpit"), [
 (1, "Koło zębate otwiera <b>Ustawienia</b>: powiadomienia (co ile badać, kiedy przypominać, leki, dobrostan, zapasy), kopię zapasową, współpracę i kartę Aplikacja (wygląd, tryb grywalizacji, informacje)."),
 (2, "Kafelek zwierzaka otwiera jego <b>profil</b>. Kafelki są w kolejności ustawionej w karcie Zwierzaki. „Zaległe” to liczba badań po terminie."),
 (5, "Alert o kończącym się leku prowadzi do karty <b>Leki</b>, gdzie uzupełnisz zapas. „Uzupełnij wizytę” prowadzi do wizyty, która już się odbyła i czeka na wyniki."),
 (7, "<b>Przesuń</b> – przypomni o zaległym badaniu ponownie za 1, 2, 3 albo 6 miesięcy. Każdy zaległy termin można przesunąć raz; nowy wpis z tym badaniem liczy termin od nowa."),
 (9, "<b>Nie przypominaj</b> (przekreślony dzwonek): „Wyłącz dla zwierzaka” (np. gdy lekarz uznał badanie za zbędne; włączysz je w profilu w częstotliwości) albo „Ukryj do następnego terminu”. Zaraz potem można to cofnąć."),
 (3, "<b>Przypomnienia jednorazowe</b> – z zaleceń w wypisie, po wynikach poza normą albo własne. Widać te po terminie (na czerwono) i z najbliższych 30 dni. Przypomnienia z wypisu zamyka późniejszy wpis z tym badaniem; własne zamykasz sam, odhaczając je. Sekcję można zwinąć strzałką."),
 (4, "<b>+ Przypomnienie</b> – nowe przypomnienie dla zwierzaka: badania z listy (można kilka naraz, np. USG, morfologia, mocz), „Inne…” na coś spoza listy, i termin (data albo „za N miesięcy”). Ten sam formularz otwiera „+ Zadanie” w profilu."),
 (6, "<b>Pokaż wszystkie</b> rozwija pełną listę, także dalsze terminy. „Zamknięte” pokazuje przypomnienia już załatwione; można je stamtąd usunąć."),
 (8, "<b>?</b> włącza <b>tryb pomocy</b>. Przy elementach ekranu pojawiają się kółka „?”, a dotknięcie kółka pokazuje pod elementem krótkie objaśnienie. „Gotowe” albo „wstecz” wyłącza tryb. Znak „?” jest na każdej karcie i w profilu zwierzaka."),
]))

# 1b. Kalendarz (na Pulpicie)
days = ""
import calendar
for wk in calendar.Calendar(0).monthdayscalendar(2026, 11):
    for dd in wk:
        if dd == 0: days += "<div></div>"; continue
        mark = ""
        if dd in (2, 14): mark = '<i style="display:block;width:6px;height:6px;border-radius:50%;background:#0F6B5C;margin:2px auto 0"></i>'
        if dd == 20: mark = '<i style="display:block;width:8px;height:8px;border-radius:50%;border:2px solid #C2410C;margin:1px auto 0"></i>'
        st = "background:#0F6B5C;color:#fff;border-radius:50%;" if dd == 23 else ("background:#DCEBE7;border-radius:12px;" if dd == 14 else "")
        tap = T(3) if dd == 14 else ""
        days += f'<div style="text-align:center;padding:6px 0;{st}"{tap}>{dd}{mark}</div>'
S.append(("kalendarz", "Kalendarz", "Niżej na Pulpicie: wszystkie wizyty, badania, terminy i objawy w jednym miejscu.", page(f'''
<div class="pad"><h2 style="margin-top:4px">▾ Kalendarz</h2>
 {petchips(None, tap=T(1))}
 <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:8px"{T(5)}><span class="chip on">Wizyty i badania</span><span class="chip on">Terminy i przypomnienia</span><span class="chip">Objawy gastryczne</span><span class="chip">Objawy behawioralne</span></div>
 <div class="card"><div class="row"><span style="font-size:20px">‹</span><span class="grow" style="text-align:center;font-size:18px;font-weight:600"{T(2)}>Listopad 2026 ▾</span><span style="font-size:20px">›</span></div>
  <div style="display:grid;grid-template-columns:repeat(7,1fr);font-size:12px;color:#56635D;text-align:center;margin-top:8px"><div>pn</div><div>wt</div><div>śr</div><div>cz</div><div>pt</div><div>so</div><div>nd</div></div>
  <div style="display:grid;grid-template-columns:repeat(7,1fr);font-size:14px">{days}</div>
  <div class="row mut sm" style="margin-top:8px;gap:14px"><span>● wizyta lub badanie</span><span>○ termin lub przypomnienie</span></div></div>
 <h2 style="font-size:16px">14 listopada 2026</h2>
 <div class="card"{T(4)}><div class="row">{AV(*P,32)}<div class="grow"><div class="b">Szczepienie</div><div class="mut sm">Pestka · Wizyta</div></div></div></div>
</div>''', "Pulpit"), [
 (1, "Filtr zwierzaka – pokaż wszystkie albo tylko jednego."),
 (5, "Filtr rodzajów – wizyty i badania, terminy i przypomnienia, objawy gastryczne, objawy behawioralne. Można zaznaczyć kilka; działa na kropki i na listę pod kalendarzem. Pomiary domowe i kuweta nie trafiają do kalendarza."),
 (2, "Dotknij nazwy miesiąca, aby od razu <b>wybrać miesiąc i rok</b>. Strzałki przesuwają o miesiąc."),
 (3, "Dzień z kropką ma wpisy, kółko oznacza termin badania. Dotknięcie dnia pokazuje listę poniżej."),
 (4, "Dotknij wpisu, aby go otworzyć. Po powrocie kalendarz pokaże ten sam miesiąc i dzień."),
]))

# 2. Zwierzaki
def catcard(n, sub1, sub2, pill, cls, l, c, tap="", ptap=""):
    return f'''<div class="card" style="padding:14px"{tap}><div class="row"><div class="grow"><div class="b" style="font-size:18px">{n}</div><div class="mut">{sub1}</div><div class="mut">{sub2}</div><div style="margin-top:8px"><span class="pill {cls}">{pill}</span></div></div>
<div style="width:96px;height:96px;border-radius:16px;background:{c};color:#fff;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:600"{ptap}>{l}</div></div></div>'''
S.append(("zwierzaki", "Zwierzaki", "Lista wszystkich zwierzaków w ustawionej przez Ciebie kolejności.", page(f'''
<div class="pad"><div class="row"><div class="h1 grow">Zwierzaki</div><span class="btn"{T(3)}>+ Zwierzak</span></div>
 {catcard("Mruczek", "8 lat 6 mies. · ur. 05.2018", "europejski · samiec kastrowany · rudy", "2 do zrobienia", "over", *M, T(1), T(2))}
 {catcard("Pestka", "4 lata · ur. 2022", "syberyjska · samica · szylkretowa", "1 do zrobienia", "over", *P)}
 {catcard("Luna", "2 lata 3 mies. · ur. 08.2024", "pies · beagle · samica", "Aktualne", "ok", *L)}
</div>''', "Zwierzaki"), [
 (1, "Dotknij zwierzaka, aby otworzyć jego <b>profil</b> z podsumowaniem zdrowia, dietą, terminami i historią. Kolejność ustawiasz sam: „Zmień kolejność” i strzałki ▲▼. Obowiązuje ona we wszystkich panelach."),
 (2, "Zdjęcie na liście jest tylko podglądem. Nowe <b>wgrasz i wykadrujesz</b> w profilu – dotknij tam zdjęcia."),
 (3, "<b>+ Zwierzak</b>: gatunek (kot albo pies), imię, data urodzenia (dokładna lub przybliżona), rasa, umaszczenie, waga, chip (jeśli nie masz numeru w książeczce, powinien mieć go weterynarz albo schronisko; weterynarz może też odczytać go czytnikiem). Opcjonalnie lekarz prowadzący z telefonem i ubezpieczenie. Dla psa aplikacja stosuje psie normy i przypomnienia."),
]))

# 3. Profil – góra
S.append(("profil", "Profil zwierzaka", "Najważniejsze informacje o zdrowiu jednego zwierzaka.", page(f'''
<div class="pad">
 <div class="top"><span class="back">←</span><span class="sp">Profil kota</span><span{T(1)}>✎</span></div>
 <div class="row" style="gap:16px">{AV("M", "#6B4BA6", 84)}<div><div class="h1" style="margin:0">Mruczek</div><div class="mut">europejski · samiec kastrowany · rudy</div><span class="btn o" style="display:inline-block;margin-top:6px;padding:4px 10px;font-size:12px"{T(18)}>📞 lek. wet. Anna Nowak</span></div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px">
  <div class="card" style="margin:0;background:#E7EBE9;border:0"><div class="mut sm">Wiek</div><div class="b">8 lat 6 mies.</div></div>
  <div class="card" style="margin:0;background:#E7EBE9;border:0"><div class="mut sm">Urodzony</div><div class="b">05.2018</div></div>
  <div class="card" style="margin:0;background:#E7EBE9;border:0"><div class="mut sm">Waga</div><div class="b">4,8 kg</div></div></div>
 <div class="btn o" style="display:block;text-align:center;margin-top:10px"{T(14)}>Eksportuj kartotekę do PDF</div>
 <div class="mut sm" style="text-align:center;margin-top:8px">&lt;&lt;&lt;&nbsp; Przesuń w bok, aby przejść do innego zwierzaka &nbsp;&gt;&gt;&gt;</div>
 <div{T(17)}><div style="display:flex;border-bottom:1px solid #DDE3E0;margin:6px -16px 8px"><div style="flex:1;text-align:center;padding:6px 0 7px;font-size:12px;color:#0F6B5C;font-weight:600;border-bottom:2.5px solid #0F6B5C"><div style="font-size:17px">♡</div>Stan zdrowia</div><div style="flex:1;text-align:center;padding:6px 0 7px;font-size:12px;color:#56635D"><div style="font-size:17px">🗓</div>Terminy i historia</div></div></div>
 <h2><span class="mut">▸</span> Pomiary domowe</h2>
 <div class="card"{T(12)}><div style="display:flex;gap:8px"><div style="flex:1;background:#0F6B5C;color:#fff;border-radius:16px;padding:10px 12px"><div class="b" style="font-size:16px">+ Kał</div><div class="sm" style="opacity:.85">dziś: 1 · ostatnio 7 h temu</div></div><div style="flex:1;background:#2F7FA6;color:#fff;border-radius:16px;padding:10px 12px"><div class="b" style="font-size:16px">+ Mocz</div><div class="sm" style="opacity:.85">dziś: 3</div><div class="sm" style="opacity:.75;font-size:11px">kliknięcie dodaje od razu +1 dziś, można cofnąć</div></div></div>
 <div class="row" style="margin:8px 0"{T(13)}><span class="btn o" style="flex:1;text-align:center">Statystyki</span><span class="btn o" style="flex:1;text-align:center">Inny dzień</span></div>
 <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px"><div style="border:1px solid #DDE3E0;border-radius:10px;height:46px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13px;line-height:15px;padding:0 4px">Oddechy w spoczynku</div><div style="border:1px solid #DDE3E0;border-radius:10px;height:46px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13px;line-height:15px;padding:0 4px">Ciśnienie skurczowe</div><div style="border:1px solid #DDE3E0;border-radius:10px;height:46px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13px;line-height:15px;padding:0 4px">Waga</div><div style="border:1px solid #DDE3E0;border-radius:10px;height:46px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13px;line-height:15px;padding:0 4px">FCEAI – formularz</div><div style="border:1px solid #DDE3E0;border-radius:10px;height:46px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13px;line-height:15px;padding:0 4px">FIBDAI – formularz</div><div style="border:1px solid #DDE3E0;border-radius:10px;height:46px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13px;line-height:15px;padding:0 4px">Zdjęcia zmian</div></div>
 <div class="mut sm" style="margin-top:8px">Pomiary domowe są na wykresach oznaczone fioletową kropką – odróżniają się od wyników od weterynarza i wpisów z wizyt.</div></div>
 <h2><span class="mut">▾</span> Stan zdrowia</h2>
 <div class="card"{T(2)}>
  <div class="row" style="align-items:flex-start;margin-bottom:8px"><span class="dot" style="background:#9A3412"></span><div class="grow"><div class="b">Biochemia krwi · 02.11.2026</div><div>podwyższone Kreatynina 2,3 mg/dl (norma 0,8–2,0), SDMA 18 µg/dl (norma 0–14).</div></div><span style="font-size:20px;color:#8A8F8C;align-self:center">›</span></div>
  <div class="row" style="align-items:flex-start"><span class="dot" style="background:#0F6B5C"></span><div>Badanie moczu, Morfologia krwi – w normie.</div></div>
  <div class="mut sm" style="margin-top:8px">Tworzone automatycznie z ostatnich wyników każdego badania.</div></div>
 <div class="card"{T(3)}><div class="row"><span class="b grow">Moje notatki</span>✎</div><div>Źle znosi transport – przed wizytą transporter z kocem.</div></div>
 <h2>Objawy gastryczne <span class="tb"{T(9)}>+ Objaw</span></h2>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">
  <div class="card" style="margin:0;padding:10px"><div class="mut sm">OD OSTATNIEJ BIEGUNKI</div><div class="b" style="font-size:20px">12 dni</div><div class="mut sm">ostatnio 16.11.2026</div></div>
  <div class="card" style="margin:0;padding:10px"><div class="mut sm">OD OSTATNICH WYMIOTÓW</div><div class="b" style="font-size:20px">3 dni</div><div class="mut sm">ostatnio 25.11.2026</div></div></div>
 <div class="card" style="margin-top:8px;border-left:4px solid #E08A1E"><div class="row"><span class="b grow">Wymioty (piana, kłak)</span><span class="pill soon">2 razy</span></div><div class="mut sm">25.11.2026 · Dni od ostatnich wymiotów: 21 (04.11.2026)</div><div style="margin-top:6px">Po szybkim zjedzeniu.</div>
  <div style="background:#DCEBE7;border-radius:10px;padding:8px 10px;margin-top:8px"><div class="mut sm">DODATKOWE INFORMACJE</div><div class="sm">Leki (ostatnie 2 tygodnie): od 18.11.2026 Gastricaid 1,5 ml</div><div class="sm">Dieta (ostatni miesiąc): bez zmian</div></div></div>
 <div class="card" style="margin-top:8px;border-left:4px solid #8B5A2B"><div class="row"><span class="b grow">Biegunka</span><span class="pill soon">2 razy</span></div><div class="mut sm">16.11.2026 · Dni od ostatniej biegunki: 17 (30.10.2026)</div></div>
 <div class="card" style="margin-top:8px"{T(11)}><div class="row"><span class="tb">‹</span><span class="b grow" style="text-align:center">Listopad 2026</span><span class="tb">›</span></div>
  <div style="display:grid;grid-template-columns:repeat(7,1fr);text-align:center;font-size:13px;gap:2px;margin-top:6px"><span></span><span></span><span></span><span></span><span></span><span></span><span style="padding:3px 0;border-radius:8px;">1<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">2<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">3<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">4<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#E08A1E"></i></span><span style="padding:3px 0;border-radius:8px;">5<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">6<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">7<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">8<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">9<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">10<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">11<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">12<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">13<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">14<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">15<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;background:#FBEFDF;">16<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#8B5A2B"></i></span><span style="padding:3px 0;border-radius:8px;">17<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">18<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">19<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">20<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#3A7CA5"></i></span><span style="padding:3px 0;border-radius:8px;">21<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">22<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">23<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">24<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;background:#FBEFDF;">25<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#E08A1E"></i></span><span style="padding:3px 0;border-radius:8px;">26<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">27<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;border:1.5px solid #0F6B5C;">28<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">29<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span><span style="padding:3px 0;border-radius:8px;">30<br><i style="display:inline-block;width:6px;height:6px;border-radius:50%;background:transparent"></i></span></div>
  <div class="mut sm" style="text-align:center;margin-top:6px">● biegunka · ● wymioty</div></div>
 <div class="tb" style="margin:2px 4px 0"{T(10)}>Historia objawów gastrycznych (4)</div>
 <h2>Objawy behawioralne <span class="tb">+ Objaw</span></h2>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px"{T(16)}><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #3A7CA5"><div class="b sm">+ Mocz poza kuwetą</div><div class="mut sm">ostatnio: 2 dni temu</div></div><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #8B5A2B"><div class="b sm">+ Kał poza kuwetą</div><div class="mut sm">ostatnio: nigdy</div></div><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #B07CC6"><div class="b sm">+ Znakowanie moczem</div><div class="mut sm">ostatnio: nigdy</div></div><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #E08A1E"><div class="b sm">+ Wylizywanie / wygryzanie</div><div class="mut sm">ostatnio: dziś</div></div><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #D9663F"><div class="b sm">+ Epizod falującej skóry</div><div class="mut sm">ostatnio: 5 dni temu</div></div><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #4E6A9C"><div class="b sm">+ Nocne miauczenie</div><div class="mut sm">ostatnio: wczoraj</div></div><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #D4537E"><div class="b sm">Ocena świądu</div><div class="mut sm">lizanie 4/10 · drapanie 1/10 · 3 dni temu</div></div><div class="card" style="margin:0;padding:8px 10px;border-left:4px solid #8A8F8C"><div class="b sm">+ Inne…</div><div class="mut sm">własny objaw</div></div></div>
 <h2>Dieta <span class="tb"{T(4)}>+ Dieta</span></h2>
 <div class="card"><div class="row"><span class="b grow">Karma nerkowa</span>✎</div><div class="mut sm">01.09.2026 – na stałe</div><div class="mut sm" style="margin-top:6px">Reakcja na dietę</div><div>Je chętnie, kreatynina stabilna.</div></div>
 <div class="tb" style="margin:2px 4px 0"{T(6)}>Archiwum diet (2)</div>
 <h2>Fizjoterapia <span class="tb"{T(7)}>+ Fizjoterapia</span></h2>
 <div class="card" style="margin-bottom:8px"><div class="row"><span class="b grow">Opis przypadku</span>✎</div><div style="margin-top:4px">Zwyrodnienie stawów biodrowych; cel: łatwiejsze wstawanie i wskakiwanie.</div></div>
 <div class="card"><div class="row"><span class="b grow">Hydroterapia</span>✎</div><div class="mut sm">10.11.2026 – 15.12.2026</div><div class="mut sm" style="margin-top:6px">Opis zabiegów i efekty</div><div>Bieżnia wodna 2× w tygodniu, lepiej wstaje.</div></div>
 <div class="btn o" style="display:block;text-align:center;margin-top:14px"{T(15)}>⇅ Kolejność i widoczność sekcji</div>''', "Zwierzaki"), [
 (1, "Ołówek otwiera <b>edycję danych</b> zwierzaka (imię, gatunek, data urodzenia, zdjęcie…) i usuwanie. Przed usunięciem aplikacja proponuje zapisać pełną kartotekę zwierzaka do osobnego pliku – żeby zachować informacje albo przekazać je nowej rodzinie (np. z domu tymczasowego); plik wczyta „Importuj zwierzęta”. Po przewinięciu profilu imię zwierzaka zostaje przypięte u góry ekranu."),
 (18, "<b>Lekarz prowadzący</b> – widać tylko po wpisaniu telefonu w edycji zwierzaka (każdy zwierzak może mieć innego lekarza). Dotknięcie otwiera wybieranie numeru. Ten sam numer ma przycisk „Zadzwoń” w „Wymaga uwagi” i trafia do kartoteki PDF."),
 (15, "<b>Kolejność i widoczność sekcji</b> (przycisk na dole zakładki „Stan zdrowia”) – strzałkami zmieniasz kolejność sekcji (Pomiary domowe, Stan zdrowia, Objawy gastryczne, Objawy behawioralne, Dieta, Fizjoterapia), polem wyboru ukrywasz te, których nie używasz. Ustawienie dotyczy wszystkich zwierzaków na tym telefonie i nie zmienia nic u współopiekunów."),
 (17, "<b>Zakładki profilu</b>: „Stan zdrowia” (pomiary domowe, stan zdrowia, objawy, dieta, fizjoterapia) i „Terminy i historia” (do zrobienia, terminy badań, historia). Po przewinięciu zakładki są przypięte pod imieniem zwierzaka. Wybrana zakładka zostaje przy przesunięciu do innego zwierzaka."),
 (16, "<b>Objawy behawioralne</b> – kafelki zdarzeń: dotknięcie otwiera krótki formularz (data i godzina ustawione na teraz, szczegóły zależne od rodzaju – miejsce, czas trwania, wyzwalacz, okolica ciała – i notatka; wszystko poza datą opcjonalne). Na górze „Od ostatniego epizodu” z rodzajem objawu. Przedostatni kafelek to „Ocena świądu” (0–10, u kota osobno lizanie i drapanie, u psa skala PVAS – wynik na wykresie w Pomiarach domowych), z ostatnim wynikiem. Pod kafelkami: ostatnie zdarzenia i liczba zdarzeń z 30 dni. Kafelek „Inne…” pozwala wpisać własny objaw – wcześniej wpisane są podpowiadane. „+ Objaw” w nagłówku otwiera listę wszystkich rodzajów; kafelki to szybkie skróty. „Rodzaje objawów na kafelkach…” (pod sekcją) ukrywa nieobserwowane. Zapis możesz od razu cofnąć. Pies ma własny zestaw: lizanie łap, drapanie się, potrząsanie głową, załatwianie się w domu, nocny niepokój, wycie przy rozłące. Dotknięcie zdarzenia na liście pozwala je poprawić albo usunąć."),
 (14, "<b>Eksportuj kartotekę do PDF</b> – plik dla nowego lekarza: dane podstawowe (z wagą i chipem), podsumowanie stanu zdrowia, notatki, dieta (obecna i zakończone w ostatnich 6 miesiącach), przyjmowane leki z porami i dawkami, zadania do zrobienia i zaplanowane wizyty, a z ostatnich 30 dni – kuweta (liczba wypróżnień, odstępy, ocena w skali Purina, krew i śluz, mocz) i objawy gastryczne z datami. Wybierasz miejsce zapisu, potem możesz plik wysłać (e-mail, komunikator) albo otworzyć."),
 (12, "<b>Pomiary domowe</b> (domyślnie zwinięta – dotknij nagłówka): „+ Kał” otwiera krótki formularz (godzina ustawiona na teraz, konsystencja w skali Purina 1–7 z krótkim opisem każdego typu – ideał to 2, norma 2–3, a 6–7 to biegunka i zapisze się też w objawach gastrycznych; krew/śluz); „+ Mocz” dolicza kolejne oddanie moczu w danym dniu, z opcją Cofnij. Przyciski pomiarów (oddechy, ciśnienie, tętno, temperatura ciała, waga, ocena bólu) otwierają okno z datą i wartością; FCEAI/CCECAI – także formularz opiekuna. FIBDAI (kot) i CIBDAI (pies) to formularze bez wyników badań: 6 pytań po 0–3 pkt (aktywność, apetyt, wymioty, konsystencja i częstość kału, utrata masy), z podpowiedziami z wpisów kału, wymiotów i wagi. Wymioty i biegunkę zapisujesz w Objawach gastrycznych. Sekcje profilu (poza „Do zrobienia” i „Terminami badań”) zwijasz strzałką ▾/▸ przy nagłówku; aplikacja pamięta to osobno dla każdego zwierzaka. Ostatni przycisk siatki, <b>Zdjęcia zmian</b>, otwiera galerię: zdjęcia skóry, rany lub innej zmiany na osi czasu, a w dniach z oceną świądu także jej wynik. Zdjęcia dodasz z galerii telefonu (data zdjęcia przypisze je do dnia) albo aparatem w aplikacji, który nakłada półprzezroczysty cień poprzedniego zdjęcia – łatwiej zrobić takie samo ujęcie. O dostęp do aparatu aplikacja pyta przy pierwszym „Zrób zdjęcie”. Zdjęcia z aparatu trafiają też do galerii telefonu (album „KitkuApp – zdjęcia zmian”). Zdjęcia można przypisać do miejsca (np. łapa przednia) i porównać dwa dni obok siebie albo suwakiem. Nie trafiają do kopii zapasowej ani do współpracy."),
 (13, "Ekran <b>Statystyki</b>: czas od ostatniego wypróżnienia, średni odstęp z 14 dni (z biegunek liczy się tylko pierwsza danego dnia), porównanie miesięcy, ostrzeżenie, gdy odstępy się wydłużają, i dziennik dni z czasem od poprzedniego wypróżnienia. Sekcja <b>Wykresy</b> ma trzy opcje: „Kał (odstęp w h)”, „Kał (skala Purina)” i „Mocz” (liczba oddań dziennie). „Inny dzień” – wpis kału albo moczu z wcześniejszego dnia."),
 (2, "<b>Stan zdrowia</b> tworzy się sam z najnowszego wyniku każdego badania: wyniki poza normą w podziale na „powyżej normy” i „poniżej normy”, każdy w osobnym wierszu z wartością i normą, na zielono badania w normie. Zalecenia typu „kontrola za 12 miesięcy” nie są liczone jako problem. Opis USG, echa serca (i innych badań opisowych) oceniasz przy imporcie lub w edycji wpisu: „Wynik prawidłowy? Tak” – badanie jest w normie; „Nie” – w Stanie zdrowia pokazują się wpisane przez Ciebie nieprawidłowości; bez wyboru aplikacja sama szuka nieprawidłowości we wnioskach. Pole „Notatki” pod oceną jest zawsze dostępne. Gdy badanie obejmuje kilka okolic (np. „USG jamy brzusznej, USG tarczycy”), każdą oceniasz osobno. Tak samo oceniasz histopatologię i cytologię – tu Stan zdrowia bierze pod uwagę tylko Twoją ocenę. Dotknij pozycji, aby otworzyć badanie."),
 (3, "<b>Moje notatki</b> – dotknij, aby dopisać własne uwagi."),
 (4, "<b>+ Dieta</b>: nazwa, od kiedy, do kiedy lub „na stałe” i reakcja na dietę. W profilu widać tylko trwające diety."),
 (6, "<b>Archiwum diet</b> (pod kartą diety) – zakończone diety (po dacie końca albo po „Zakończ dietę”)."),
 (9, "<b>+ Objaw</b>: data (domyślnie dziś), biegunka, wymioty lub zmiana apetytu (przy wymiotach także rodzaj: piana, trawa, po jedzeniu, przetrawione jedzenie, kłak lub inne; przy apetycie: brak, zmniejszony, zwiększony, wybredność lub inne), opcjonalnie <b>+ Zastosowano lek</b> z dawką (zapisze się jako lek podany jednorazowo w dniu objawu), ile razy i komentarz. Kolejny taki objaw z tego samego dnia dopisuje się do wspólnego wpisu – rośnie liczba, a rodzaje są w nawiasie. Biegunka dodaje też ocenę kału 7 w skali Purina. Aplikacja sama liczy dni od poprzedniego takiego objawu (biegunki od biegunki, wymioty od wymiotów) i dopisuje zmiany leków z ostatnich 2 tygodni oraz diety z ostatniego miesiąca. Ilość trafia na wykres w Pomiarach domowych, a objaw – do historii wpisów. Kafelki na górze pokazują, ile dni minęło od ostatniej biegunki i ostatnich wymiotów. Dotknięcie objawu na liście otwiera ten sam formularz do poprawki, z przyciskiem „Usuń”."),
 (11, "<b>Kalendarz</b> pokazuje kropkami dni z biegunką i wymiotami. Dotknij dnia, aby zobaczyć, co się wtedy działo; dotknięcie pozycji otwiera wpis."),
 (10, "W profilu widać ostatnie wymioty i ostatnią biegunkę; wcześniejsze są w <b>Historii objawów gastrycznych</b> – widocznej od razu pod objawami, z rodzajami do rozwinięcia. Dotknięcie objawu otwiera wpis, który można zmienić lub usunąć."),
 (7, "<b>Fizjoterapia</b> – na górze <b>Opis przypadku</b> (edytowalny jak „Moje notatki”, bez historii), pod nim zabiegi z okresem i opisem efektów, z własną historią (jak diety). Przesuń profil w lewo lub w prawo, aby przejść do kolejnego zwierzaka."),
]))

# 4. Historia
S.append(("historia", "Terminy i historia", "Druga zakładka profilu: zadania, terminy badań i pełna historia wizyt i badań.", page(f'''
<div class="pad">
<div style="display:flex;border-bottom:1px solid #DDE3E0;margin:6px -16px 8px"><div style="flex:1;text-align:center;padding:6px 0 7px;font-size:12px;color:#56635D"><div style="font-size:17px">♡</div>Stan zdrowia</div><div style="flex:1;text-align:center;padding:6px 0 7px;font-size:12px;color:#0F6B5C;font-weight:600;border-bottom:2.5px solid #0F6B5C"><div style="font-size:17px">🗓</div>Terminy i historia</div></div>
 <h2>Do zrobienia <span class="tb"{T(6)}>+ Zadanie</span></h2>
 <div class="card"><div class="row"><span style="width:16px;height:16px;border:2px solid #0F6B5C;border-radius:4px;margin-right:8px"></span><div class="grow"><div class="b">USG nerek</div><div class="mut sm">do 28.12.2026</div></div><span class="mut">×</span></div></div>
 <h2>Terminy badań</h2>
 <div class="card" style="padding:4px 12px">
  <div style="padding:8px 0;border-bottom:1px solid #EDF0EE"{T(7)}><div class="row"><span class="b grow">Morfologia krwi</span><span class="pill over">po terminie</span></div><div class="mut">Ostatnio 02.05.2026 · co 6 mies.</div><div class="bar"><i style="width:100%;background:#C2410C"></i></div></div>
  <div style="padding:8px 0;border-bottom:1px solid #EDF0EE"><div class="row"><span class="b grow">Pomiar ciśnienia</span><span class="pill soon">wkrótce</span></div><div class="mut">Ostatnio 30.05.2026 · co 6 mies.</div><div class="bar"><i style="width:85%;background:#CA8A04"></i></div></div>
  <div style="padding:8px 0"><div class="row"><span class="b grow">USG jamy brzusznej</span><span class="pill ok">w terminie</span></div><div class="mut">Ostatnio 10.03.2026 · co 12 mies.</div><div class="bar"><i style="width:60%;background:#0F6B5C"></i></div></div></div>

 <div class="row" style="margin:14px 0 10px"><span style="font-size:20px;font-weight:500">Historia</span>
  <div class="in grow" style="margin:0 0 0 8px;padding:10px;color:#56635D"{T(1)}>🔍 kreat</div></div>
 <div class="mut sm" style="margin-bottom:8px">Znaleziono: 3</div>
 <div class="card"{T(3)}><div class="row" style="align-items:flex-start"><div style="width:56px"><div class="b">02 lis</div><div class="mut">2026</div></div><div class="grow"><div class="b">Biochemia krwi, Profil nerkowy</div><div class="mut">Badanie · wiek 8 lat 6 mies.</div><div style="margin-top:6px"><span class="pill over">2 poza normą</span></div></div></div></div>
 <div class="card" style="border:2px solid #CA8A04"{T(5)}><div class="row" style="align-items:flex-start"><div style="width:56px"><div class="b">20 lis</div><div class="mut">2026</div></div><div class="grow"><div class="b">Kontrola nerek</div><div class="mut">Wizyta · wiek 8 lat 6 mies.</div></div></div>
  <div class="sm" style="color:#9A3412;margin-top:6px">Wizyta się odbyła – uzupełnij wyniki albo dodaj skan z tej wizyty.</div><div class="row" style="margin-top:6px"><span class="btn">Uzupełnij</span><span class="btn o">Dodaj skan</span></div></div>
 <div class="card"><div class="row" style="align-items:flex-start"><div style="width:56px"><div class="b">14 cze</div><div class="mut">2026</div></div><div class="grow"><div class="b">Kontrola nefrologiczna</div><div class="mut">Wizyta · wiek 8 lat 1 mies.</div></div></div></div>
 <div class="row" style="margin:10px 0"{T(4)}><div class="grow" style="height:1px;background:#CBD3CF"></div><span class="mut b" style="padding:0 10px">2025</span><div class="grow" style="height:1px;background:#CBD3CF"></div></div>
 <div class="card"><div class="row" style="align-items:flex-start"><div style="width:56px"><div class="b">18 lis</div><div class="mut">2025</div></div><div class="grow"><div class="b">Biochemia krwi</div><div class="mut">Badanie · wiek 7 lat 6 mies.</div><div style="margin-top:6px"><span class="pill over">1 poza normą</span></div></div></div></div>
</div>''', "Zwierzaki"), [
 (1, "<b>Szukaj</b> filtruje historię na bieżąco – w tytułach, opisach, interpretacjach i lekach. Polskie znaki nie mają znaczenia."),
 (3, "Dotknij wpisu, aby zobaczyć <b>szczegóły i wyniki</b>. Po cofnięciu wrócisz w to samo miejsce listy. Wizyty, badania i telefony z jednego dnia (np. wyniki krwi, karta wizyty i opis USG z osobnych plików) są w jednej karcie z liczbą wpisów – „Pokaż wpisy” rozwija listę, a dotknięcie wpisu otwiera go. Gdy w edycji zwierzaka wpiszesz <b>ubezpieczenie</b>, na górze tej zakładki pojawi się karta polisy: numer (dotknij, by skopiować), ważność i <b>Zgłoszenie z polisy</b>. W gotowym pliku załączniki są ponumerowane – na stronie tytułowej i w nagłówku na każdej stronie załącznika (z numerem strony). Kreator w 4 krokach składa jeden PDF: zdarzenie, wizyty z dokumentami, rachunki (zdjęcie, galeria, PDF) i inne dokumenty, opcjonalnie podsumowanie profilu. Zgłoszenia zostają w historii polisy – dotknij, by zmienić status (nowe, przyjęte, wypłacone)."),
 (4, "Kreska z rokiem oddziela wpisy z kolejnych lat."),
 (6, "<b>Do zrobienia</b> – zadania tego zwierzaka z datą (np. „USG, morfologia”, „kwas foliowy”). „+ Zadanie” otwiera ten sam formularz co przypomnienie na Pulpicie: badania z listy (można kilka) i „Inne…”. Dotknięcie zadania pozwala je zmienić, kwadrat odhacza je jako zrobione, × usuwa. Zadania nie zmieniają terminów badań; zaległe są też na Pulpicie."),
 (7, "Dotknięcie badania w <b>Terminach</b> otwiera okno: co ile badać tego zwierzaka (np. tarczyca co 6 miesięcy) albo „Nie dotyczy”, a także „Pokaż w historii” i „Dodaj wpis”. Zaplanowana wizyta jest widoczna przy każdym badaniu, które obejmuje."),
 (5, "Wizyta dodana wcześniej z datą w przyszłości, która już się odbyła, jest wyróżniona: <b>Uzupełnij</b> wpisuje wyniki ręcznie, <b>Dodaj skan</b> otwiera import – skan z tego dnia uzupełni ten wpis."),
]))

# 4b. Nowy wpis
S.append(("wpis-nowy", "Nowa wizyta", "Ręczne dodanie wizyty – z wynikami, które trafią na wykresy i do stanu zdrowia.", page(f'''
<div class="pad"><div class="top"><span class="back">←</span><span class="sp">Nowa wizyta</span><span class="tb">Zapisz</span></div>
 <div class="card" style="margin:0 0 8px;background:#E3EBFB;border:0;font-size:13px">Ten formularz służy do ręcznego wpisania informacji z wizyty u weterynarza (rozpoznanie, zalecenia, wyniki). Pomiary domowe dodawaj w profilu zwierzaka – przyciskami pomiarów domowych.</div>
 {petchips("Mruczek")}
 <div class="lab">Badania (resetują liczniki)</div>
 <div{T(1)}><div class="row" style="align-items:flex-start;margin-bottom:6px"><span class="mut sm" style="width:72px;padding-top:6px">Krew, mocz</span><div style="display:flex;gap:6px;flex-wrap:wrap;flex:1"><span class="chip">Morfologia</span><span class="chip on">✓ Biochemia</span><span class="chip">Tarczyca</span><span class="chip">Mocz</span></div></div>
 <div class="row" style="align-items:flex-start;margin-bottom:6px"><span class="mut sm" style="width:72px;padding-top:6px">Obrazowe</span><div style="display:flex;gap:6px;flex-wrap:wrap;flex:1"><span class="chip">USG</span><span class="chip">RTG</span><span class="chip">TK</span><span class="chip">Echo serca</span></div></div>
 <div class="row" style="align-items:flex-start"><span class="mut sm" style="width:72px;padding-top:6px">Wizyty</span><div style="display:flex;gap:6px;flex-wrap:wrap;flex:1"><span class="chip">Kontrola</span><span class="chip">Szczepienie</span><span class="chip">Zęby</span><span class="chip">Ciśnienie</span></div></div></div>
 <div class="in" style="margin-top:10px;color:#56635D">Tytuł</div>
 <div class="in" style="margin-top:8px">Kontrola nerek, apetyt dobry.</div>
 <div class="in" style="margin-top:8px"{T(2)}>Kontrola biochemii za 3 miesiące</div>
 <div class="hint" style="margin-top:6px">Przypomnienie: Kontrola biochemii za 3 miesiące (za 3 mies.)</div>
 <h2>Wyniki <span class="tb"{T(3)}>+ Dodaj wynik</span></h2>
 <div class="card"><div class="row"><div class="in grow" style="padding:8px"{T(4)}>Kreat</div><div class="in" style="width:70px;padding:8px;text-align:right">2,4</div><span class="hi" style="width:18px">↑</span><span style="color:#8A8F8C">🗑</span></div>
  <div style="margin-top:6px"><span class="chip" style="font-size:12px;padding:4px 8px">Kreatynina · mg/dl</span></div>
  <div class="row" style="margin-top:6px"{T(5)}><div class="in" style="width:70px;padding:6px;font-size:13px">mg/dl</div><div class="in grow" style="padding:6px;font-size:13px">0,8</div><div class="in grow" style="padding:6px;font-size:13px">2</div></div>
  <div class="mut sm" style="margin-top:4px">Biochemia krwi</div></div>
 <div style="margin-top:6px"><span class="btn" style="display:block;text-align:center"{T(6)}>Zapisz wpis</span></div>
</div>''', "Zwierzaki"), [
 (1, "Zaznacz <b>badania</b> – pogrupowane: krew i mocz, obrazowe, wizyty. Przy badaniach z wynikami (np. biochemia) trzeba podać co najmniej jeden wynik, przy USG, RTG czy echu – opis. Wizyta z datą w przyszłości wymaga tylko tytułu. Gdy czegoś brakuje, formularz przewija się do tego miejsca i podświetla je na czerwono; brakujące wyniki możesz też wczytać z pliku PDF z lecznicy."),
 (2, "<b>Zalecenia</b> osobno od opisu. „Za 3 miesiące” od razu tworzy przypomnienie."),
 (3, "<b>+ Dodaj wynik</b> – kolejny parametr, np. waga, ciśnienie albo wynik krwi."),
 (4, "Pisz nazwę parametru – aplikacja <b>podpowiada</b> parametry z wcześniejszych wyników i wpisuje jednostkę oraz normę. Strzałka ↑/↓ pokazuje wynik poza normą."),
 (5, "Jednostkę i normę możesz zmienić. Nowy parametr przy kilku zaznaczonych badaniach – aplikacja zapyta, do którego należy."),
 (6, "Zapisane wyniki trafiają na <b>wykresy</b> i do <b>stanu zdrowia</b>."),
]))

# 5. Wpis
S.append(("wpis", "Szczegóły wpisu", "Pełny opis wizyty lub badania: wyniki z normami, interpretacja, zalecenia.", page(f'''
<div class="pad">
 <div class="top"><span class="back">←</span><span class="sp">Biochemia krwi</span><span{T(1)}>✎</span></div>
 <div class="mut">02.11.2026 · Badanie · Mruczek · wiek w dniu wizyty: 8 lat 6 mies.</div>
 <h2>Wyniki <span class="chip on" style="font-size:12px;padding:4px 10px"{T(2)}>tylko poza normą</span></h2>
 <div class="card"><div class="b" style="margin-bottom:4px">Biochemia</div><table>
  <tr{T(3)}><td>Kreatynina</td><td class="hi" style="text-align:right">↑ 2,3 mg/dl<div class="mut sm" style="font-weight:400">0,8–2,0</div></td><td style="width:28px;text-align:right">📈</td></tr>
  <tr><td>SDMA</td><td class="hi" style="text-align:right">↑ 18 µg/dl<div class="mut sm" style="font-weight:400">0–14</div></td><td style="text-align:right">📈</td></tr>
  <tr><td>ALT</td><td style="text-align:right">62 U/l<div class="mut sm">10–100</div></td><td style="text-align:right">📈</td></tr></table>
  <div class="tb" style="margin-top:8px"{T(4)}>+ Brakujący wynik</div></div>
 <h2>Interpretacja</h2><div class="card">Podwyższona kreatynina i SDMA – obraz zgodny z przewlekłą chorobą nerek (IRIS 2).</div>
 <h2>Przypomnienia jednorazowe <span class="tb"{T(5)}>Zmień</span></h2>
 <div class="card"><div class="b">Kontrola biochemii za 3 miesiące</div><div class="mut">Termin: 02.02.2027</div></div>
</div>''', "Zwierzaki"), [
 (1, "Ołówek: <b>edycja wpisu</b> (data, tytuł, opis, waga) albo usunięcie."),
 (2, "Przełącznik pokazuje <b>tylko wyniki poza normą</b> – przydatne przy długich panelach."),
 (3, "Dotknij wyniku liczbowego, aby otworzyć jego <b>wykres</b> w czasie (np. ze Stanu zdrowia → badanie → kreatynina). Ołówek przy wyniku – <b>poprawa</b> wartości, jednostki, normy."),
 (4, "<b>+ Brakujący wynik</b> – gdy import pominął jakiś parametr. Dotknięcie nazwy grupy wyników pozwala zmienić jej nazwę i kategorię albo usunąć całą grupę (np. błędnie odczytaną przy imporcie)."),
 (5, "Przypomnienia wykryte w zaleceniach (np. „kontrola za 3 miesiące”). <b>Zmień</b> prowadzi do ich edycji."),
]))

# 6. Import
S.append(("import", "Dane – import wyników", "Karta Dane: wyniki z PDF-ów i zdjęć z kliniki trafiają do historii bez przepisywania.", page(f'''
<div class="pad"><div class="h1">Dane</div>
 <h2>Wyniki badań</h2>
 <div class="row"><span class="btn"{T(1)}>Wybierz PDF lub zdjęcia</span><span class="btn o"{T(2)}>Folder z wynikami</span></div>
 <div style="margin-top:8px"><span class="btn o"{T(6)}>✎ Uzupełnij wizytę ręcznie</span></div>
 <div class="card" style="margin-top:12px"><div class="row">{AV(*M,32)}<div class="grow"><div class="b">Mruczek · 02.11.2026</div><div class="mut sm">Wynik laboratoryjny Vetlab · Biochemia krwi</div></div></div>
  <div class="mut sm" style="margin-top:8px">Wyniki: Biochemia (12) · 2 poza normą</div>
  <div class="mut sm" style="margin-top:8px">WYKRYTE ZALECENIA (odznacz zbędne)</div><div class="row" style="margin-top:4px"><span>☑</span><span>Kontrola biochemii za 3 miesiące · termin: 02.02.2027</span></div>
  <div class="row" style="margin-top:6px"{T(3)}><span>☑</span><span>Przypomnij o kontroli wyników poza normą</span></div>
  <div class="row" style="margin-top:10px;justify-content:flex-end"><span class="tb">Odrzuć</span><span class="btn"{T(4)}>Dodaj do historii</span></div></div>
 <div style="margin-top:4px"><span class="btn o"{T(5)}>Dodaj wszystkie gotowe (3)</span></div>
</div>''', "Dane"), [
 (1, "<b>Wybierz PDF lub zdjęcia</b> – karty wizyt, wyniki z laboratorium, opisy USG, TK, echa serca, skany. Można wybrać wiele plików naraz."),
 (2, "<b>Folder z wynikami</b> – wskaż jeden stały folder (np. na Dysku Google), a „Sprawdź folder” wczyta tylko pliki, których jeszcze nie było. Pliki są rozpoznawane po nazwie i rozmiarze, więc przeniesienie ich do innego folderu niczego nie dubluje. Aplikacja może sprawdzać folder przy uruchomieniu – nowe pliki pojawiają się wtedy na Pulpicie do przejrzenia. Przy wpisach z pliku jest przycisk „Otwórz plik ↗”."),
 (3, "Gdy są wyniki poza normą, aplikacja może dodać przypomnienie o kontroli za miesiąc."),
 (4, "Sprawdź, czy zwierzak i data się zgadzają, i <b>dodaj do historii</b>. Duplikaty (ten sam zwierzak i dzień) są wykrywane."),
 (5, "<b>Dodaj wszystkie gotowe</b> zapisuje naraz wszystkie rozpoznane dokumenty."),
 (6, "<b>Uzupełnij wizytę ręcznie</b> – wizyta bez wydruku: rozpoznanie, zalecenia, wyniki wpisane z kartki. Data w przyszłości tworzy zaplanowaną wizytę z przypomnieniem."),
]))

# 8. Leki
S.append(("leki", "Leki i dobrostan", "Leki podawane każdemu zwierzakowi, pogrupowane według godzin, dobrostan i zapasy.", page(f'''
<div class="pad"><div class="h1">Leki i dobrostan</div>
 <div class="card" style="border:1.5px solid #0F6B5C"{T(6)}><div class="row"><div class="grow"><div class="mut sm">NAJBLIŻSZE DO PODANIA</div><div><b style="font-size:24px;color:#0F6B5C">08:00</b> <span class="mut sm">dziś, za 1 h 10 min</span></div></div><div style="text-align:right;font-size:12px"><span style="display:inline-block;width:40px;height:22px;border-radius:11px;background:#0F6B5C;position:relative"><i style="position:absolute;right:3px;top:3px;width:16px;height:16px;border-radius:8px;background:#fff"></i></span><br>powiadamiaj <b>15 ▾</b> min przed</div></div>
 <div class="b" style="margin-top:6px;font-size:14px">▾ 2 zwierzaki · 3 leki <span class="mut sm" style="float:right">zwierzaki | leki</span></div><div style="font-size:14px;margin-top:4px"><b>Mruczek</b><br>Gastricaid 1,5 ml</div><div style="font-size:14px;margin-top:4px"><b>Pestka</b><br>Gastricaid 1,5 ml · Spirulina 0,5 g</div></div>
 <div{T(1)}>{petcard("Mruczek", "kot · 9 lat")}{petchips("Mruczek")}</div>
 <h2 style="font-size:16px">08:00</h2>
 <div class="card"><div class="row"><div class="grow"><div class="b">Gastricaid</div><div>1,5 ml</div><div class="mut sm">od 01.10.2026 · na stałe</div><div class="sm" style="color:#0F6B5C">monitorowane zużycie</div></div><span{T(2)}>✎</span><span style="color:#9A3412;margin-left:8px;font-size:18px"{T(3)}>⏹</span></div></div>
 <h2 style="font-size:16px">20:00</h2>
 <div class="card"><div class="row"><div class="grow"><div class="b">Gastricaid</div><div>1,5 ml</div></div><span>✎</span></div></div>
 <div class="card"><div class="row"><div class="grow"><div class="b">Milbemax</div><div>1 szt · co 90 dni</div><div class="sm" style="color:#56635D">następna dawka 12.01.2027</div></div><span>✎</span></div></div>
 <h2>Dobrostan <span class="sm" style="float:right;color:#5B3A91;border:1px solid #5B3A91;border-radius:14px;padding:2px 10px">+ Dobrostan</span><span class="sm" style="float:right;color:#5B3A91;border:1px solid #5B3A91;border-radius:14px;padding:2px 10px;margin-right:6px">+ Dom</span></h2>
 <div class="card"{T(9)}><div class="row"><div class="grow"><div class="b" style="color:#5B3A91">🪥 Mycie zębów</div><div>codziennie 21:00</div><div class="mut sm">pasta enzymatyczna</div></div><span>✎</span></div></div>
 <h2>Zapasy – wszystkie zwierzaki <span class="mut sm">stan na 23.11.2026</span></h2>
 <div class="card"{T(4)}><div class="row"><div class="grow"><div class="b">Gastricaid</div><div class="mut">zostało 22,5 ml · 4,5 ml/dzień</div></div><span class="pill over">5 dni</span></div><div class="mut sm">wystarczy do 28.11.2026</div><div class="bar"><i style="width:22%;background:#C2410C"></i></div><div class="mut sm" style="margin-top:6px">Wspólny zapas: Mruczek, Pestka</div></div>
 <h2>Historia leczenia</h2><div class="card"><div class="row"><div class="grow"><div class="b">Prednicortone</div><div class="mut sm">01.06–30.06.2026</div></div><span{T(7)}>✎</span></div></div>
</div><div style="position:relative"><span class="fab" style="bottom:20px;right:105px;background:#fff;color:#0F6B5C;border:1.5px solid #0F6B5C"{T(8)}>+ Jednorazowo</span><span class="fab" style="bottom:20px"{T(5)}>+ Lek</span></div>''', "Leki"), [
 (1, "Na górze zawsze widać, czyje leki oglądasz: zdjęcie, imię, gatunek i wiek. Niżej wybierasz innego zwierzaka. Wybór jest wspólny z Wynikami i zapamiętany; po przewinięciu imię zostaje przypięte u góry ekranu."),
 (2, "Ołówek: <b>edycja leku</b> (godzina, dawka, co ile dni, tygodni lub miesięcy, okres, zapas)."),
 (8, "<b>+ Jednorazowo</b> (obok „+ Lek”) zapisuje lek podany raz: nazwa, dawka, data i godzina. Trafia od razu do <b>Historii leczenia</b> z oznaczeniem „podanie jednorazowe”, a w kartotece PDF – do sekcji „Dodatkowe leki podane w ciągu tygodnia”."),
 (3, "<b>Zakończ podawanie</b> – lek przechodzi do historii leczenia."),
 (4, "<b>Zapasy</b>: ile zostało i na ile dni wystarczy, liczone ze wszystkich zwierzaków dostających ten lek. Dotknij, aby wpisać nową ilość po zakupie. Przy 7 dniach i mniej pojawi się alert na Pulpicie. Nad listą przełącznik „Powiadom, kiedy zapas jest mniejszy niż X dni” (3–14 dni): aplikacja sprawdza zapasy raz dziennie rano i wysyła powiadomienie, gdy zapas spadnie poniżej progu, a drugi raz przy 2 dniach lub mniej. Po uzupełnieniu zapasu licznik zaczyna się od nowa."),
 (5, "<b>+ Lek</b> otwiera okno nowego leku (następny obrazek)."),
 (6, "<b>Najbliższe do podania</b> – najbliższa pora i leki wszystkich zwierzaków na tę godzinę. Lista zwija się dotknięciem nagłówka, a przełącznik „zwierzaki | leki” grupuje ją po zwierzakach albo po lekach (wygodne przy szykowaniu jednego leku dla kilku kotów). Przełącznik w rogu włącza <b>powiadomienia o lekach</b> – jedno na każdą porę podawania, 5–30 minut wcześniej. Przycisk „Podane, zamknij” zamyka powiadomienie, a w trybie grywalizacji odhacza też całą porę."),
 (9, "<b>Dobrostan</b> – mycie zębów, wyczesywanie, zabawa, pazury, uszy, zakraplanie oczu, smarowanie dziąseł, fizjoterapia w domu albo własna czynność. „+ Dobrostan” otwiera okno: co (podpowiedzi albo własna nazwa), preparat (opcjonalnie, np. pasta; przy zakraplaniu oczu – czym, np. krople albo sól fizjologiczna), zwierzaki, od kiedy (od tego dnia liczy się np. „co tydzień”), jak często (codziennie, co 2 dni, co 3 dni albo co N dni, tygodni lub miesięcy) i pory. Przypomnienia mają własny przełącznik w sekcji Dobrostan – niezależny od leków – i osobny kanał powiadomień „Dobrostan” z przyciskiem „Zrobione, zamknij”. Dobrostan nie ma zapasu i nie trafia do kartoteki dla lekarza ani do dodatkowych informacji w objawach gastrycznych. <b>„+ Dom”</b> dodaje czynności wspólne dla całego domu – wymianę wody, mycie misek, czyszczenie kuwet, wymianę żwirku, pranie legowisk, filtr fontanny albo własną. Widać je przy każdym zwierzaku w osobnej części „Dom”, a w „Najbliższe do podania” jako wiersz z domkiem. Nie wpływają na kółka opieki zwierzaków i nie trafiają do pliku udostępnianego zwierzaka."),
 (9, "<b>Treningi</b> (tylko psy) – pod dobrostanem. „+ Trening”: dyscyplina (agility, nosework, mantrailing, obedience, canicross i inne albo własna), dni tygodnia, godzina, czas trwania, miejsce i przypomnienie – o czasie, 30 min, 1 h, 2 h przed albo dzień wcześniej. „Jak poszło?” zapisuje ocenę i notatkę w historii psa. „+ Zawody” dodaje zawody, egzamin albo seminarium – widać je też w Terminach. „Do kalendarza” otwiera kalendarz telefonu z gotowym wydarzeniem do zatwierdzenia."),
 (7, "Ołówek w <b>Historii leczenia</b> pozwala poprawić zakończony lek (nazwę, dawkę, daty podawania). Aplikacja od razu przelicza dodatkowe informacje w objawach gastrycznych."),
]))

# 9. Okno leku
S.append(("lek-okno", "Nowy lek", "Jeden lek można dodać od razu kilku zwierzakom i o kilku godzinach.", page(f'''
<div class="dlgbg"><div class="dlg"><div class="t">Nowy lek</div>
 <div class="lab">Zwierzaki</div><div style="display:flex;gap:6px;flex-wrap:wrap"{T(1)}><span class="chip on">✓ Mruczek</span><span class="chip on">✓ Pestka</span><span class="chip">Luna</span><span class="chip">Wszystkie</span></div>
 <div class="lab">Godziny podawania</div><div style="display:flex;gap:6px;flex-wrap:wrap"{T(2)}><span class="chip on">✓ 08:00</span><span class="chip">20:00</span><span class="chip">+ Inna godzina</span></div>
 <div class="in" style="margin-top:10px"{T(3)}>Spir</div>
 <div class="mut sm" style="margin-top:6px">Leki już używane:</div><div style="margin-top:4px"><span class="chip">Spirulina · 0,5 g · zapas 80 g</span></div>
 <div class="in" style="margin-top:10px">0,5</div><div class="row" style="margin-top:6px;gap:6px"{T(6)}><span class="chip">szt</span><span class="chip">ml</span><span class="chip on">g</span><span class="chip">opisowa</span></div>
 <div class="mut sm" style="margin-top:4px">Leki dozowane pompką mają zwykle dawkę 1,5 ml, zweryfikuj przed wpisaniem.</div>
 <div{T(4)} style="margin-top:10px"><div class="row"><span>Podawaj co</span><div class="in" style="width:60px;padding:8px">8</div></div><div class="row" style="margin-top:6px;gap:6px"><span class="chip">dni</span><span class="chip on">tygodni</span><span class="chip">miesięcy</span></div></div>
 <div class="row" style="margin-top:10px"{T(5)}><span style="font-size:18px">☑</span><span>Monitoruj zużycie</span></div>
 <div class="card" style="margin-top:6px"><div class="in">80</div><div class="mut sm" style="margin-top:6px">Aktualny stan wspólnego zapasu. Zmień tylko po zakupie nowego opakowania.</div></div>
 <div class="b" style="color:#0F6B5C;font-size:13px;margin-top:6px">Zostanie dodanych: 2 wpisy (2 × 1).</div>
 <div class="row" style="justify-content:flex-end;margin-top:12px;gap:18px"><span class="tb">Anuluj</span><span class="tb">Zapisz</span></div>
</div></div>''', None), [
 (1, "Zaznacz <b>kilka zwierzaków</b> naraz (albo „Wszystkie”)."),
 (2, "Zaznacz <b>godziny</b> – spośród już używanych albo dodaj inną. Powstanie wpis dla każdej pary zwierzak × godzina."),
 (3, "Przy wpisywaniu nazwy pojawiają się <b>podpowiedzi</b> leków już używanych (także przy literówce). Wybranie podpowiedzi wpisuje dawkę, jednostkę i aktualny zapas."),
 (4, "<b>Podawaj co</b> – liczba i jednostka: dni, tygodnie albo miesiące, np. co 8 tygodni albo co 3 miesiące (ten sam dzień miesiąca). Tak samo w dobrostanie i czynnościach w domu."),
 (5, "<b>Monitoruj zużycie</b> – wpisz posiadaną ilość, a aplikacja policzy, na ile dni wystarczy."),
 (6, "<b>Jednostka dawki</b>: szt, ml albo g – wtedy dawka jest liczbą i można liczyć zapas. <b>Opisowa</b> pozwala wpisać dawkę słowami, np. „1/3 małej strzykawki” (bez monitorowania zużycia)."),
]))

# 10. Wykresy
pts = [(0, 1.6), (1, 1.7), (2, 1.9), (3, 1.8), (4, 2.1), (5, 2.3)]
W, H = 330, 170
def xy(i, v): return 20 + i * (W - 40) / 5, H - 20 - (v - 1.0) / 1.6 * (H - 40)
poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in (xy(i, v) for i, v in pts))
band_top = xy(0, 2.0)[1]; band_bot = xy(0, 0.8 if False else 1.0)[1]
circles = "".join(f'<circle cx="{xy(i,v)[0]:.0f}" cy="{xy(i,v)[1]:.0f}" r="4" fill="{"#C2410C" if v > 2.0 else "#0F6B5C"}"/>' for i, v in pts)
S.append(("wykresy", "Wyniki", "Wykresy wyników w czasie – z zaznaczoną normą – oraz opisy badań obrazowych.", page(f'''
<div class="pad"><div class="h1">Wyniki</div>
 <div{T(1)}>{petcard("Mruczek", "kot · 9 lat")}{petchips("Mruczek")}</div>
 <div class="card" style="border-radius:24px;padding:8px 14px;margin-top:8px"{T(6)}><span class="mut">⌕ Szukaj parametru (38)</span></div>
 <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:8px"{T(9)}><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px"><span class="chip" style="margin:0">☰ Wszystkie (38)</span><span class="chip" style="margin:0">▦ Szachownica moczu</span><span class="chip" style="margin:0">▣ Obrazowe i HP (2)</span><span class="chip" style="margin:0"{T(7)}>⟲ Kreatynina ↑</span><span class="chip" style="margin:0;grid-column:1/3">◍ Badania kału (2)</span></div></div>
 <div class="card" style="background:#E7F1EE;margin-top:10px"{T(10)}><div class="row"><div class="grow"><div class="b" style="color:#0B4F44">Ostatnie badanie: 02.11.2026</div><div class="sm" style="color:#0B4F44">Biochemia krwi · 12 parametrów, 2 poza normą</div></div><span class="tb">›</span></div></div>
 <h2>Poza normą (3)</h2>
 <div class="card" style="padding:2px 12px"{T(5)}>
  <div class="row" style="padding:7px 0;border-bottom:1px solid #EDF0EE"><div class="grow"><div class="b">Kreatynina</div><div class="mut sm">Biochemia krwi · 02 lis 26</div></div><svg width="50" height="18" style="margin:0 6px"><polyline points="1,16 13,14 25,11 37,8 49,4" fill="none" stroke="#C2410C" stroke-width="1.5"/></svg><b class="hi">↑ 2,3 mg/dl</b></div>
  <div class="row" style="padding:7px 0;border-bottom:1px solid #EDF0EE"><div class="grow"><div class="b">SDMA</div><div class="mut sm">Biochemia krwi · 02 lis 26</div></div><svg width="50" height="18" style="margin:0 6px"><polyline points="1,14 13,12 25,12 37,7 49,5" fill="none" stroke="#C2410C" stroke-width="1.5"/></svg><b class="hi">↑ 16 µg/dl</b></div>
  <div class="row" style="padding:7px 0"><div class="grow"><div class="b">Ciśnienie skurczowe</div><div class="mut sm">Pomiary domowe · 20 gru 26</div></div><svg width="50" height="18" style="margin:0 6px"><polyline points="1,12 13,9 25,10 37,6 49,5" fill="none" stroke="#C2410C" stroke-width="1.5"/></svg><b class="hi">↑ 165 mmHg</b></div></div>
 <div class="mut sm b" style="margin:16px 0 6px">PO WYBRANIU PARAMETRU</div>
 <div class="tb">← Lista parametrów</div>
 <div style="display:flex;gap:6px;margin-top:6px"{T(11)}><span class="chip on">Kreatynina ↑</span><span class="chip">SDMA ↑</span><span class="chip">Ciśnienie skurczowe ↑</span></div>
 <div class="card" style="margin-top:10px">
  <div class="row"><span class="chip" style="border-radius:50%;padding:4px 11px"{T(3)}>‹</span><div class="grow" style="text-align:center"{T(2)}><div class="b" style="font-size:17px">Kreatynina <span class="hi">↑</span> <span class="tb">▾</span></div><div class="mut sm">Biochemia krwi · 1 z 12</div></div><span class="chip" style="border-radius:50%;padding:4px 11px">›</span></div>
  <svg width="{W}" height="{H}" style="margin-top:6px"{T(4)}><rect x="0" y="{band_top:.0f}" width="{W}" height="{band_bot-band_top:.0f}" fill="#E1F0EC"/><polyline points="{poly}" fill="none" stroke="#0F6B5C" stroke-width="2"/>{circles}</svg>
  <div class="mut sm"><b style="color:#16201C">lis 2025 – lis 2026</b> · widoczne 3 z 6</div>
  <div class="row" style="margin-top:6px;gap:0"{T(8)}><span class="chip" style="flex:1;text-align:center;border-radius:16px 0 0 16px">6 mies.</span><span class="chip on" style="flex:1;text-align:center;border-radius:0">Rok</span><span class="chip" style="flex:1;text-align:center;border-radius:0 16px 16px 0">Wszystko</span></div></div>
 <h2>Wyniki (6)</h2>
 <div class="card"><table><tr><td>02.11.2026</td><td class="hi" style="text-align:right">2,3</td></tr><tr><td>14.06.2026</td><td class="hi" style="text-align:right">2,1</td></tr><tr><td>18.11.2025</td><td style="text-align:right">1,8</td></tr></table></div>
</div>''', "Wyniki"), [
 (1, "Wizytówka wybranego zwierzaka i wybór innego – wspólny z kartą Leki i zapamiętany. Po przewinięciu imię zostaje przypięte u góry ekranu."),
 (2, "Nazwa parametru – dotknij, aby wybrać inny. Strzałka ↑/↓ oznacza ostatni wynik poza normą."),
 (3, "Strzałki ‹ › przechodzą do poprzedniego / następnego parametru z tej samej grupy (np. kolejne wyniki biochemii)."),
 (4, "Zielony pas to norma, czerwone punkty – wyniki poza normą. Punkty stoją według dat. Dotknięcie punktu pokazuje dymek z wartością, datą i normą oraz „Przejdź do badania”. Przeciągnij wykres w lewo lub w prawo, aby przesunąć widok w czasie; strzałki ‹ › w rogach oznaczają starsze lub nowsze pomiary poza widokiem."),
 (8, "Przyciski <b>6 mies. / Rok / Wszystko</b> zmieniają zakres osi czasu. Domyślnie widać ostatni rok (gdy są w nim co najmniej 2 wyniki). Pod wykresem 5 ostatnich wyników – „Pokaż wszystkie” rozwija pełną listę. <b>Kał (skala Purina)</b> ma własny widok zamiast linii: siatka dni × typów 1–7 (kropka = wypróżnienie, cyfra = ile razy), widok tygodni ze słupkami twardy (1) / norma (2–3) / luźny (4–5) / biegunka (6–7) i podsumowanie z 30 dni; dotknięcie dnia pokazuje jego wpisy (widok jest w Statystykach kuwety w profilu). Przesunięcie palcem w bok poza wykresem pokazuje ten sam parametr u kolejnego zwierzaka, który ma dla niego wyniki."),
 (5, "<b>Poza normą</b> – parametry z ostatnim wynikiem poza normą: grupa badań i data, krótki wykres ostatnich wyników i ostatnia wartość ze strzałką. Pod nimi w tej samej formie przypięte gwiazdką. Kał, wymioty, biegunka i zmiana apetytu nie są na liście Wyników – kał ma widok w Statystykach kuwety, a objawy są w profilu zwierzaka (sekcja Objawy gastryczne). Dotknięcie otwiera wykres parametru."),
 (6, "<b>Wyszukiwarka</b> na górze – wpisz nazwę, a lista parametrów pokaże się od razu (działa też na inne nazwy, np. „hematokryt” → HCT; gwiazdka przypina). Skrót <b>„Wszystkie”</b> otwiera listę wszystkich parametrów. Lista jest pogrupowana jak badania (sekcje na początku zwinięte) i pokazuje ostatnią wartość. Pod skrótem stoi pełna nazwa, np. WBC – leukocyty (krwinki białe); widać ją też nad wykresem. Na końcu sekcji morfologii są „Rozmazy krwi” – opisy mikroskopowe od najnowszych. Ten sam parametr z różnych laboratoriów jest na jednym wykresie. Skrót „Szachownica moczu” pokazuje wyniki opisowe bez norm (barwa, przejrzystość, pasek, osad) jako kolorowe pola w kolejnych badaniach (najnowsze z lewej) – od „brak” do „liczne !”. Na górze ciężar właściwy i odczyn (pH) z wartością w polu: niebieskie poniżej normy, zielone w normie, czerwone powyżej. Pod nimi stosunek białko/kreatynina (UPC) oceniony wg IRIS, a na dole wiersz „Posiew” – czerwony, gdy wyhodowano drobnoustrój. Dotknięcie UPC lub posiewu pokazuje szczegóły i odsyła do wpisu. Badania z dni oddalonych najwyżej o 3 dni (np. badanie ogólne i UPC dzień później) są w jednej kolumnie z dopiskiem „+1 d” pod datą. Dla wyniku opisowego możesz w „Popraw wynik” wpisać własną normę – zastąpi normę aplikacji. Gdy karta wizyty nie podaje norm, aplikacja używa norm weterynaryjnych dla kota albo psa (także dla barwy, przejrzystości, paska i osadu). Dotknięcie pola pokazuje oryginalny zapis."),
 (9, "<b>Skróty</b>: wszystkie parametry, szachownica moczu, badania obrazowe i histopatologia, rozmazy krwi i badania kału (gdy są) oraz ostatnio oglądany parametr. <b>Badania kału</b> – tabela jak szachownica moczu: Giardia, flotacja, biolugol i krew utajona („–” ujemny, czerwony „+” dodatni) oraz konsystencja i barwa słowami. „stado” pod datą oznacza próbkę zbiorczą: gdy wydruk mówi o próbce od wszystkich kotów, przy imporcie zaznaczasz zwierzęta, a każde dostaje kopię wyniku kału. To samo pole „Badanie kału dotyczy też” jest we wpisie. <b>Badania obrazowe i histopatologia</b> – USG, RTG, tomografia, echo serca, histopatologia i cytologia od najnowszych, pogrupowane latami – z rodzajem z tytułu (np. „USG tarczycy”), przy każdym „✓ Wynik prawidłowy” albo wpisane nieprawidłowości oraz Twoje notatki. Dotknięcie otwiera wpis z całym opisem badania w jednym polu „Opis”. Przesunięcie w bok (albo „‹ Nowsze” / „Starsze ›”) otwiera sąsiednie badanie. Pomiary nerek z opisów USG nie tworzą wykresów."),
 (10, "<b>Ostatnie badanie</b> – najnowsze wyniki laboratoryjne (bez pomiarów domowych, objawów i badań obrazowych): data, badanie, liczba parametrów i ile jest poza normą. Dotknięcie otwiera wpis z kompletem wyników."),
 (11, "Pasek nad wykresem przełącza między parametrami poza normą i przypiętymi bez wracania do listy."),
 (7, "<b>Ostatnio oglądany</b> parametr tego zwierzaka (skrót ze strzałką wstecz) – jednym dotknięciem wracasz do jego wykresu. Po powrocie z wpisu lista i wykres są w tym samym miejscu, z tym samym zakresem i wyszukiwaniem. Widok wykresu pokazuje tylko ten parametr; „← Lista parametrów” wraca do listy. Pomiary domowe dodajesz w profilu zwierzaka (Pomiary domowe – szybki wpis). Gdy ten sam parametr z innego laboratorium tworzy osobny wykres, przycisk „Połącz z innym parametrem…” pod listą wyników dołącza go do właściwego (z przelicznikiem, jeśli jednostki się różnią). W pomiarach domowych jest też „Mocz (razy/dzień)” – słupki z liczbą oddań moczu w każdym dniu (z przycisku „+ Mocz”), bez normy."),
]))

# 11. Przypomnienia
S.append(("przypomnienia", "Ustawienia – powiadomienia", "Ustawienia otwiera koło zębate na Pulpicie. Pierwsza karta: co ile badać, kiedy przypominać i powiadomienia o lekach, dobrostanie i zapasach.", page(f'''
<div class="pad"><div class="top"><span class="back">←</span><span class="sp">Ustawienia</span></div>{stabs("Powiadomienia")}
 <div class="card" style="padding:4px 12px">
  <div style="padding:10px 0;border-bottom:1px solid #EDF0EE"{T(1)}><div class="row"><div class="grow"><div class="b">Kontrola gruczołów okołoodbytniczych</div><div class="tb sm">edytuj · <span style="color:#C2410C">usuń</span></div></div><span class="chip on">śledzone</span></div><div class="row sm" style="margin-top:6px"><span class="grow">u kotów</span><span class="chip">−</span><b style="margin:0 8px">co 12 mies.</b><span class="chip">+</span></div><div class="row sm" style="margin-top:6px"><span class="grow">u psów</span><span class="chip">−</span><b style="margin:0 8px">co 6 mies.</b><span class="chip">+</span></div></div>
  <div class="row" style="padding:10px 0;border-bottom:1px solid #EDF0EE"><div class="grow"><div class="b">Biochemia krwi</div><div class="mut sm">co 6 mies. · śledzone</div></div>✎</div>
  <div class="row" style="padding:10px 0;border-bottom:1px solid #EDF0EE"><div class="grow"><div class="b">USG jamy brzusznej</div><div class="mut sm">co 12 mies. · śledzone</div></div>✎</div>
  <div class="row" style="padding:10px 0"><div class="grow"><div class="b">Pomiar ciśnienia</div><div class="mut sm">co 6 mies. · śledzone</div></div>✎</div></div>
 <div class="tb" style="margin:6px 0"{T(2)}>+ Własne przypomnienie</div>
 <div class="hint">Częstotliwość badań zależy od zdrowia kota lub psa, zweryfikuj zalecenia ze swoim weterynarzem</div>
 <h2>Kiedy przypominać</h2><div class="card"><div class="row"{T(5)}><span class="chip">W dniu terminu</span><span class="chip on">7 dni przed</span><span class="chip">30 dni przed</span></div></div>
 <h2>Leki, dobrostan i zapasy</h2><div class="card"{T(3)}><div class="row"><span class="grow">Leki · 15 min przed</span><span class="chip on">wł.</span></div><div class="row" style="margin-top:6px"><span class="grow">Dobrostan</span><span class="chip on">wł.</span></div><div class="row" style="margin-top:6px"><span class="grow">Zapas mniejszy niż 7 dni</span><span class="chip">wył.</span></div></div>
</div>''', "Pulpit"), [
 (1, "Każde badanie ma przełącznik śledzenia i osobną <b>częstotliwość u kotów i u psów</b> (wiersz psów pojawia się, gdy masz psa). „edytuj” zmienia nazwę, „usuń” usuwa przypomnienie."),
 (2, "Własne przypomnienia – np. odrobaczanie co 3 miesiące."),
 (3, "Powiadomienia o <b>lekach, dobrostanie i zapasach</b> – te same przełączniki co w karcie Leki. Przypomnienia jednorazowe są na Pulpicie."),
 (5, "Z jakim wyprzedzeniem badanie ma się pojawiać jako „wkrótce” i w powiadomieniach."),
]))

# 12. Dane i ustawienia
S.append(("dane", "Ustawienia – kopia, współpraca, aplikacja", "Pozostałe karty Ustawień: Kopia (zapasowa), Współpraca oraz Aplikacja (wygląd, tryb grywalizacji i informacje).", page(f'''
<div class="pad">
 <div class="top"><span class="back">←</span><span class="sp">Ustawienia</span></div>{stabs("Kopia")}
 <div class="card"><div class="mut sm">Plik kopii</div><div class="b">kitkuapp-kopia.json (Dysk Google)</div><div class="mut sm">Ostatnia kopia: dziś, 08:15</div>
  <div class="row" style="margin-top:8px"{T(1)}><span class="btn o">Nowy plik</span><span class="btn o">Istniejący plik</span></div>
  <div class="row" style="margin-top:8px"{T(2)}><span class="grow">Automatyczna kopia</span><span style="display:inline-block;width:44px;height:26px;border-radius:13px;background:#0F6B5C;position:relative"><i style="position:absolute;right:4px;top:4px;width:18px;height:18px;border-radius:50%;background:#fff"></i></span></div></div>
 <div style="height:1px;background:#E1E6E3;margin-top:24px"></div>
 <h2>Przywracanie</h2><div class="card"><span class="btn o"{T(3)}>Przywróć z pliku kopii…</span></div>
 {stabs("Współpraca")}
 <div class="row" style="margin-top:14px"{T(4)}><div class="grow"><div>Wspólne dane z innymi opiekunami przez folder na dysku</div></div><span style="display:inline-block;width:44px;height:26px;border-radius:13px;background:#0F6B5C;position:relative"><i style="position:absolute;right:4px;top:4px;width:18px;height:18px;border-radius:50%;background:#fff"></i></span></div>
 <div class="card" style="margin-top:8px"><div class="mut sm">TWÓJ PLIK (ZAPISUJESZ TYLKO DO NIEGO)</div><div class="b">kitkuapp-ewa.json</div><div class="mut sm">zapis 11:52 · 12 Twoich zmian</div></div>
 <div class="card" style="margin-top:8px"><div class="mut sm">PLIK WSPÓŁOPIEKUNA (TYLKO ODCZYT)</div><div class="b">kitkuapp-jan.json · Jan</div><div class="mut sm">zmieniony 11:48 · wczytany 11:55</div></div>
 <div class="card" style="margin-top:8px"><span class="btn o">Odśwież teraz</span><div class="mut sm" style="margin-top:6px">Ostatnie scalenie: 11:55 · nowe zmiany – Jan: 3 wpisy · pobieranie 1,8 s, scalanie 0,2 s</div></div>
 <div style="height:1px;background:#E1E6E3;margin-top:24px"></div>
 <h2>Udostępnij zwierzę</h2><div class="card"{T(7)}><div class="mut sm">Np. leki i diety dla petsittera albo komplet informacji dla nowego domu.</div><div class="row" style="margin-top:8px"><span class="btn">Eksportuj zwierzęta</span><span class="btn o">Importuj zwierzęta</span></div></div>
 <div style="height:1px;background:#E1E6E3;margin-top:24px"></div>
 <div style="height:1px;background:#E1E6E3;margin-top:24px"></div>
 {stabs("Aplikacja")}<div class="card"><div class="b">Język / Language</div><div class="row" style="margin-top:8px"{T(9)}><span class="chip jpl on">Polski</span><span class="chip jen">English</span></div></div>
 <div class="card" style="margin-top:8px"><div class="row"><div class="grow"><div class="b">Ciemny motyw</div><div class="mut sm">Jak w ustawieniach telefonu</div></div><span{T(5)} style="display:inline-block;width:44px;height:26px;border-radius:13px;border:2px solid #56635D;position:relative"><i style="position:absolute;left:4px;top:4px;width:14px;height:14px;border-radius:50%;background:#56635D"></i></span></div></div>
 <div class="card" style="margin-top:8px"><div class="row"><div class="grow"><div class="b">Tryb grywalizacji</div><div class="mut sm">Kółka opieki na Pulpicie, odhaczanie leków i czynności oraz karta Opiekun z poziomami i odznakami.</div></div><span{T(8)} style="display:inline-block;width:44px;height:26px;border-radius:13px;border:2px solid #0F6B5C;background:#0F6B5C;position:relative"><i style="position:absolute;left:22px;top:4px;width:14px;height:14px;border-radius:50%;background:#fff"></i></span></div></div>
 <h2>O aplikacji</h2><div class="card"><div class="mut">KitkuApp 0.50.0 · <u style="color:#0F6B5C"{T(6)}>lista zmian</u></div><div style="margin-top:4px;font-size:13px"><u style="color:#0F6B5C">Podręcznik użytkownika</u> <span class="mut">·</span> <u style="color:#0F6B5C">Polityka prywatności</u> <span class="mut">·</span> <u style="color:#0F6B5C">Pokaż powitanie</u></div><div style="margin-top:10px;font-size:13px">Jeśli masz jakieś uwagi lub pomysły, napisz na <u style="color:#0F6B5C">kitkuapp@gmail.com</u>, chętnie sprawdzę, czy da się je wprowadzić. Od początku rozwoju aplikacji uwagi użytkowników pomogły ją ulepszyć już 41 razy.</div></div>
</div>''', "Pulpit"), [
 (1, "Wskaż plik kopii – nowy albo istniejący (np. na Dysku Google). Dane zostają w telefonie i w tym pliku, nigdzie indziej."),
 (2, "<b>Automatyczna kopia</b> zapisuje plik po każdej zmianie danych."),
 (3, "<b>Przywracanie</b> wczytuje dane z kopii – np. na nowym telefonie."),
 (4, "<b>Tryb współpracy</b> – wspólne dane z innymi opiekunami. Każda osoba ma własny plik w tym samym folderze na dysku: aplikacja zapisuje do „Twojego pliku” tylko Twoje zmiany, a pliki pozostałych opiekunów tylko czyta (przy otwarciu, przy powrocie do aplikacji, co 15 minut, w tle mniej więcej co godzinę i po „Odśwież teraz”; zaraz po otwarciu aplikacji pliki są sprawdzane drugi raz po pół minucie). Odhaczenie przyciskiem w powiadomieniu od razu trafia do Twojego pliku. W trakcie sprawdzania na Pulpicie i w Lekach widać pasek „Sprawdzam zmiany od opiekunów…”, a po scaleniu – kto i co zmienił; gdy nic się nie zmieniło, przez chwilę „Brak nowych zmian od opiekunów” z czasem ostatniej zmiany w ich plikach. Gdy ten sam wpis zmienią dwie osoby, zostaje nowsza wersja; usunięcia też przechodzą. Nowy opiekun zaczyna od pustej aplikacji i dodaje Twój plik. W trybie współpracy przywracanie kopii i usuwanie wszystkich danych są wyłączone. Po wyłączeniu i ponownym włączeniu trybu aplikacja pamięta Twoje wcześniejsze zmiany i usunięcia, a zmiany z czasu wyłączenia (np. przywróconą kopię) przekazuje opiekunom."),
 (7, "<b>Udostępnij zwierzę</b> – „Eksportuj zwierzęta” pokazuje listę zwierzaków; zaznaczony zwierzak rozwija działy: Wszystkie dane, Profil (zawsze), Leki i dobrostan, Diety i fizjoterapia, Wyniki i badania, Pomiary domowe i objawy, Notatki i Do zrobienia. Plik dla KitkuApp odbiorca wczyta przyciskiem „Importuj zwierzęta”, a PDF przeczyta ktoś bez aplikacji, np. petsitter. Zdjęcie zwierzaka jest w pliku, oryginały PDF i zdjęcia badań – nie (przechodzą odczytane wyniki). Import pokazuje zawartość pliku; gdy zwierzak już jest w aplikacji, wybierasz: uzupełnić go (nowe wpisy dochodzą, te same zastępuje wersja z pliku) albo dodać jako nowego. Import niczego nie usuwa i można go cofnąć."),
 (9, "<b>Język / Language</b> – polski albo angielski (wersja testowa). Zmiana działa od razu i dotyczy tylko tego telefonu; zapisane dane się nie zmieniają, a współopiekun może korzystać z innego języka."),
 (5, "<b>Ciemny motyw</b> – włącz, wyłącz albo zostaw „jak w telefonie”."),
 (8, "<b>Tryb grywalizacji</b> (domyślnie włączony) – na Pulpicie pojawiają się kółka opieki każdego zwierzaka (leki, dobrostan, obserwacja), w „Najbliższe do podania” odhaczasz podane leki i wykonane czynności, a nowa karta <b>Opiekun</b> pokazuje poziom, punkty i odznaki. Odhaczenia trafiają też do współopiekunów; wyłączenie trybu niczego nie usuwa."),
 (6, "Historia zmian aplikacji, podręcznik użytkownika i polityka prywatności. „Pokaż powitanie” otwiera ponownie ekran powitalny z pierwszego uruchomienia. Niżej adres do uwag i pomysłów – dotknięcie otwiera pocztę."),
]))

# Tryb grywalizacji (0.74.0)
def ring(m, c, o, full=False, size=56):
    # trzy kółka jedno w drugim: leki (turkus), dobrostan (fiolet), obserwacja (bursztyn); postęp 0..1 albo None (brak)
    cols = ["#0F6B5C", "#6B4BA6", "#9A6A00"]
    out = []
    for i, (p, col) in enumerate(zip((m, c, o), cols)):
        r = 24 - i * 8.5
        circ = 2 * 3.14159 * r
        if p is None:
            out.append(f'<circle cx="28" cy="28" r="{r}" fill="none" stroke="#CBD3CF" stroke-width="3" stroke-dasharray="3 4"/>')
        else:
            out.append(f'<circle cx="28" cy="28" r="{r}" fill="none" stroke="{col}" stroke-opacity=".22" stroke-width="6"/>')
            if p > 0: out.append(f'<circle cx="28" cy="28" r="{r}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{circ*p:.1f} {circ:.1f}" transform="rotate(-90 28 28)"/>')
    chk = '<circle cx="28" cy="28" r="10" fill="#0F6B5C" stroke="#fff" stroke-width="2"/><path d="M23 28l3.5 3.5L33 25" stroke="#fff" stroke-width="2.4" fill="none"/>' if full else ""
    return f'<svg width="{size}" height="{size}" viewBox="0 0 56 56">{"".join(out)}{chk}</svg>'
def badge(sym, name, sub, col, prog, corner="", top=False):
    r = 30; circ = 2 * 3.14159 * r
    silver = '<circle cx="35" cy="35" r="34" fill="none" stroke="#B8C2CC" stroke-width="2.5"/>' if top else ""
    arc = f'<circle cx="35" cy="35" r="{r}" fill="none" stroke="#0F6B5C" stroke-width="4" stroke-linecap="round" stroke-dasharray="{circ*prog:.1f} {circ:.1f}" transform="rotate(-90 35 35)"/>' if prog > 0 else ""
    cn = f'<span style="position:absolute;right:2px;top:0;background:#0F6B5C;color:#fff;border:2px solid #fff;border-radius:10px;font-size:10px;font-weight:700;padding:0 5px">{corner}</span>' if corner else ""
    return (f'<div style="width:100px;text-align:center"><div style="position:relative;width:70px;height:70px;margin:0 auto">'
            f'<svg width="70" height="70" viewBox="0 0 70 70">{silver}<circle cx="35" cy="35" r="{r}" fill="none" stroke="#E1E6E3" stroke-width="4"/>{arc}'
            f'<circle cx="35" cy="35" r="22" fill="{col}" fill-opacity=".14"/></svg>'
            f'<span style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:{col};font-size:24px">{sym}</span>{cn}</div>'
            f'<div class="b sm" style="margin-top:4px">{name}</div><div class="mut sm">{sub}</div></div>')
NAV6 = '<div class="nav">' + "".join(f'<div class="{"a" if l == "Opiekun" else ""}"><span>{i}</span>{l}</div>' for i, l in [("⌂", "Pulpit"), ("♥", "Zwierzaki"), ("⟋", "Wyniki"), ("✚", "Leki"), ("⇪", "Dane"), ("◉", "Opiekun")]) + "</div>"
_g = f'''
<div class="pad">
 <div class="mut sm" style="margin:2px 0 6px">NA PULPICIE</div>
 <div class="card"{T(1)}><div class="row"><div class="b grow" style="font-size:16px">Opieka dziś</div><span class="tb">Opiekun ›</span></div>
  <div style="display:flex;gap:14px;margin-top:8px;text-align:center;font-size:12px">
   <div>{ring(0.5, None, 0)}<div>Pestka</div></div><div>{ring(1, 0, 1)}<div>Mruczek</div></div><div>{ring(1, 1, 1, True)}<div>Luna</div></div></div>
  <div class="row mut sm" style="margin-top:6px;gap:10px"{T(2)}><span><b style="color:#0F6B5C">●</b> Leki</span><span><b style="color:#6B4BA6">●</b> Dobrostan</span><span><b style="color:#9A6A00">●</b> Obserwacja</span></div></div>
 <div class="mut sm" style="margin:12px 0 6px">W KARCIE LEKI</div>
 <div class="card" style="border:1.5px solid #0F6B5C"{T(3)}><div class="mut sm">NAJBLIŻSZE DO PODANIA</div><div><b style="font-size:22px;color:#0F6B5C">20:00</b> <span class="mut sm">dziś, za 35 min</span></div>
  <div class="b sm" style="margin-top:6px">▾ 2 zwierzaki · 3 pozycje</div><div class="sm" style="color:#56635D;font-weight:600">Wykonane 1 z 3</div>
  <div style="font-size:14px;margin-top:4px"><b>Mruczek</b><br><span style="color:#0F6B5C">✔</span> Gastricaid 1,5 ml</div><div style="font-size:14px;margin-top:4px"><b>Pestka</b><br><span style="color:#56635D">○</span> Gastricaid 1,5 ml<br><span style="color:#56635D">○</span> Mycie zębów</div></div>
 <div class="h1" style="margin-top:14px">Opiekun</div>
 <div class="card"{T(4)}><div class="row"><b style="font-size:24px;color:#0F6B5C" class="grow">Poziom 7</b><span class="mut sm">4 210 pkt</span></div><div class="bar" style="height:8px"><i style="width:62%;background:#0F6B5C"></i></div><div class="mut sm" style="margin-top:6px">Do poziomu 8: 690 pkt</div></div>
 <h2 style="font-size:17px">Odznaki</h2>
 <div class="card" style="display:flex;justify-content:space-around;flex-wrap:wrap;gap:6px"{T(5)}>
  {badge("✚", "Leki na czas", "240 / 365", "#0F6B5C", 0.65, "II")}{badge("♥", "Dobrostan", "120 / 250", "#6B4BA6", 0.35, "I")}{badge("⚖", "Waga", "160", "#9A6A00", 1, "IV", True)}
  {badge("▦", "Tydzień za tygodniem", "", "#9A6A00", 1, "12")}{badge("✦", "Pierwszy zwierzak", "", "#0F6B5C", 1, "", True)}{badge("❖", "Kitku Łappt 2026", "31 grudnia", "#56635D", 0)}
  <div class="mut sm" style="width:100%;padding:4px 6px">Jeszcze 14 odznak do odkrycia.</div></div>
</div>{NAV6}'''
S.append(("opiekun", "Tryb grywalizacji", "Tryb, który nagradza za pamiętanie o codziennej opiece. Jest domyślnie włączony; wyłączysz go w Ustawieniach, w karcie Aplikacja.", page(_g), [
 (1, "<b>Opieka dziś</b> – trzy kółka przy każdym zwierzaku: <b>Leki</b>, <b>Dobrostan</b> i <b>Obserwacja</b>. Kółko przerywane znaczy, że zwierzak nie ma leków albo czynności. Obserwację zamyka dowolny wpis o zwierzaku z danego dnia: pomiar, objaw, kuweta albo notatka. Gdy wszystko jest zrobione, w środku pojawia się ✓. Najpierw widać zwierzaki, którym czegoś brakuje. Do 6 zwierzaków mieści się w jednym rzędzie, 7–12 w dwóch wyśrodkowanych, a przy większej liczbie kółka przewijają się w bok."),
 (2, "Legenda kolorów kółek – te same kolory mają symbole odznak."),
 (3, "W <b>Najbliższe do podania</b> odhaczasz kółkiem podany lek albo wykonaną czynność; nad listą jest licznik „Wykonane”, a pod listą przycisk <b>Wszystko zrobione</b> – zaznacza naraz całą porę. Pora odhaczona przed czasem (np. przed wyjazdem) znika z karty – pokazuje się następna, a powiadomienia o niej już nie będzie. Pora, która już minęła, zostaje w karcie, dopóki nie odhaczysz wszystkiego. Jeśli dziś minęła wcześniejsza pora z czymś nieodhaczonym, nad kartą pojawia się pasek <b>Pominięte do weryfikacji</b> – po rozwinięciu lista od początku dnia, „Podane wszystkie” i „Ukryj na dziś”. Gdy w karcie została miniona pora z czymś niezrobionym, przycisk <b>Przesuń pominięte na później</b> przenosi resztę do tego paska, a karta od razu pokazuje kolejną porę (tylko na tym telefonie, do końca dnia). Przycisk w powiadomieniu odhacza całą porę."),
 (4, "Karta <b>Opiekun</b> (ostatnia na pasku, tylko przy włączonym trybie): poziom (do 25), punkty i pasek do następnego poziomu. Punkty dają odhaczone leki i czynności, dni z obserwacją, pełne tygodnie, badania w terminie i odznaki. Odznaki są ułożone od ostatnio zdobytych. Nowy poziom, nowa odznaka albo jej wyższy poziom pokazują się raz na Pulpicie – kilka naraz w jednej wspólnej karcie, z przyciskiem „Zobacz w Opiekunie”."),
 (5, "W <b>trybie współpracy</b> karta ma też sekcję <b>Współpraca</b>: pasek dzisiejszych czynności podzielony kolorami na opiekunów i słupki ostatnich 7 dni (✓ – pełny dzień u wszystkich zwierzaków), a w „Najbliższe do podania” przy odhaczonej pozycji widać inicjał osoby, która ją odhaczyła. <b>Odznaki</b> – widać tylko zdobyte (dalsze poziomy już tak). Każda ma do pięciu poziomów: brąz, srebro, złoto, platyna, diament. Cyfra w rogu to zdobyty poziom, a turkusowy pasek – postęp do następnego; najwyższy poziom ma srebrną obwódkę. „Tydzień za tygodniem” zamiast cyfry liczy tygodnie, w których wszystkie zwierzaki miały codziennie pełne kółka. Dotknięcie odznaki pokazuje, co się liczy, i progi poziomów."),
]))
