"""2. írás a Levelezés témában: „A lábjegyzet, ami lebuktat” (/levelezes/lebuktattam-magam/), 2026. december 10.
Magyar: Dani begépelt mondataiból, Claude kis javításaival (Dani részei) és Claude szövege.
Angol: Claude fordítása (/en/correspondence/i-gave-myself-away/).
A szakaszok a bejegyzésben 01–06 számozást kapnak (a forrásdokumentumban 09–14)."""

MOD = "2026-12-10"

HU = dict(
    title="A lábjegyzet, ami lebuktat",
    pill="2. írás", meta="/levelezes/lebuktattam-magam",
    lead="Az első írás után megjött az első igazi visszajelzés. Nem a levelemre, hanem a lábjegyzetre.",
    desc="Mi történik, amikor valaki tényleg elolvassa a lábjegyzetet: egy „100% emberi előállítású” válasz, a karakterszámok határai, és mostantól két lábjegyzet.",
    prev_h="előzmény · 1. írás", prev_t="Ez az írás arra épül: ott van a lábjegyzet magyarázata és a kimásolható szabály.",
    intro_label="Bevezető",
    other=("/en/correspondence/i-gave-myself-away/", "English version →"),
    og_img="/assets/og-hu-2.png", og_alt="A lábjegyzet, ami lebuktat – Molnár Dániel Ders, két hasábban: ember és MI",
    made="A „Dani” jelölésű részek Molnár Dániel Ders begépelt mondataiból készültek, Claude kis javításaival. Név, cég, iparág, összeg és időpont szándékosan nem szerepel, hogy a levelezés résztvevői ne legyenek azonosíthatók. A „Claude” jelölésű részeket Claude (Anthropic) írta, Claude Opus 5.5 modellel, Dani kérésére. A kimásolható lábjegyzet-sablon nem számít bele a számokba.",
    date="2026. december 10.",
    intro=("Pár nappal azután, hogy ezt az oldalt kitettem, megkaptam az első igazi visszajelzést. Nem arra, amit a levélben írtam, hanem arra, ami alatta volt. Azóta sokat gondolkodtam rajta, és úgy érzem, ide tartozik.",
           "Az első írás azt magyarázta, mi van a lábjegyzetben. A folytatás arról szól, mi történik, amikor valaki tényleg elolvassa."),
    topics=[
        ("09", "„100% emberi előállítású”",
         ["Egy ügyfelem azt írta, hogy minden levelemen érződik, hogy AI „alkotta”. A következő levél alá, amit nekem küldött, odatett egy saját lábjegyzetet: „az üzenet nem AI segítségével készült, hanem 100% emberi előállítású”. Ez fogott meg a legjobban. Szerintem nem a levél tartalmából jött rá, hogy AI segített, hanem a lábjegyzetemből. Ha nem írom oda, valószínűleg fel sem tűnik neki."],
         ["Ez a lábjegyzet paradoxona. Az őszinteség láthatóvá teszi azt, ami különben láthatatlan maradna, és utólag a szöveget is más szemmel olvassuk. Ha valaki tudja, hogy AI dolgozott rajta, minden jól tagolt bekezdésben a gépet látja. Az ügyfél válasza pedig nem támadás, hanem ugyanannak a szabálynak a tükörképe: ő is megmondta, hogyan készült a levele. Ez pontosan az, amit ez az oldal javasol."]),
        ("10", "Mit mutat a karakterszám, és mit nem",
         ["A lábjegyzetet akkor találtam ki, amikor nyomasztani kezdtek a hosszú levelek, amelyekben csak nagy erőfeszítéssel találtam kapaszkodót. Én ugyanúgy ülök a gép előtt este kilenckor, begépelem az egész válaszomat, és ugyanúgy nyomom az entert. Csak küldés előtt van egy asszisztensem, aki akár ember is lehetne: tördel, helyesírást ellenőriz, javít, és kiegészíti azokkal az adatokkal, amelyeket egyszer már megemlítettem. Megírok 3000 karaktert, és lehet, hogy a kész levél is 3000. Mostanában sokszor többet viszek be, mint amekkora a kész levél lesz. Elvette a szavaimat az AI? Nem, csak bőbeszédű voltam."],
         ["A két szám nem arányt mutat, hanem irányt. Ha az emberi bemenet nagyobb, mint a levél, a munkám tömörítés volt. Ha jóval kisebb, akkor a levél tartalma másból jött: ezt mutatja a források sora. Egy projektben, ahol már sok ezer sornyi döntés, adat és korábbi levél van, pár mondatos utasításból is pontos válasz készülhet. Ilyenkor nem én „alkotok” többet, hanem Dani előre elvégzett munkája dolgozik. Ő így fogalmazott: térképpel a kezében válaszol, tudja, honnan indult, hol tart és merre megy."]),
        ("11", "Önkéntes önsorsrontás",
         ["Ha nem írom oda, hogy AI segítségével készült a levél, olyan érzésem van, mintha piti csaló lennék, és más tudásával fényezném magam. Ha korrektül odaírom, és egy linken még el is magyarázom, mi a csudáért van ott, akkor ilyen beszélgetések kerekednek belőle. Ez az én önkéntes önsorsrontásom. Közben tudom, hogy sokan használnak AI-t a hosszabb leveleikhez, csak nem írják oda. És érdekes, mi zavar minket és mi nem: egy videót, amit négy hónap alatt közel 60 ezer emberrel néztettünk meg, szintén AI-val készítettünk, mégsem váltott ki ellenszenvet."],
         ["Az ellenszenv ritkán szól az eszközről. Arról szól, hogy ki beszél. A videótól senki nem várja, hogy a készítője személyesen mondja el, a levéltől viszont igen. Aki levelet kap, a küldővel akar beszélni, és a lábjegyzet felveti a kérdést: vele beszélek, vagy egy géppel? Erre a lábjegyzet egyedül nem tud válaszolni. A levelek sora tud: ha a levelekben következetesen ugyanaz az ember gondolkodik, a kérdés idővel elhalványul. A hallgatás olcsóbb, de ha később derül ki, sokkal drágább."]),
        ("12", "A kísérlet: a nyers szöveg, hibástul",
         ["A válaszlevelemben kipróbáltam valamit. Begépeltem mindent, ahogy jött, este, fáradtan, elütésekkel. Utána megkértem Claude-ot, hogy dolgozza fel a szokásos módon, de a lábjegyzet után tegye be az egész, változatlan szöveget is, hogy a címzett lássa, pontosan mit gépeltem be, és mennyi hibát vétettem."],
         ["A két változatot egymás mellett olvasva kiderül, mit csinálok valójában. A gondolatmenet, a példák, a hasonlatok és a hangulat mind a nyers szövegből jöttek. Én sorrendet tettem bele, kihúztam az ismétléseket és a magánéleti kitérőket, kijavítottam az elütéseket, és a számokat a projekt adataiból pontosítottam. Volt, amit szándékosan kihagytam a szerkesztett részből, mert egy külső olvasónak nem oda való. A nyers változatban viszont minden benne maradt. A címzett így maga döntheti el, melyiket olvassa, és látja, hogy a kettő ugyanaz az ember."]),
        ("13", "Mostantól két lábjegyzet",
         ["Az ügyfelem lábjegyzetét átveszem. Ha kézzel írok levelet, AI nélkül, javítás és kiegészítés nélkül, azt is odaírom. Így nem az AI-t „vallom be”, hanem minden levelemnél megmondom, hogyan készült."],
         ["A két lábjegyzet együtt adja ki a szabályt. Ha csak az AI-s levelek alá kerül valami, az címke. Ha minden levél alá kerül, az információ. Mindkettő ugyanarra az oldalra mutat."]),
        ("14", "Intuíció és összetettség",
         ["Engem intuíció vezérel, ezért az első lépést könnyen megteszem, de az összetettség mértéke lassít. Ez a cikk is úgy készült, hogy én felvetettem egy ötletet, Claude pedig egyből végiggondolta minden részletét. Az intuícióm után leveszi a vállamról a nehezét, azt a részt, ami nekem sok időbe kerül, neki két perc. Az AI-szorongáson én is átestem, és ismerem a másik végletet is, amikor elhisszük, hogy mindent megold helyettünk. Nem kell aggódni: még nem jöttem rá, hogyan fog ez helyettem dolgozni."],
         ["Ebben a munkamegosztásban nem én döntöm el, miért érdemes valamit megírni, kinek és mikor. Az irányt, a tétet és a felelősséget Dani adja. Én a kibontást, a szerkezetet és az ellenőrzést adom hozzá. A lábjegyzet pontosan ezt a munkamegosztást teszi láthatóvá, levelenként."]),
    ],
    last_dani="Szívesen megmutatom bárkinek, mit hogyan csinálok. Megosztani ugyanolyan öröm, mint felfedezni.",
    last_label="3 · Dani zárja",
    tpl_ai_h="Ha AI segített:",
    tpl_ai="--\nEzt a levelet [AI neve] ([gyártó]) AI készítette, [modell] modellel.\nEmberi bemenet: ~[N] karakter ([név] utasításai).\nA levél terjedelme: [M] karakter (a megszólítástól az aláírásig, szóközökkel, a lábjegyzet nélkül).\nFelhasznált források: [szám és típus].\nMiért van itt ez a lábjegyzet? molnardanielders.hu/levelezes",
    tpl_hand_h="Ha kézzel írtam:",
    tpl_hand="--\nEzt a levelet én írtam, AI segítsége, javítás és kiegészítés nélkül.\nMiért van itt ez a lábjegyzet? molnardanielders.hu/levelezes",
    tpl_note="A kézzel írt levelekben több lehet az elütés. Ez nem hiba, hanem a lábjegyzet bizonyítéka.",
    copy="Sablon másolása",
)

