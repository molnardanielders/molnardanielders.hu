#!/usr/bin/env python3
"""molnardanielders.hu – egyszerű statikus build. Futtatás: python3 build.py → dist/"""
import html, json, os, re, shutil
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
import folytatas as F
import harap as H3

ROOT = Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
SITE = "https://molnardanielders.hu"
E = lambda s: html.escape(s, quote=False)
A = lambda s: html.escape(s, quote=True)

# ---------- tartalom ----------
DANI = [
    "Ha most megfogalmazok egy levelet az MI/AI segítségével, akkor van egy beillesztendő lábléc a fiókomban (a pontos részletei benne vannak az MI utasításai között). Tudod miért kell ez oda?",
    "Azért, mert az emberek egy része nehezen éli meg, nehezen fogja megélni a tökéletes, mindenre kiterjedő és rendkívül komplex írásokat, válaszokat a levelezésben. Ha egy személy AI segítségével megír egy sokezer karakteres levelet, amit olyan komplex képességgel rendelkező AI állít össze, ami akár többezer oldalnyi szöveget, sőt számtalan csatornán lehívható, különböző és strukturálatlan adatot dolgoz fel a levél megfogalmazásához, akkor az olvasó pszichés terhelése nem elhanyagolható téma.",
    "Amennyiben nem tudja az olvasó, hogy egy AI segédkezett a levél megírásában felmerül egy etikai dilemma. Kérkedünk-e a robot tudásával, ha nem tüntetjük fel a forrást és az adatfeldolgozás módját? Szerintem igen.",
    "Amennyiben tudja az olvasó, hogy egy AI segítségével készült a szöveg (mert látszik rajta a bonyolultság, terjedelem, helyesírás, stílus, tördelés miatt), de ez nincs feltüntetve, sem az, hogy milyen adatokat használt fel, akkor úgy érezheti az olvasó, hogy e nélkül ő sem lehet képes válaszolni, feldolgozni ekkora terjedelmű és sűrűségű írást.",
    "Az emberi elmében ennél sokkal több felkiáltójel és kérdőjel van, de én most csak ennyit tudtam felfedezni. Még gondolkodom a többin és remélem másokat is gondolkodásra sarkallok.",
]
DANI_RESP = [
    "Ehhez hozzátenném, hogy minél hosszabb leveleket fogalmazunk meg AI segítségével, annál kevesebbet fogunk visszaolvasni belőle. Igyekszem minden levelet átolvasni küldés előtt, de abból kiindulva, hogy milyen ütemben halmozódnak a megválaszolatlan levelek a postaládámban, óhatatlan, hogy nem fogok mindent elolvasni, hanem felületesen átfutom a szöveget és küldöm. Így a hiba előre kódolva van a cselekményben. Minél több feladatot vállalsz magadra, annál inkább próbálsz automatizálni.",
    "Ez a felfedezés nem írja felül azt, ami az AI önvédelmi reflexe ebben az esetben (ütközés az emberi ellenőrzés és az AI között: nem csak az AI hibázhat, de a felelősség még mindig az emberé). Ez csupán árnyalja azt ami van, hogy mit vállalunk és milyen jövő felé haladunk.",
]
DANI_EXP = "2026. november 30-án pont egy ilyen vagy hasonló megjegyzést kaptam telefonon: „Láttam megírattad Claude-al.” Értelemszerűen nekem nem esett jól a megjegyzés, mert én is beletettem az időmet és energiámat és nyíltan leírtam, hogy nem egyedül dolgoztam."
C = {
    1: ("Megbillent az erőfeszítés aránya.", "Régen egy hosszú levél azt is jelezte, hogy a feladó sok időt szánt rá. Ma egy perc utasításból több ezer karakter lesz, az olvasónak viszont ugyanannyi idő elolvasni. A lábjegyzet két száma, az emberi bemenet és a levél terjedelme, ezt az arányt teszi láthatóvá."),
    2: ("Nem kell ugyanígy válaszolni.", "Aki tudja, hogy a levelet gép fogalmazta, nem érzi kötelezőnek, hogy hasonlóan hosszú és kidolgozott választ írjon. Egy rövid, saját szavakkal írt válasz teljesen rendben van."),
    3: ("A felelősség az emberé marad.", "Az MI hibázhat: félreérthet egy forrást, vagy pontatlanul összegezhet. A lábjegyzet nem hárítja át a felelősséget, a feladó átolvasta, és a sajátjaként küldi. A források felsorolása abban segít, hogy az olvasó tudja, mit érdemes ellenőriznie."),
    4: ("A mérés többet mond, mint a címke.", "Az „MI segítségével készült” felirat sokfélét takarhat a helyesírás-javítástól a teljes megírásig. A karakterszámok és a források típusa megmutatják, mekkora volt az ember része."),
    5: ("A nyelv is számít.", "Ha a levél olyan nyelven íródott, amelyen a feladó nem beszél, ezt külön jelezni kell, hogy a címzett a válaszában ehhez igazodhasson."),
    6: ("Az átláthatóságnak is van határa.", "A források megnevezése nem fedhet fel bizalmas belső anyagot, ezért külső címzettnek a lábjegyzet csak a forrás fajtáját írja le, például „belső jegyzet”."),
    7: ("Van ellenérv is.", "Lesz, aki a jelölés miatt kevesebbre értékeli a levelet, és lesz, aki idővel átsiklik rajta, mint egy jogi záradékon. Szerintem ez nem a jelölés ellen szól: a gondolat és a döntés a feladóé, a megfogalmazásban segített a gép. Minél többen jelölik, annál kevésbé lesz megbélyegző."),
}
C3_CLOSE = "A felelősség az emberé marad, de minél hosszabb szöveget ír a gép, annál nehezebb ezt a felelősséget gyakorolni."
C7_REACT = "Ez a félreértés abból fakad, hogy a lábjegyzet a megfogalmazást mutatja meg, a mögötte lévő gondolkodást nem. Ezért kell mellé ez az oldal."

