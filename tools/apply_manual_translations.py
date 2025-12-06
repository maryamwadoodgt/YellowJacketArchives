#!/usr/bin/env python3
import os
import polib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LOCALE_DIR = os.path.join(ROOT, 'locale')

# The msgids (normalized) in the same order we will provide translations for
ABOUT_MSGIDS = [
    "Georgia Tech’s premier digital library designed exclusively for students. Dive into a rich collection of academic texts, literary classics, research materials, and niche publications that span disciplines and interests.",
    "Explore thousands of titles with ease, from foundational textbooks to rare scholarly works. Whether you're brushing up for exams or diving deep into a passion project, our platform makes it simple to browse, access, and read books instantly.",
    "Enjoy seamless access across your favorite devices — laptop, tablet, or smartphone — and let our smart search and personalized recommendations guide your next great read. At Yellow Jacket Archives, learning is always just a click away.",
    "Yellow Jackets Archives",
]

TRANSLATIONS = {
    'fr': [
        "La bibliothèque numérique phare de Georgia Tech conçue exclusivement pour les étudiants. Plongez dans une riche collection d'ouvrages académiques, de classiques littéraires, de documents de recherche et de publications spécialisées couvrant diverses disciplines et centres d'intérêt.",
        "Explorez des milliers de titres en toute simplicité, des manuels fondamentaux aux ouvrages académiques rares. Que vous révisiez pour des examens ou que vous plongiez dans un projet passionné, notre plateforme facilite la recherche, l'accès et la lecture instantanée des livres.",
        "Profitez d'un accès fluide sur vos appareils préférés — ordinateur portable, tablette ou smartphone — et laissez notre recherche intelligente et nos recommandations personnalisées guider votre prochaine lecture. Sur Yellow Jacket Archives, l'apprentissage est toujours à portée de clic.",
        "Archives Yellow Jackets",
    ],
    'de': [
        "Die führende digitale Bibliothek von Georgia Tech, die ausschließlich für Studierende konzipiert wurde. Tauchen Sie ein in eine umfangreiche Sammlung akademischer Texte, literarischer Klassiker, Forschungsunterlagen und spezialisierter Publikationen, die verschiedene Fachgebiete und Interessen abdecken.",
        "Durchsuchen Sie Tausende von Titeln mit Leichtigkeit, von grundlegenden Lehrbüchern bis hin zu seltenen wissenschaftlichen Werken. Ob Sie für Prüfungen lernen oder sich intensiv mit einem Projekt beschäftigen — unsere Plattform macht es einfach, Bücher zu durchsuchen, darauf zuzugreifen und sie sofort zu lesen.",
        "Genießen Sie nahtlosen Zugriff auf Ihren bevorzugten Geräten — Laptop, Tablet oder Smartphone — und lassen Sie unsere intelligente Suche und personalisierten Empfehlungen Ihre nächste großartige Lektüre finden. Bei Yellow Jacket Archives ist Lernen immer nur einen Klick entfernt.",
        "Yellow Jackets-Archiv",
    ],
    'pt': [
        "A principal biblioteca digital da Georgia Tech projetada exclusivamente para estudantes. Mergulhe em uma rica coleção de textos acadêmicos, clássicos literários, materiais de pesquisa e publicações especializadas que abrangem diversas disciplinas e interesses.",
        "Explore milhares de títulos com facilidade, desde livros didáticos fundamentais até obras acadêmicas raras. Quer esteja revisando para exames ou mergulhando em um projeto de paixão, nossa plataforma facilita navegar, acessar e ler livros instantaneamente.",
        "Desfrute de acesso perfeito em seus dispositivos favoritos — laptop, tablet ou smartphone — e deixe nossa busca inteligente e recomendações personalizadas guiá-lo na sua próxima ótima leitura. No Yellow Jacket Archives, o aprendizado está sempre a um clique de distância.",
        "Acervo Yellow Jacket",
    ],
    'ja': [
        "ジョージア工科大学の学生向けに特化した、最高のデジタルライブラリです。学術文献、文学の古典、研究資料、専門的な出版物など、多岐にわたる豊富なコレクションをお楽しみください。",
        "教科書から希少な学術書まで、何千ものタイトルを簡単に検索できます。試験対策でも、熱中しているプロジェクトでも、当プラットフォームなら本を簡単に閲覧、アクセス、すぐに読むことができます。",
        "ノートパソコン、タブレット、スマートフォンなど、お気に入りのデバイスでシームレスに利用でき、スマート検索やパーソナライズされたおすすめが次の素敵な一冊を案内します。Yellow Jacketアーカイブでは、学びはいつでもクリックひとつで。",
        "Yellow Jacketアーカイブ",
    ],
    'hi': [
        "Georgia Tech की प्रमुख डिजिटल लाइब्रेरी, जो विशेष रूप से छात्रों के लिए डिज़ाइन की गई है। शैक्षणिक पाठ्यक्रमों, साहित्यिक क्लासिक्स, शोध सामग्री और विभिन्न विषयों और रुचियों को कवर करने वाले विशिष्ट प्रकाशनों का समृद्ध संग्रह देखें।",
        "हज़ारों शीर्षकों को आसानी से खोजें, बुनियादी पाठ्यपुस्तकों से लेकर दुर्लभ शैक्षणिक कृतियों तक। चाहे आप परीक्षाओं की तैयारी कर रहे हों या किसी परियोजना में गहराई से शामिल हों, हमारा प्लेटफ़ॉर्म पुस्तकों को ब्राउज़, एक्सेस और तुरंत पढ़ना सरल बनाता है।",
        "अपने पसंदीदा उपकरणों — लैपटॉप, टैबलेट या स्मार्टफोन — पर निर्बाध पहुँच का आनंद लें, और हमारी स्मार्ट सर्च और व्यक्तिगत सिफारिशें आपकी अगली शानदार पढ़ाई की मार्गदर्शक बनें। Yellow Jacket Archives में, सीखना हमेशा एक क्लिक दूर है।",
        "येलो जैकेट आर्काइव्स",
    ],
    'zh_Hans': [
        "欢迎来到 Georgia Tech 专为学生打造的顶级数字图书馆。探索我们丰富的藏书，包括学术文献、文学经典、研究资料以及跨学科的专业出版物。",
        "轻松浏览数千种书目，从基础教科书到珍稀学术著作。无论是备考复习还是深入研究兴趣项目，我们的平台都能让您轻松查找、访问并即时阅读书籍。",
        "在笔记本、平板或智能手机等常用设备上无缝访问，并让我们的智能搜索和个性化推荐为您指引下一本好书。在 Yellow Jacket 档案馆，学习永远只需一键。",
        "Yellow Jacket 档案馆",
    ],
}


def normalize(s):
    return ' '.join(s.split())


def apply_for_locale(loc):
    translations = TRANSLATIONS.get(loc)
    if not translations:
        print('No manual translations provided for', loc)
        return
    po_path = os.path.join(LOCALE_DIR, loc, 'LC_MESSAGES', 'django.po')
    if not os.path.exists(po_path):
        print('Missing .po for', loc)
        return
    po = polib.pofile(po_path)
    changed = False
    for entry in po:
        norm = normalize(entry.msgid)
        for i, about in enumerate(ABOUT_MSGIDS):
            if norm == normalize(about):
                if not entry.msgstr.strip():
                    entry.msgstr = translations[i]
                    changed = True
                    print(f'Set translation for {loc}:', translations[i][:60])
                else:
                    print(f'Already translated {loc}:', entry.msgstr[:30])
    if changed:
        po.save()
        print('Saved', po_path)
    else:
        print('No changes for', loc)


def main():
    for loc in TRANSLATIONS.keys():
        apply_for_locale(loc)

if __name__ == '__main__':
    main()