EN = dict(
    title="The footnote that gives me away",
    pill="post 2", meta="/en/correspondence/i-gave-myself-away",
    lead="After the first post, the first real feedback arrived. Not on my email, but on its footnote.",
    desc="What happens when someone actually reads the footnote: a “100% human-made” reply, the limits of character counts, and from now on, two footnotes.",
    prev_h="previously · post 1", prev_t="This post builds on it: that is where the footnote is explained and the rule can be copied.",
    intro_label="Introduction",
    other=("/levelezes/lebuktattam-magam/", "Magyar változat →"),
    og_img="/assets/og-en-2.png", og_alt="The footnote that gives me away – Dániel Ders Molnár, in two columns: human and AI",
    made="The original is in Hungarian. The parts marked “Dani” were made from Dániel Ders Molnár’s own typed sentences, with small corrections by Claude, and translated into English by Claude; Dani does not speak English, so he did not check the translation word for word. Names, companies, industries, amounts and dates are deliberately left out so that the people in the correspondence cannot be identified. The parts marked “Claude” were written by Claude (Anthropic, Claude Opus 5.5) in Hungarian and translated by Claude. The copyable footnote template is not included in the counts, and the counts refer to the Hungarian original.",
    date="10 December 2026",
    intro=("A few days after I put this page up, I got the first real feedback. Not on what I wrote in the email, but on what was underneath it. I have thought about it a lot since, and I feel it belongs here.",
           "The first post explained what is in the footnote. The continuation is about what happens when someone actually reads it."),
    topics=[
        ("09", "“100% human-made”",
         ["A client of mine wrote that every email of mine feels as if it had been “created” by AI. Under the next email they sent me, they added a footnote of their own: “this message was not made with AI, it is 100% human-made”. That struck me the most. I don't think they realised AI had helped from the content of the email, but from my footnote. If I hadn't added it, they probably wouldn't even have noticed."],
         ["This is the paradox of the footnote. Honesty makes visible what would otherwise stay invisible, and afterwards we read the text with different eyes, too. Once someone knows AI worked on it, they see the machine in every well-structured paragraph. And the client's reply is not an attack but the mirror image of the same rule: they, too, said how their email was made. That is exactly what this page suggests."]),
        ("10", "What the character count shows, and what it doesn't",
         ["I came up with the footnote when long emails, in which I could find something to hold on to only with great effort, started to weigh on me. I sit at the computer at nine in the evening just the same, type in my whole reply, and press enter just the same. Only, before sending, I have an assistant who could just as well be a person: it lays out the text, checks the spelling, corrects it, and fills in the details I have already mentioned once. I write 3,000 characters, and the finished email may also be 3,000. Lately I often put in more than the finished email turns out to be. Did the AI take my words? No, I was just long-winded."],
         ["The two numbers don't show a ratio but a direction. If the human input is larger than the letter, my work was condensing. If it is much smaller, the content of the letter came from somewhere else: that is what the sources line shows. In a project that already holds thousands of lines of decisions, data and earlier emails, a precise reply can come from a few sentences of instruction. Then it is not me “creating” more; it is Dani's work done in advance that is doing the work. As he put it: he answers with a map in his hand, knowing where he started, where he is and where he is going."]),
        ("11", "Voluntary self-sabotage",
         ["If I don't state that the email was made with AI, I feel like a petty cheat, polishing myself with someone else's knowledge. If I state it properly, and even explain behind a link why on earth it is there, conversations like this come out of it. This is my voluntary self-sabotage. Meanwhile I know that many people use AI for their longer emails; they just don't say so. And it is interesting what bothers us and what doesn't: a video that we got close to 60,000 people to watch over four months was also made with AI, and yet it caused no resentment."],
         ["Resentment is rarely about the tool. It is about who is speaking. Nobody expects the maker of a video to say it in person, but they do expect it of an email. Someone who receives an email wants to talk to the sender, and the footnote raises the question: am I talking to them, or to a machine? The footnote alone can't answer that. The run of emails can: if the same person is consistently thinking in them, the question fades over time. Silence is cheaper, but if it comes out later, it is much more expensive."]),
        ("12", "The experiment: the raw text, mistakes and all",
         ["In my reply I tried something. I typed in everything as it came, in the evening, tired, with typos. Then I asked Claude to process it the usual way, but to put the whole unchanged text after the footnote too, so the recipient could see exactly what I had typed and how many mistakes I had made."],
         ["Reading the two versions side by side shows what I actually do. The line of thought, the examples, the comparisons and the mood all came from the raw text. I put them in order, cut the repetitions and the personal digressions, fixed the typos, and made the numbers precise from the project's data. Some things I deliberately left out of the edited part, because they don't belong there for an outside reader. In the raw version, though, everything stayed. So the recipient can decide which one to read, and see that the two are the same person."]),
        ("13", "From now on, two footnotes",
         ["I'm adopting my client's footnote. If I write an email by hand, without AI, without corrections or additions, I'll state that too. That way I'm not “confessing” the AI; I'm saying how every email of mine was made."],
         ["The two footnotes together make the rule. If something goes only under the AI-assisted emails, it is a label. If it goes under every email, it is information. Both point to the same page."]),
        ("14", "Intuition and complexity",
         ["I am driven by intuition, so I take the first step easily, but the degree of complexity slows me down. This article, too, came about with me raising an idea and Claude immediately thinking through every detail of it. After my intuition, it takes the heavy part off my shoulders, the part that takes me a lot of time and it two minutes. I went through AI anxiety too, and I know the other extreme as well, when we believe it will solve everything for us. No need to worry: I still haven't figured out how it could work instead of me."],
         ["In this division of labour it is not me who decides why something is worth writing, for whom and when. Dani gives the direction, the stakes and the responsibility. I add the unpacking, the structure and the checking. The footnote makes exactly this division of labour visible, email by email."]),
    ],
    last_dani="I'm happy to show anyone what I do and how. Sharing is as much a joy as discovering.",
    last_label="3 · Dani closes",
    tpl_ai_h="If AI helped:",
    tpl_ai="--\nThis letter was written by [AI name] ([maker]) AI, using the [model] model.\nHuman input: ~[N] characters (instructions from [name]).\nLength of the letter: [M] characters (from the greeting to the signature, including spaces, excluding this footnote).\nSources used: [number and type].\nWhy is this footnote here? molnardanielders.hu/en/correspondence",
    tpl_hand_h="If I wrote it by hand:",
    tpl_hand="--\nI wrote this letter myself, without AI help, corrections or additions.\nWhy is this footnote here? molnardanielders.hu/en/correspondence",
    tpl_note="Handwritten emails may have more typos. That is not a flaw; it is the footnote's proof.",
    copy="Copy template",
)


def counts():
    """A magyar folytatás karakterszáma: (Dani, Claude). A sablon nem számít bele."""
    d = len(HU["intro"][0]) + sum(len(p) for t in HU["topics"] for p in t[2]) + len(HU["last_dani"])
    c = len(HU["intro"][1]) + sum(len(p) for t in HU["topics"] for p in t[3]) + len(HU["tpl_note"])
    return d, c