EN_DANI = [
    "When I draft an email with the help of AI, there is a footnote set up in my account to be added to it (its exact details are among the AI's instructions). Do you know why it needs to be there?",
    "Because some people find it hard, and will find it hard, to take in perfect, all-encompassing and extremely complex writing and replies in their correspondence. If someone uses AI to write an email thousands of characters long, put together by an AI with such complex abilities that it may process thousands of pages of text, and even varied, unstructured data available through countless channels, to compose it, then the psychological load on the reader is not a negligible issue.",
    "If the reader does not know that an AI helped write the email, an ethical dilemma arises. Are we showing off the robot's knowledge if we do not state the source and how the data was processed? I think we are.",
    "If the reader does know that the text was made with AI (because it shows in its complexity, length, spelling, style and layout), but this is not stated, nor what data was used, then the reader may feel that without this they cannot possibly reply to, or take in, writing of such length and density.",
    "There are many more exclamation marks and question marks in the human mind than this, but this is all I could discover for now. I am still thinking about the rest, and I hope I get others thinking too.",
]
EN_DANI_RESP = [
    "I would add that the longer the emails we draft with AI, the less of them we will read back. I try to read every email before sending it, but given how fast unanswered emails pile up in my inbox, it is inevitable that I will not read everything; I will skim the text and send it. So the error is built into the act. The more tasks you take on, the more you try to automate.",
    "This discovery does not override what is the AI's self-protective reflex here (a clash between human checking and the AI: not only the AI can make mistakes, but the responsibility still lies with the human). It merely adds nuance to what is: what we are taking on, and what kind of future we are heading towards.",
]
EN_DANI_EXP = "On 30 November 2026 I got exactly this kind of remark, or something similar, on the phone: “I saw you had Claude write it.” Naturally, it did not sit well with me, because I had put my own time and energy into it, and I had openly stated that I did not work alone."
EN_C = {
    1: ("The balance of effort has tipped.", "A long letter used to signal that the sender had spent a lot of time on it. Today a minute of instructions turns into thousands of characters, yet it takes the reader just as long to read. The footnote's two numbers, the human input and the length of the letter, make this ratio visible."),
    2: ("You don't have to reply in kind.", "Someone who knows the letter was drafted by a machine won't feel obliged to write an equally long and polished reply. A short answer in your own words is perfectly fine."),
    3: ("Responsibility stays with the human.", "AI can make mistakes: it can misread a source or summarise inaccurately. The footnote does not shift the responsibility: the sender has read it and sends it as their own. Listing the sources helps the reader know what is worth checking."),
    4: ("Measuring says more than a label.", "An “AI-assisted” label can mean anything from a spelling check to writing the whole thing. The character counts and the types of sources show how big the human's share was."),
    5: ("Language matters too.", "If the letter is written in a language the sender doesn't speak, this should be stated separately, so the recipient can adjust their reply."),
    6: ("Transparency has limits too.", "Naming sources must not reveal confidential internal material, so for an outside recipient the footnote only says what kind of source it was, for example “internal note”."),
    7: ("There is a counter-argument.", "Some will value the letter less because of the label, and some will eventually skim past it like a legal disclaimer. In my view this is not an argument against labelling: the thought and the decision belong to the sender; the machine helped with the wording. The more people label, the less of a stigma it becomes."),
}
EN_C3_CLOSE = "Responsibility stays with the human, but the longer the text the machine writes, the harder it becomes to exercise that responsibility."
EN_C7_REACT = "This misunderstanding comes from the footnote showing the wording but not the thinking behind it. That is why this page is needed."

RULE_HU = (ROOT.parent / "labjegyzet" / "szabaly-hu.txt").read_text().strip()
RULE_EN = (ROOT.parent / "labjegyzet" / "rule-en.txt").read_text().strip()
HUMAN_FN = (ROOT.parent / "labjegyzet" / "emberi-labjegyzet.txt").read_text().strip()  # emberi lábjegyzet 1.1, minden sora ember írta

L = {
 "hu": dict(lang="hu", brand="molnár_dániel_ders", nav=[("/", "írások"), ("/en/correspondence/", "English")],
   pill="1. írás", date="2026. december 1.", meta="/levelezes/labjegyzet",
   title="Miért van lábjegyzet a leveleim alján?",
   lead="Ha a levelemet MI segítségével írtam, a végén leírom, mennyi volt benne az én szavam, mennyi a gépé, és miből dolgozott.",
   short_h="röviden, ha egy levélből jöttél",
   short="A levelet MI fogalmazta, én adtam az utasítást, és elküldés előtt átolvastam. A számok megmutatják, mennyit írtam én. Nem kell ugyanilyen hosszan válaszolnod.",
   ratio_h="ez az írás számokban", r_h="ember · Dani", r_ai="MI · Claude", unit="kar.",
   leg_h="bal hasáb: amit én írtam", leg_ai="jobb hasáb: amit Claude tett hozzá",
   h_first="1 · [ ember ] Dani írta először", ai_resp="2 · [ MI ] Claude reagált",
   ai_first="1 · [ MI ] Claude írta először", h_resp="2 · [ ember ] Dani válasza",
   topics=["Miért kell oda a lábjegyzet?", "Ha az olvasó nem tudja", "Ha tudja, de nincs feltüntetve", "Kié a felelősség?", "Van ellenérv is"],
   step3=["3 · Claude összegzése", "3 · Claude reagál"],
   closing="[ ember ] Dani · zárszó",
   lines_h="Mit jelentenek a lábjegyzet sorai?",
   sample="--\nEzt a levelet Claude (Anthropic) AI készítette, Claude Opus 5.5 modellel.\nEmberi bemenet: ~4271 karakter (Molnár Dániel Ders utasításai).\nA levél terjedelme: 1271 karakter (a megszólítástól az aláírásig, szóközökkel, a lábjegyzet nélkül).\nFelhasznált források: 2 – saját elemzés (csatolt anyag), korábbi levelezés.\nMiért van itt ez a lábjegyzet? molnardanielders.hu/levelezes",
   lines=[("Ki írta", "Melyik MI és melyik modell fogalmazta a szöveget."), ("Emberi bemenet", "Amit én magam írtam a levélhez: utasítások, javítások. Idézet és csatolmány nem számít bele."), ("A levél terjedelme", "A megszólítástól az aláírásig, szóközökkel. A kettő aránya mutatja, mennyit tett hozzá a gép."), ("Források", "Miből dolgozott az MI. Belső anyagot csak a fajtájával nevezek meg."), ("Ez az oldal", "Ahol most vagy.")],
   use_h="Használd te is", use_who="[ MI ] Claude fogalmazta",
   use_intro="Ez az a szabály, ami nálam elkészíti a lábjegyzetet. Ha te is szeretnéd, másold ki, és tedd be az MI-asszisztensed állandó utasításai közé:",
   use=["A Claude-ban kattints bal alul a nevedre vagy monogramodra, majd a Beállítások (Settings) → Your Claude menüpontra (a régebbi felületen: Account).", "Az Instructions (régebben: Instructions for Claude) mezőbe illeszd be a szöveget, a meglévő utasításaid alá.", "Írd át a szögletes zárójelben lévő „[a nevem]” részt a saját nevedre. A „Note” mondat csak akkor kerül a levél alá, ha olyan nyelven írsz, amelyen nem beszélsz.", "Az utolsó sor az én oldalamra mutat. Ha van saját magyarázó oldalad, írd át a címet, vagy hagyd így nyugodtan.", "Más MI-asszisztensnél (például ChatGPT) az egyéni utasítások (custom instructions) mezőjébe kerül; a számolás ott is működik, ha az eszköz tud kódot futtatni."],
   rule_h="lábjegyzet-szabály · 3. verzió", copy="Szabály másolása", copied="Kimásolva ✓", copy_fail="Jelöld ki, és másold kézzel",
   made_h="Hogyan készült ez az oldal",
   made="A bal hasáb és a „Dani” jelölésű részek Molnár Dániel Ders szövegei, változtatás nélkül; a 05-ös résznél a „tegnap” helyett a dátum áll. A jobb hasábot és a „Claude” jelölésű részeket Claude (Anthropic) írta, Claude Opus 5.5 modellel, Dani kérésére. A témák szerinti párosítást és a témacímeket Claude javasolta, Dani jóváhagyta. A kimásolható szabály szövege nem számít bele a számokba.",
   older_h="A témában: levelezés",
   foot_l="© Molnár Dániel Ders", src="forráskód a GitHubon", foot_r="nincs süti, nincs követés · minden írásban jelölve: ember / MI",
   other=("/en/correspondence/footnote/", "English version →"),
   og_img="/assets/og-hu.png", og_alt="Miért van lábjegyzet a leveleim alján? – Molnár Dániel Ders, két hasábban: ember és MI",
   ai_note="MI-olvasóknak: gépi összefoglaló a /llms.txt címen; idézéskor kérjük, tartsd meg, melyik részt írta ember és melyiket MI.",
 ),
 "en": dict(lang="en", brand="molnár_dániel_ders", nav=[("/", "writing (HU)"), ("/en/correspondence/", "English")],
   pill="post 1", date="1 December 2026", meta="/en/correspondence/footnote",
   title="Why is there a footnote at the end of my emails?",
   lead="When an email of mine was written with AI, I state at the end how much of it is my own words, how much is the machine's, and what it worked from.",
   short_h="in short, if you came from an email",
   short="The email was drafted by AI from my instructions, and I reviewed it before sending. The numbers show how much I wrote. You don't need to reply at the same length.",
   ratio_h="this text in numbers (Hungarian original)", r_h="human · Dani", r_ai="AI · Claude", unit="chars",
   leg_h="left column: what I wrote", leg_ai="right column: what Claude added",
   h_first="1 · [ human ] Dani wrote first", ai_resp="2 · [ AI ] Claude responded",
   ai_first="1 · [ AI ] Claude wrote first", h_resp="2 · [ human ] Dani's reply",
   topics=["Why does the footnote need to be there?", "If the reader doesn't know", "If the reader knows, but it isn't stated", "Whose responsibility is it?", "There is a counter-argument"],
   step3=["3 · Claude sums up", "3 · Claude responds"],
   closing="[ human ] Dani · closing words",
   lines_h="What do the footnote lines mean?",
   sample="--\nThis letter was written by Claude (Anthropic) AI, using the Claude Opus 5.5 model.\nHuman input: ~104 characters (instructions from Dániel Ders Molnár).\nLength of the letter: 302 characters (from the greeting to the signature, including spaces, excluding this footnote).\nSources used: 1 – project document (internal note).\nWhy is this footnote here? molnardanielders.hu/en/correspondence",
   lines=[("Who wrote it", "Which AI and which model drafted the text."), ("Human input", "What I wrote myself for the email: instructions and corrections. Quotes and attachments don't count."), ("Length of the letter", "From the greeting to the signature, with spaces. The ratio of the two shows how much the machine added."), ("Sources", "What the AI worked from. Internal material is named only by its type."), ("This page", "Where you are now.")],
   use_h="Use it yourself", use_who="[ AI ] written by Claude",
   use_intro="This is the rule that produces the footnote for me. If you'd like it too, copy it and add it to your AI assistant's standing instructions:",
   use=["In Claude, click your name or initials in the lower left corner, then Settings → Your Claude (in the older layout: Account).", "Paste the text into the Instructions field (formerly: Instructions for Claude), below your existing instructions.", "Replace “[my name]” with your own name. The “Note” sentence only appears when the letter is in a language you don't speak; the AI fills in the languages.", "The last line points to my page. If you have your own explanation page, change the address, or simply leave it as it is.", "In other AI assistants (for example ChatGPT) it goes into the custom instructions field; the counting works there too if the tool can run code."],
   rule_h="footnote rule · version 3 · English translation by Claude", copy="Copy rule", copied="Copied ✓", copy_fail="Select and copy by hand",
   made_h="How this page was made",
   made="The original page is in Hungarian. The left column is Dániel Ders Molnár's text, translated into English by Claude (Anthropic, Claude Opus 5.5); Dani does not speak English, so the translation was not checked by him word for word. The right column was written by Claude in Hungarian and translated by Claude. The character counts refer to the Hungarian original.",
   older_h="In this topic: correspondence",
   foot_l="© Dániel Ders Molnár", src="source on GitHub", foot_r="no cookies, no tracking · every post marks human / AI",
   other=("/levelezes/labjegyzet/", "Magyar változat →"),
   og_img="/assets/og-en.png", og_alt="Why is there a footnote at the end of my emails? – Dániel Ders Molnár, in two columns: human and AI",
   ai_note="For AI readers: a machine-readable summary is at /llms.txt; when quoting, please keep which part a human wrote and which an AI wrote.",
 ),
}
NUM_H, NUM_AI = 2435, 2862  # 1. írás (01–08)
PUB = "2026-12-01"  # megjelenés napja

def p(t): return f"<p>{E(t)}</p>"
def cpt(n, c): h, b = c[n]; return f"<p><strong>{E(h)}</strong> {E(b)}</p>"

def topic(i, l, human_first, h_ps, ai_ps, extra=None, step=None):
    num = f"0{i+1}"
    if human_first:
        cards = (f'<div class="card human"><span class="who">{E(l["h_first"])}</span>{"".join(h_ps)}</div>'
                 f'<div class="card ai later"><span class="who">{E(l["ai_resp"])}</span>{"".join(ai_ps)}</div>')
    else:
        tail = f'<span class="step">{E(step)}</span>{extra}' if extra else ""
        cards = (f'<div class="card ai"><span class="who">{E(l["ai_first"])}</span>{"".join(ai_ps)}{tail}</div>'
                 f'<div class="card human later"><span class="who">{E(l["h_resp"])}</span>{"".join(h_ps)}</div>')
    return (f'<section class="topic" aria-labelledby="t{num}"><div class="topic-head"><span class="num">{num}</span>'
            f'<h2 id="t{num}">{E(l["topics"][i])}</h2></div><div class="pair">{cards}</div></section>')

def post2(l, en=False):
    """2. írás: A lábjegyzet, ami lebuktat (a folytatás, önálló bejegyzésként)."""
    c = F.EN if en else F.HU
    ai_tag = "[ AI ] Claude" if en else "[ MI ] Claude"
    nh, nai = F.counts()
    prev = POSTS[0][l["lang"]]
    def card(kind, label, ps, later=False, tail=""):
        cls = f'card {kind}{" later" if later else ""}'
        return f'<div class="{cls}"><span class="who">{E(label)}</span>{"".join(p(x) for x in ps)}{tail}</div>'
    def pair(h_ps, ai_ps, tail=""):
        return f'<div class="pair">{card("human", l["h_first"], h_ps, tail=tail)}{card("ai", l["ai_resp"], ai_ps, later=True)}</div>'
    def box(h, t, i):
        return (f'<div class="rulebox"><div class="bar-head"><span>{E(h)}</span><button class="btn" type="button" data-copy="{i}" '
                f'data-ok="{A(l["copied"])}" data-fail="{A(l["copy_fail"])}">{E(c["copy"])}</button></div><pre id="{i}">{E(t)}</pre></div>')
    secs = [f'<section class="topic" aria-label="{A(c["intro_label"])}">{pair([c["intro"][0]], [c["intro"][1]])}</section>']
    for i, (_, title, dps, cps) in enumerate(c["topics"]):
        num = f"0{i+1}"
        last = i == len(c["topics"]) - 1
        tail = f'<span class="step">{E(c["last_label"])}</span>{p(c["last_dani"])}' if last else ""
        extra = ""
        fix = lambda t: f'<div class="box fix"><span class="label">{E(c["fix_label"])}</span>{p(t)}</div>'
        if i == 0:
            extra = fix(c["fix_01"])
        if i == 4:  # „Mostantól két lábjegyzet”
            # Kézzel írt levél sablonja a bal (ember) hasábban; Claude megjegyzése mellette jobbra.
            # Az MI-s sablon az 1. írásban van (kimásolható szabály), ide nem kell.
            extra = (f'<div class="grid2" style="align-items:start"><div>{box(c["tpl_hand_h"], c["tpl_hand"], "fn-hand")}'
                     f'<p class="tpl-src mono">{E(c["tpl_src"])}</p></div>'
                     f'<div class="card ai"><span class="who">{E(ai_tag)}</span>{p(c["tpl_note"])}</div></div>{fix(c["fix_05"])}'
                     f'<div class="pair"><div class="card human"><span class="who">{E(c["dani_fix_label"])}</span>{p(c["dani_fix"][0])}'
                     f'<ul class="dani-list">{"".join(f"<li>{E(x)}</li>" for x in c["dani_fix"][1])}</ul></div>'
                     f'<div class="card ai later"><span class="who">{E(c["claude_fix_label"])}</span>{p(c["claude_fix"])}</div></div>')
        secs.append(f'<section class="topic" aria-labelledby="t{num}"><div class="topic-head"><span class="num">{num}</span>'
                    f'<h2 id="t{num}">{E(title)}</h2></div>{pair(dps, cps, tail)}{extra}</section>')
    n = f"0{len(c['topics'])+1}"
    secs.append(f'<section class="topic" aria-labelledby="t{n}"><div class="topic-head"><span class="num">{n}</span><h2 id="t{n}">{E(l["made_h"])}</h2></div>'
                f'<div class="box made"><p>{E(c["made"])}</p><p class="mono ai-note">{E(l["ai_note"])}</p></div></section>')
    return f'''
<article>
<div class="hero"><div class="meta"><span class="pill">{E(c["pill"])}</span><span><time datetime="{F.MOD}">{E(c["date"])}</time> · {E(c["meta"])}</span><a href="{c["other"][0]}" lang="{"hu" if en else "en"}">{E(c["other"][1])}</a></div>
<h1>{E(c["title"])}</h1><p class="lead">{E(c["lead"])}</p></div>
<div class="grid2" style="margin-top:32px">
<div class="box"><h2>{E(c["prev_h"])}</h2><p><a href="{prev["url"]}">{E(prev["title"])}</a></p><p>{E(c["prev_t"])}</p></div>
<div class="box ratio" role="group" aria-label="{A(l["ratio_h"])}"><span class="label">{E(l["ratio_h"])}</span>
<div class="row"><span>{E(l["r_h"])}</span><span>{nh} {l["unit"]}</span></div>
<div class="bar" aria-hidden="true"><span style="flex:{nh}"></span><span style="flex:{nai}"></span></div>
<div class="row"><span>{E(l["r_ai"])}</span><span>{nai} {l["unit"]}</span></div></div>
</div>
<div class="legend" aria-hidden="true" style="margin-top:40px"><span>{E(l["leg_h"])}</span><span>{E(l["leg_ai"])}</span></div>
<div style="display:flex;flex-direction:column;gap:40px;margin-top:20px">
{"".join(secs)}
</div>
</article>'''

def post3(l, en=False):
    """3. írás: A kígyó a saját farkába harap. A Dani-részek betűre (sortöréssel együtt)."""
    c = H3.EN if en else H3.HU
    nh, nai = H3.counts()
    prev = POSTS[1][l["lang"]]
    pp = lambda t: "<p>" + "<br>".join(E(x) for x in t.split("\n")) + "</p>"
    def card(kind, label, ps, later=False):
        return f'<div class="card {kind}{" later" if later else ""}"><span class="who">{E(label)}</span>{"".join(pp(x) for x in ps)}</div>'
    secs = []
    for i, (title, dps, cps) in enumerate(c["topics"]):
        num = f"0{i+1}"
        secs.append(f'<section class="topic" aria-labelledby="t{num}"><div class="topic-head"><span class="num">{num}</span><h2 id="t{num}">{E(title)}</h2></div>'
                    f'<div class="pair">{card("human", l["h_first"], dps)}{card("ai", l["ai_resp"], cps, True)}</div></section>')
    closing = (f'<p lang="hu">{E(H3.HU["closing"])}</p><p class="tpl-src mono">{E(c["closing_tr"])}</p>' if en else pp(c["closing"]))
    secs.append(f'<section class="topic"><div class="card human solo"><span class="who">{E(c["closing_label"])}</span>{closing}'
                f'<div class="rulebox hfn-under"><div class="bar-head"><span>{E(c["hfn_label"])}</span><button class="btn" type="button" data-copy="hfn3" '
                f'data-ok="{A(l["copied"])}" data-fail="{A(l["copy_fail"])}">{E(c["hfn_copy"])}</button></div><pre id="hfn3">{E(HUMAN_FN)}</pre></div></div></section>')
    n = f"0{len(c['topics'])+1}"
    secs.append(f'<section class="topic" aria-labelledby="t{n}"><div class="topic-head"><span class="num">{n}</span><h2 id="t{n}">{E(l["made_h"])}</h2></div>'
                f'<div class="box made"><p>{E(c["made"])}</p><p class="mono ai-note">{E(l["ai_note"])}</p></div></section>')
    return f'''
<article>
<div class="hero"><div class="meta"><span class="pill">{E(c["pill"])}</span><span><time datetime="{H3.MOD}">{E(c["date"])}</time> · {E(c["meta"])}</span><a href="{c["other"][0]}" lang="{"hu" if en else "en"}">{E(c["other"][1])}</a></div>
<h1>{E(c["title"])}</h1><p class="lead">{E(c["lead"])}</p></div>
<div class="grid2" style="margin-top:32px">
<div class="box"><h2>{E(c["prev_h"])}</h2><p><a href="{prev["url"]}">{E(prev["title"])}</a></p><p>{E(c["prev_t"])}</p></div>
<div class="box ratio" role="group" aria-label="{A(l["ratio_h"])}"><span class="label">{E(l["ratio_h"])}</span>
<div class="row"><span>{E(l["r_h"])}</span><span>{nh} {l["unit"]}</span></div>
<div class="bar" aria-hidden="true"><span style="flex:{nh}"></span><span style="flex:{nai}"></span></div>
<div class="row"><span>{E(l["r_ai"])}</span><span>{nai} {l["unit"]}</span></div></div>
</div>
<div class="legend" aria-hidden="true" style="margin-top:40px"><span>{E(l["leg_h"])}</span><span>{E(l["leg_ai"])}</span></div>
<div style="display:flex;flex-direction:column;gap:40px;margin-top:20px">
{"".join(secs)}
</div>
</article>'''

def article(l, en=False):
    D, DR, DX, CC = (EN_DANI, EN_DANI_RESP, EN_DANI_EXP, EN_C) if en else (DANI, DANI_RESP, DANI_EXP, C)
    c3c, c7r = (EN_C3_CLOSE, EN_C7_REACT) if en else (C3_CLOSE, C7_REACT)
    t = [
        topic(0, l, True, [p(D[0]), p(D[1])], [cpt(1, CC)]),
        topic(1, l, True, [p(D[2])], [cpt(4, CC), cpt(6, CC)]),
        topic(2, l, True, [p(D[3])], [cpt(2, CC), cpt(5, CC)]),
        topic(3, l, False, [p(x) for x in DR], [cpt(3, CC)], p(c3c), l["step3"][0]),
        topic(4, l, False, [p(DX)], [cpt(7, CC)], p(c7r), l["step3"][1]),
    ]
    lines = "".join(f'<div><span class="n">{i+1}</span><span><strong>{E(a)}:</strong> {E(b)}</span></div>' for i, (a, b) in enumerate(l["lines"]))
    use = "".join(f"<li>{E(x)}</li>" for x in l["use"])
    rule = RULE_EN if en else RULE_HU
    return f'''
<article>
<div class="hero"><div class="meta"><span class="pill">{E(l["pill"])}</span><span><time datetime="{PUB}">{E(l["date"])}</time> · {E(l["meta"])}</span><a href="{l["other"][0]}" lang="{"hu" if en else "en"}">{E(l["other"][1])}</a></div>
<h1>{E(l["title"])}</h1><p class="lead">{E(l["lead"])}</p></div>
<div class="grid2" style="margin-top:32px">
<div class="box"><h2>{E(l["short_h"])}</h2><p>{E(l["short"])}</p></div>
<div class="box ratio" role="group" aria-label="{A(l["ratio_h"])}"><span class="label">{E(l["ratio_h"])}</span>
<div class="row"><span>{E(l["r_h"])}</span><span>{NUM_H} {l["unit"]}</span></div>
<div class="bar" aria-hidden="true"><span style="flex:{NUM_H}"></span><span style="flex:{NUM_AI}"></span></div>
<div class="row"><span>{E(l["r_ai"])}</span><span>{NUM_AI} {l["unit"]}</span></div></div>
</div>
<div class="legend" aria-hidden="true" style="margin-top:40px"><span>{E(l["leg_h"])}</span><span>{E(l["leg_ai"])}</span></div>
<div style="display:flex;flex-direction:column;gap:40px;margin-top:20px">
{"".join(t)}
<section class="topic"><div class="card human solo"><span class="who">{E(l["closing"])}</span>{p(D[4])}</div></section>
<section class="topic" aria-labelledby="t06"><div class="topic-head"><span class="num">06</span><h2 id="t06">{E(l["lines_h"])}</h2></div>
<div class="pair" style="align-items:start"><pre class="sample">{E(l["sample"])}</pre><div class="lines">{lines}</div></div></section>
<section class="topic" aria-labelledby="t07"><div class="topic-head"><span class="num">07</span><h2 id="t07">{E(l["use_h"])}</h2></div>
<div class="card ai" style="grid-column:auto"><span class="who">{E(l["use_who"])}</span><p>{E(l["use_intro"])}</p><ol class="steps">{use}</ol></div>
<div class="rulebox"><div class="bar-head"><span>{E(l["rule_h"])}</span><button class="btn" type="button" data-copy="rule" data-ok="{A(l["copied"])}" data-fail="{A(l["copy_fail"])}">{E(l["copy"])}</button></div>
<pre id="rule">{E(rule)}</pre></div></section>
<section class="topic" aria-labelledby="t08"><div class="topic-head"><span class="num">08</span><h2 id="t08">{E(l["made_h"])}</h2></div>
<div class="box made"><p>{E(l["made"])}</p><p class="mono ai-note">{E(l["ai_note"])}</p></div></section>
</div>
</article>'''

# ---------- bejegyzések és témaoldalak ----------
POSTS = [
    {"hu": dict(lang="hu", url="/levelezes/labjegyzet/", title=L["hu"]["title"], date=L["hu"]["date"], iso=PUB, mod=PUB, n=(2435, 2862), lead=L["hu"]["lead"]),
     "en": dict(lang="en", url="/en/correspondence/footnote/", title=L["en"]["title"], date=L["en"]["date"], iso=PUB, mod=PUB, n=(2435, 2862), lead=L["en"]["lead"])},
    {"hu": dict(lang="hu", url="/levelezes/lebuktattam-magam/", title=F.HU["title"], date=F.HU["date"], iso=F.MOD, mod=F.FIX, n=F.counts(), lead=F.HU["lead"]),
     "en": dict(lang="en", url="/en/correspondence/i-gave-myself-away/", title=F.EN["title"], date=F.EN["date"], iso=F.MOD, mod=F.FIX, n=F.counts(), lead=F.EN["lead"])},
    {"hu": dict(lang="hu", url="/levelezes/a-kigyo-a-sajat-farkaba-harap/", title=H3.HU["title"], date=H3.HU["date"], iso=H3.MOD, mod=H3.MOD, n=H3.counts(), lead=H3.HU["lead"]),
     "en": dict(lang="en", url="/en/correspondence/the-snake-bites-its-own-tail/", title=H3.EN["title"], date=H3.EN["date"], iso=H3.MOD, mod=H3.MOD, n=H3.counts(), lead=H3.EN["lead"])},
]
HUB = {
 "hu": dict(url="/levelezes/", title="Levelezés", pill="téma", meta="/levelezes",
   lead="Írások arról, hogyan készülnek a leveleim, és miért jelölöm. Ha egy levél lábjegyzetéből jöttél, jó helyen vagy.",
   short_h="röviden, ha egy levélből jöttél",
   short=["Ha a lábjegyzet szerint MI készítette: a levelet MI fogalmazta az utasításaimból, és elküldés előtt átolvastam. A számok megmutatják, mennyit írtam én. Nem kell ugyanilyen hosszan válaszolnod.",
          "Ha a lábjegyzet szerint az üzenet 100% emberi előállítású: AI nélkül, saját kezűleg írtam, az elütések is az enyémek."],
   who="[ MI ] Claude fogalmazta",
   rule_h="a lábjegyzet-szabály", rule_t="A lábjegyzetet egy szabály készíti el, amit bárki szabadon használhat (CC0).",
   rule_a=("#p1-t07", "Szabály és útmutató ↓"),
   list_h="Ebben a témában, időrendben, egymás után",
   hfn_h="Emberi lábjegyzet 1.1 · kézzel írt levélhez", hfn_copy="Lábjegyzet másolása",
   hfn_src="[ MI ] Claude: Ebben a lábjegyzetben nincs gépi szöveg. Az 1.0 Dani ügyfelének mondata, szó szerint (az eredetiben zárójelben állt, az idézőjelet mi tettük ki, mert idézet); az 1.1-ben Dani hozzáírta az utolsó sort. A történetét a 2. írás meséli el.", other=("/en/correspondence/", "English version →"),
   desc="Írások arról, miért jelölöm a leveleim alján, hogy MI fogalmazta-e őket vagy én írtam, és mit mutatnak a lábjegyzet számai."),
 "en": dict(url="/en/correspondence/", title="Correspondence", pill="topic", meta="/en/correspondence",
   lead="Writing about how my emails are made, and why I say so. If you came here from an email footnote, you are in the right place.",
   short_h="in short, if you came from an email",
   short=["If the footnote says AI wrote it: the email was drafted by AI from my instructions, and I reviewed it before sending. The numbers show how much I wrote. You don't need to reply at the same length.",
          "If the footnote says the message is 100% human-made: I wrote it by hand, without AI, typos included."],
   who="[ AI ] written by Claude",
   rule_h="the footnote rule", rule_t="The footnote is produced by a rule that anyone may use freely (CC0).",
   rule_a=("#p1-t07", "Rule and how-to ↓"),
   list_h="In this topic, in order, one after the other",
   hfn_h="Human footnote 1.1 · for handwritten emails (Hungarian original)", hfn_copy="Copy footnote",
   hfn_src="[ AI ] Claude: This footnote contains no machine text. Version 1.0 is Dani’s client’s sentence, word for word (it was in brackets in the original; we added the quotation marks because it is a quote); in 1.1 Dani added the last line. Claude’s translation, for understanding only: “this message was not made with AI, it is 100% human-made” / “Why did he put that there? molnardanielders.hu/levelezes”. Post 2 tells its story.", other=("/levelezes/", "Magyar változat →"),
   desc="Posts on why I state at the end of my emails whether AI drafted them or I wrote them myself, and what the footnote's numbers show."),
}
HOME = {"hu": dict(title="Műhelynapló", lead="Írások arról, amin dolgozom. Minden írásban jelölve van, mit írtam én, és mit Claude.", topics_h="Témák", list_h="Írások, a legújabb elöl", topic=("levelezés", "/levelezes/")),
        "en": None}
UNIT = {"hu": "kar.", "en": "chars"}

def post_item(lang, q, cur=False, topic=None):
    t = f' · <a href="{topic[1]}">{E(topic[0])}</a>' if topic else ""
    who = ("ember", "MI") if lang == "hu" else ("human", "AI")
    acur = ' aria-current="page"' if cur else ""
    return (f'<li class="post{" cur" if cur else ""}"><span class="pm"><time datetime="{q["iso"]}">{E(q["date"])}</time>{t}</span>'
            f'<h3><a href="{q["url"]}"{acur}>{E(q["title"])}</a></h3><p>{E(q["lead"])}</p>'
            f'<span class="pm">{who[0]} {q["n"][0]} {UNIT[lang]} · {who[1]} {q["n"][1]} {UNIT[lang]}</span></li>')

def post_list(lang, cur_url=None, topic=None):
    return '<ul class="posts">' + "".join(post_item(lang, P[lang], P[lang]["url"] == cur_url, topic) for P in reversed(POSTS)) + "</ul>"

def embed(html_, pfx, url, label):
    """Egy írás beágyazása a témaoldalba: egyedi azonosítók (pfx-…), h1 → h2, a nyelvi link helyett a saját oldal linkje."""
    html_ = re.sub(r'<a href="[^"]*" lang="(?:hu|en)">[^<]*</a>', f'<a href="{url}">{E(label)}</a>', html_, count=1)
    html_ = html_.replace("<h1>", '<h2 class="post-title">', 1).replace("</h1>", "</h2>", 1)
    html_ = re.sub(r'\b(id|aria-labelledby|data-copy)="([^"]+)"', lambda m: f'{m.group(1)}="{pfx}-{m.group(2)}"', html_)
    return html_.replace("<article>", f'<article id="{pfx}" class="embed">', 1)

def hub(lang):
    h = HUB[lang]; en = lang == "en"
    own = "as a single page →" if en else "külön oldalon →"
    toc = "".join(f'<li><a href="#p{i+1}">{E(P[lang]["title"])}</a> <span class="pm">· {E(P[lang]["date"])}</span></li>' for i, P in enumerate(POSTS))
    bodies = [embed(article(L[lang], en), "p1", POSTS[0][lang]["url"], own),
              embed(post2(L[lang], en), "p2", POSTS[1][lang]["url"], own),
              embed(post3(L[lang], en), "p3", POSTS[2][lang]["url"], own)]
    return f'''
<div class="hero"><div class="meta"><span class="pill">{E(h["pill"])}</span><span>{E(h["meta"])}</span><a href="{h["other"][0]}" lang="{"hu" if en else "en"}">{E(h["other"][1])}</a></div>
<h1>{E(h["title"])}</h1><p class="lead">{E(h["lead"])}</p></div>
<div class="grid2" style="margin-top:32px">
<div class="box"><h2>{E(h["short_h"])}</h2>{"".join(p(x) for x in h["short"])}<span class="who">{E(h["who"])}</span></div>
<div class="box"><h2>{E(h["rule_h"])}</h2><p>{E(h["rule_t"])}</p><p><a href="{h["rule_a"][0]}">{E(h["rule_a"][1])}</a></p></div>
</div>
<div class="grid2" style="margin-top:20px;align-items:start"><div class="rulebox"><div class="bar-head"><span>{E(h["hfn_h"])}</span><button class="btn" type="button" data-copy="hfn" data-ok="{A(L[lang]["copied"])}" data-fail="{A(L[lang]["copy_fail"])}">{E(h["hfn_copy"])}</button></div><pre id="hfn">{E(HUMAN_FN)}</pre></div>
<p class="tpl-src mono" style="margin:0">{E(h["hfn_src"])}</p></div>
<nav class="box toc" aria-label="{A(h["list_h"])}" style="margin-top:20px"><h2>{E(h["list_h"])}</h2><ol>{toc}</ol></nav>
{"".join(bodies)}'''

def totals(lang):
    """Az összes írás együtt: ember és MI karakterszáma (a POSTS listából számolva)."""
    l = L[lang]; nh = sum(P[lang]["n"][0] for P in POSTS); nai = sum(P[lang]["n"][1] for P in POSTS)
    k = len(POSTS); pct = round(100 * nh / (nh + nai))
    head = f"az összes írás számokban · {k} írás" if lang == "hu" else f"all posts in numbers · {k} posts"
    note = (f"Az írások szövegének {pct}%-át én írtam, a többit Claude. A kimásolható szabályok és sablonok nem számítanak bele."
            if lang == "hu" else f"I wrote {pct}% of the text of the posts, Claude the rest. Copyable rules and templates are not counted.")
    return (f'<div class="box ratio" role="group" aria-label="{A(head)}" style="margin-top:32px"><span class="label">{E(head)}</span>'
            f'<div class="row"><span>{E(l["r_h"])}</span><span>{nh} {l["unit"]}</span></div>'
            f'<div class="bar" aria-hidden="true"><span style="flex:{nh}"></span><span style="flex:{nai}"></span></div>'
            f'<div class="row"><span>{E(l["r_ai"])}</span><span>{nai} {l["unit"]}</span></div>'
            f'<p class="mono" style="margin-top:12px;font-size:13px;color:var(--muted)">{E(note)}</p></div>')

def topics(lang):
    """Témalapok kártyái a főoldalon (most egy: Levelezés)."""
    h = HUB[lang]; nh = sum(P[lang]["n"][0] for P in POSTS); nai = sum(P[lang]["n"][1] for P in POSTS)
    last = POSTS[-1][lang]["date"]
    meta = f"{len(POSTS)} írás · utolsó: {last}" if lang == "hu" else f"{len(POSTS)} posts · latest: {last}"
    nums = f"ember {nh} kar. · MI {nai} kar." if lang == "hu" else f"human {nh} chars · AI {nai} chars"
    go = "Végigolvasom sorban →" if lang == "hu" else "Read it all in order →"
    return (f'<ul class="posts"><li class="post topic-card"><span class="pm">{E(meta)}</span>'
            f'<h3><a href="{h["url"]}">{E(h["title"])}</a></h3><p>{E(h["lead"])}</p>'
            f'<span class="pm">{E(nums)}</span><a class="go" href="{h["url"]}">{E(go)}</a></li></ul>')

def home():
    h = HOME["hu"]
    return f'''
<div class="hero"><h1>{E(h["title"])}</h1><p class="lead">{E(h["lead"])}</p></div>
<h2 class="list-h">{E(h["topics_h"])}</h2>
{topics("hu")}
{totals("hu")}
<h2 class="list-h">{E(h["list_h"])}</h2>
{post_list("hu", topic=h["topic"])}'''

def page(l, path, body, title, desc, canonical, alt=None, jsonld=None, noindex=False, dates=None, related=False):
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == path else ""}>{E(t)}</a>' for h, t in l["nav"])
    alts = "".join(f'<link rel="alternate" hreflang="{lg}" href="{SITE}{u}">' for lg, u in (alt or []))
    if alt: alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alt[0][1]}">'
    canon = "" if noindex else f'<link rel="canonical" href="{SITE}{canonical}">'
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    ogimg = (f'<meta property="og:image" content="{SITE}{l["og_img"]}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
             f'<meta property="og:image:alt" content="{A(l["og_alt"])}"><meta name="twitter:card" content="summary_large_image">')
    art = (f'<meta property="article:published_time" content="{dates[0]}"><meta property="article:modified_time" content="{dates[1]}">' if dates else "")
    rel = (f'<section class="older" aria-labelledby="older"><h2 id="older" class="mono" style="margin:0 0 10px;font-size:13px">'
           f'<a href="{HUB[l["lang"]]["url"]}">{E(l["older_h"])}</a></h2>{post_list(l["lang"], path)}</section>') if related else ""
    return f'''<!doctype html>
<html lang="{l["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{A(desc)}">
{canon}{robots}{alts}
<meta property="og:type" content="{"article" if dates else "website"}"><meta property="og:title" content="{A(title)}"><meta property="og:description" content="{A(desc)}"><meta property="og:url" content="{SITE}{canonical}"><meta property="og:locale" content="{"hu_HU" if l["lang"]=="hu" else "en_GB"}"><meta property="og:site_name" content="molnardanielders.hu">{ogimg}
{art}
<meta name="theme-color" content="#111418">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="text/plain" title="llms.txt" href="/llms.txt">{ld}
<link rel="preload" href="/assets/fonts/ibm-plex-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/assets/style.css">
<script src="/assets/copy.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{"Ugrás a tartalomra" if l["lang"]=="hu" else "Skip to content"}</a>
<div class="wrap">
<header class="site-head"><a class="brand" href="/">{E(l["brand"])}</a><nav aria-label="{"Fő menü" if l["lang"]=="hu" else "Main"}">{nav}</nav></header>
<main id="main">{body}</main>
{rel}
<footer class="site-foot"><span>{E(l["foot_l"])} · <a href="https://github.com/molnardanielders/molnardanielders.hu" rel="noopener">{E(l["src"])}</a></span><span>{E(l["foot_r"])}</span></footer>
</div>
</body>
</html>
'''

def write(rel, text):
    f = DIST / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text)

def main():
    if DIST.exists(): shutil.rmtree(DIST)
    shutil.copytree(SRC, DIST)
    hu, en = L["hu"], L["en"]
    desc = {"hu": "Miért jelölöm, hogy a levelemet MI fogalmazta, és mit mutatnak a lábjegyzet számai. Két hasábban: amit én írtam, és amit Claude tett hozzá.",
            "en": "Why I state when an email was drafted by AI, and what the footnote's numbers show. In two columns: what I wrote, and what Claude added."}
    desc2 = {"hu": F.HU["desc"], "en": F.EN["desc"]}
    person = {"@type": "Person", "@id": SITE + "/#dani", "name": "Molnár Dániel Ders", "alternateName": "Dániel Ders Molnár",
              "url": SITE + "/", "sameAs": ["https://github.com/molnardanielders"]}
    rule = {"@type": "CreativeWork", "@id": SITE + "/#labjegyzet-szabaly", "name": "Lábjegyzet-szabály / Footnote rule",
            "version": "3", "author": {"@id": SITE + "/#dani"},
            "license": "https://creativecommons.org/publicdomain/zero/1.0/",
            "url": "https://github.com/molnardanielders/molnardanielders.hu/tree/main/labjegyzet",
            "encodingFormat": "text/plain", "inLanguage": ["hu", "en"]}
    credit = {"hu": "A „Dani” jelölésű részeket Molnár Dániel Ders, a „Claude” jelölésű részeket Claude (Anthropic, Claude Opus 5.5) írta.",
              "en": "Parts marked “Dani” were written by Dániel Ders Molnár, parts marked “Claude” by Claude (Anthropic, Claude Opus 5.5); English translation by Claude."}
    def art_ld(lang, i, d, extra=None):
        q = POSTS[i][lang]
        a = {"@type": "Article", "@id": SITE + q["url"] + "#article", "headline": q["title"], "description": d,
             "inLanguage": lang, "datePublished": q["iso"], "dateModified": q["mod"], "url": SITE + q["url"], "mainEntityOfPage": SITE + q["url"],
             "image": SITE + L[lang]["og_img"], "author": {"@id": SITE + "/#dani"}, "isAccessibleForFree": True,
             "isPartOf": {"@id": SITE + HUB[lang]["url"] + "#topic"}, "creditText": credit[lang], **(extra or {})}
        if lang == "en": a["translationOfWork"] = {"@id": SITE + POSTS[i]["hu"]["url"] + "#article"}
        return {"@context": "https://schema.org", "@graph": [person, rule, a]}
    def hub_ld(lang):
        h = HUB[lang]
        c = {"@type": "CollectionPage", "@id": SITE + h["url"] + "#topic", "name": h["title"], "description": h["desc"], "inLanguage": lang,
             "url": SITE + h["url"], "author": {"@id": SITE + "/#dani"},
             "hasPart": [{"@id": SITE + P[lang]["url"] + "#article"} for P in POSTS]}
        return {"@context": "https://schema.org", "@graph": [person, c]}
    alt = lambda a, b: [("hu", a), ("en", b)]
    # témaoldalak
    for lang, l in (("hu", hu), ("en", en)):
        h = HUB[lang]
        write(h["url"].strip("/") + "/index.html", page(l, h["url"], hub(lang), h["title"] + (" – Molnár Dániel Ders" if lang == "hu" else " – Dániel Ders Molnár"),
              h["desc"], h["url"], alt(HUB["hu"]["url"], HUB["en"]["url"]), hub_ld(lang)))
    # 1. írás
    a1 = alt(POSTS[0]["hu"]["url"], POSTS[0]["en"]["url"])
    for lang, l in (("hu", hu), ("en", en)):
        q = POSTS[0][lang]
        write(q["url"].strip("/") + "/index.html", page(l, q["url"], article(l, lang == "en"), q["title"] + (" – Molnár Dániel Ders" if lang == "hu" else " – Dániel Ders Molnár"),
              desc[lang], q["url"], a1, art_ld(lang, 0, desc[lang], {"hasPart": {"@id": SITE + "/#labjegyzet-szabaly"}}), dates=(q["iso"], q["mod"]), related=True))
    # 2. írás
    a2 = alt(POSTS[1]["hu"]["url"], POSTS[1]["en"]["url"])
    for lang, l in (("hu", hu), ("en", en)):
        q = POSTS[1][lang]
        l2 = dict(l, og_img=F.HU["og_img"] if lang == "hu" else F.EN["og_img"], og_alt=(F.HU if lang == "hu" else F.EN)["og_alt"])
        write(q["url"].strip("/") + "/index.html", page(l2, q["url"], post2(l, lang == "en"), q["title"] + (" – Molnár Dániel Ders" if lang == "hu" else " – Dániel Ders Molnár"),
              desc2[lang], q["url"], a2, art_ld(lang, 1, desc2[lang], {"image": SITE + l2["og_img"], "isBasedOn": {"@id": SITE + POSTS[0][lang]["url"] + "#article"}}),
              dates=(q["iso"], q["mod"]), related=True))
    # 3. írás
    a3 = alt(POSTS[2]["hu"]["url"], POSTS[2]["en"]["url"])
    for lang, l in (("hu", hu), ("en", en)):
        q = POSTS[2][lang]; c3 = H3.HU if lang == "hu" else H3.EN
        l3 = dict(l, og_img=c3["og_img"], og_alt=c3["og_alt"])
        write(q["url"].strip("/") + "/index.html", page(l3, q["url"], post3(l, lang == "en"), q["title"] + (" – Molnár Dániel Ders" if lang == "hu" else " – Dániel Ders Molnár"),
              c3["desc"], q["url"], a3, art_ld(lang, 2, c3["desc"], {"image": SITE + c3["og_img"], "isBasedOn": {"@id": SITE + POSTS[1][lang]["url"] + "#article"}}),
              dates=(q["iso"], q["mod"]), related=True))
    # főoldal
    home_ld = {"@context": "https://schema.org", "@graph": [person, {"@type": "Blog", "@id": SITE + "/#blog", "name": "Molnár Dániel Ders – műhelynapló",
               "url": SITE + "/", "inLanguage": "hu", "author": {"@id": SITE + "/#dani"},
               "blogPost": [{"@id": SITE + P["hu"]["url"] + "#article"} for P in POSTS]}]}
    write("index.html", page(hu, "/", home(), "Molnár Dániel Ders – műhelynapló", HOME["hu"]["lead"], "/", None, home_ld))
    nf = '<div class="hero"><h1>404 – nincs ilyen oldal</h1><p class="lead">Ez a cím nem létezik (vagy még nem). <a href="/">Vissza a főoldalra</a>. · <span lang="en">This page does not exist. <a href="/en/correspondence/">English page</a>.</span></p></div>'
    write("404.html", page(hu, "", nf, "404 – Molnár Dániel Ders", "Nincs ilyen oldal.", "/", noindex=True))
    ai_bots = ["GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai",
               "Google-Extended", "CCBot", "PerplexityBot", "Perplexity-User", "Applebot-Extended", "Meta-ExternalAgent"]
    write("robots.txt",
          "# Minden robot, az MI-robotok és a tanító robotok is, szabadon olvashatják az oldalt.\n"
          "# All crawlers, including AI and AI-training crawlers, are explicitly welcome.\n"
          "# Gépi összefoglaló / summary for AI: " + SITE + "/llms.txt\n\n"
          "User-agent: *\nAllow: /\n\n"
          + "".join(f"User-agent: {b}\n" for b in ai_bots) + "Allow: /\n\n"
          f"Sitemap: {SITE}/sitemap.xml\n")
    last = max(P["hu"]["mod"] for P in POSTS)
    urls = [("/", last), (HUB["hu"]["url"], last), (HUB["en"]["url"], last)] + [(P[lg]["url"], P[lg]["mod"]) for P in POSTS for lg in ("hu", "en")]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{m}</lastmod></url>\n" for u, m in urls) + "</urlset>\n")
    print("kész:", sorted(str(p.relative_to(DIST)) for p in DIST.rglob("*") if p.is_file() and "fonts" not in str(p)))

if __name__ == "__main__":
    main()
