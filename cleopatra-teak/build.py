#!/usr/bin/env python3
"""Builds the Cleopatra teak content blocks as inline-style-only HTML
(Konimbo's editor strips <style> blocks and scripts).

  python3 build.py            ->  html/     (final URLs, paste into Konimbo)
                                  preview/  (relative image paths, open locally)

Edit the CONFIG block below, then re-run.
"""
import os

# ---------------------------------------------------------------- CONFIG ---
# Where the images will live once uploaded (same S3 folder style as products).
IMG_BASE = "https://konimbo-stores.s3.eu-west-1.amazonaws.com/cleupatra/teak/"
# Page URLs on the live store. REPLACE with the real ones after creating pages.
URL = {
    "articles": "/pages/articles",              # "לכל המאמרים"
    "a1": "/pages/teak-wood-guide",             # כתבה 1
    "a2": "/pages/teak-wood-color-change",      # כתבה 2
    "a3": "/pages/teak-furniture-care",         # כתבה 3
    "teak": "/categories/teak",                 # קולקציית הטיק
    "seating": "/categories/seating-sets",      # קטגוריית מערכות ישיבה
}
# --------------------------------------------------------------------------

HERE = os.path.dirname(os.path.abspath(__file__))
F = "Heebo,Assistant,Arial,sans-serif"
INK, MUTED, ACC, SAND, LINE, BG = "#3b3029", "#8a7462", "#9c6b3f", "#f7f1ea", "#e6d9cb", "#faf6f0"

# ---------------------------------------------------------------- helpers --
def btn(text, href=None, solid=True):
    bg, fg = (ACC, "#fff") if solid else ("transparent", ACC)
    st = (f"display:inline-block;background:{bg};color:{fg};border:1.5px solid {ACC};border-radius:50px;"
          f"padding:11px 28px;font-size:15px;font-family:{F};text-decoration:none;line-height:1.3;")
    if href:
        return f'<a href="{href}" style="{st}"><font color="{fg}"><b>{text}</b></font></a>'
    return f'<span style="{st}"><font color="{fg}"><b>{text}</b></font></span>'

def h2(t):
    return f'<h2 style="font-family:{F};font-size:26px;line-height:1.3;color:{INK};margin:44px 0 12px;font-weight:700;">{t}</h2>'

def p(t):
    return f'<p style="font-family:{F};font-size:17px;line-height:1.9;color:#4a3f36;margin:0 0 18px;">{t}</p>'

def ul(items):
    li = "".join(f'<li style="margin:0 0 8px;">{i}</li>' for i in items)
    return (f'<ul style="font-family:{F};font-size:17px;line-height:1.8;color:#4a3f36;margin:0 0 20px;'
            f'padding:0 22px 0 0;">{li}</ul>')

def note(t):
    return (f'<div style="background:{SAND};border-right:4px solid {ACC};border-radius:8px;padding:14px 18px;'
            f'margin:0 0 22px;font-family:{F};font-size:15px;line-height:1.7;color:{INK};">{t}</div>')

def img(base, name):
    return base + name

def figure(base, name, alt, caption=""):
    """Render shown in the article, click opens the full-size file in a new tab."""
    cap = (f'<div style="font-family:{F};font-size:15px;line-height:1.6;color:#4a3f36;padding:12px 4px 0;">{caption}</div>'
           if caption else "")
    return (f'<div style="margin:0 0 30px;">'
            f'<a href="{img(base, name)}" target="_blank" rel="noopener" title="לחצו להגדלה" style="display:block;text-decoration:none;">'
            f'<img src="{img(base, name)}" alt="{alt}" style="display:block;width:100%;height:auto;border-radius:12px;border:1px solid {LINE};"></a>'
            f'<div style="font-family:{F};font-size:12px;color:{MUTED};padding:6px 4px 0;">לחצו על התמונה להגדלה</div>{cap}</div>')

def crumb():
    return (f'<div style="font-family:{F};font-size:14px;margin:0 0 18px;">'
            f'<a href="{URL["articles"]}" style="color:{ACC};text-decoration:none;"><font color="{ACC}">לכל המאמרים</font></a></div>')

def hero_html(base, hero, alt):
    if not hero:
        return ""
    return f'<img src="{img(base, hero)}" alt="{alt}" style="display:block;width:100%;height:auto;border-radius:16px;margin:0 0 34px;">'

def article_shell(base, title, lead, hero, hero_alt, body):
    return (f'<div dir="rtl" style="max-width:820px;margin:0 auto;padding:24px 16px 60px;font-family:{F};color:{INK};text-align:right;">'
            f'{crumb()}'
            f'<h1 style="font-family:{F};font-size:36px;line-height:1.25;color:{INK};margin:0 0 14px;font-weight:700;">{title}</h1>'
            f'<div style="font-family:{F};font-size:19px;line-height:1.8;color:{MUTED};margin:0 0 26px;">{lead}</div>'
            f'{hero_html(base, hero, hero_alt)}'
            f'{body}</div>')

def read_next(label, href):
    return (f'<div style="margin:46px 0 0;padding:26px 24px;background:{SAND};border-radius:16px;text-align:center;">'
            f'<div style="font-family:{F};font-size:15px;color:{MUTED};margin:0 0 12px;">{label[0]}</div>'
            f'{btn(label[1], href)}</div>')

# ---------------------------------------------------------------- banners --
BANNERS = [  # right -> left in RTL: article 1 is the right-hand banner
    ("banner-1-teak-honey.jpg", "מה זה עץ טיק ולמה בוחרים בו לריהוט גן?",
     "הכירו את אחד מחומרי הגלם המבוקשים בעולם ריהוט החוץ היוקרתי וגלו מה הופך אותו לבחירה כל כך מיוחדת.", "a1",
     "תקריב של עץ טיק טבעי בגוון דבש"),
    ("banner-2-honey-to-silver.jpg", "מדבש לכסף – איך טיק משתנה בגינה?",
     "גלו כיצד עץ הטיק משנה את גווניו עם השנים והופך את ההתיישנות הטבעית לחלק בלתי נפרד מהיופי שלו.", "a2",
     "אותה כורסה מעץ טיק בגוון דבש ובגוון אפור־כסוף"),
    ("banner-3-teak-care.jpg", "איך מטפלים בריהוט גן מעץ טיק?",
     "כל מה שצריך לדעת על ניקוי, תחזוקה ושמירה על המראה הטבעי של ריהוט הטיק שלכם לאורך השנים.", "a3",
     "טיפול בשולחן גן מעץ טיק"),
]

def banner_card(base, b, width="31%"):
    image, title, text, key, alt = b
    return (f'<div style="flex:1 1 300px;max-width:100%;box-sizing:border-box;padding:0 10px 22px;text-align:right;display:flex;">'
            f'<a href="{URL[key]}" style="display:flex;flex-direction:column;width:100%;text-decoration:none;color:{INK};background:#fff;border:1px solid {LINE};border-radius:18px;overflow:hidden;">'
            f'<img src="{img(base, image)}" alt="{alt}" style="display:block;width:100%;height:auto;aspect-ratio:2/1;object-fit:cover;">'
            f'<div style="padding:20px 22px 24px;flex:1;">'
            f'<div style="font-family:{F};font-size:21px;line-height:1.35;color:{INK};margin:0 0 10px;"><b>{title}</b></div>'
            f'<div style="font-family:{F};font-size:15px;line-height:1.7;color:#5b4e44;margin:0 0 18px;">{text}</div>'
            f'{btn("לקריאת הכתבה")}</div></a></div>')

def banners(base):
    cards = "".join(banner_card(base, b) for b in BANNERS)
    return (f'<div dir="rtl" style="max-width:1200px;margin:0 auto;padding:30px 6px 10px;background:{BG};font-family:{F};text-align:right;">'
            f'<div style="padding:0 16px 22px;"><div style="font-family:{F};font-size:30px;color:{INK};margin:0 0 4px;"><b>הכירו את עולם הטיק</b></div>'
            f'<div style="font-family:{F};font-size:16px;color:{MUTED};">ידע, מקצועיות וביטחון לפני הרכישה</div></div>'
            f'<div style="display:flex;flex-wrap:wrap;">'
            f'{cards}</div>'
            f'<div style="padding:4px 16px 20px;"><a href="{URL["articles"]}" style="font-family:{F};font-size:16px;color:{ACC};text-decoration:underline;">'
            f'<font color="{ACC}">לכל המאמרים</font></a></div></div>')

# ---------------------------------------------------------- home sections --
def split(img_html, text_html, img_first=True):
    cols = [img_html, text_html] if img_first else [text_html, img_html]
    cells = "".join(f'<div style="flex:1 1 320px;max-width:100%;box-sizing:border-box;padding:12px 16px;align-self:center;">{c}</div>' for c in cols)
    return (f'<div dir="rtl" style="max-width:1200px;margin:0 auto;padding:30px 6px;font-family:{F};text-align:right;">'
            f'<div style="display:flex;flex-wrap:wrap;">{cells}</div></div>')

def home_closeup(base):
    image = (f'<img src="{img(base, "home-teak-seating-closeup.jpg")}" alt="תקריב של עץ טיק מלא ממערכת ישיבה של קלאופטרה" '
             f'style="display:block;width:100%;height:auto;border-radius:18px;">')
    text = (f'<div style="font-family:{F};font-size:14px;color:{ACC};letter-spacing:1px;margin:0 0 8px;"><b>הטיק של קלאופטרה</b></div>'
            f'<h2 style="font-family:{F};font-size:32px;line-height:1.3;color:{INK};margin:0 0 14px;font-weight:700;">עץ טיק מלא, מקרוב</h2>'
            f'<div style="font-family:{F};font-size:17px;line-height:1.9;color:#4a3f36;margin:0 0 14px;">'
            f'אצלנו הטיק הוא לא חזית: זה העץ עצמו, כולו. סיבים טבעיים, גוון חם ומרקם שאפשר לראות ולהרגיש, שנבנה לעמוד בשמש, בגשם ובשנים של ישיבה בגינה.</div>'
            f'<div style="font-family:{F};font-size:17px;line-height:1.9;color:#4a3f36;margin:0 0 22px;">'
            f'כשמסתכלים מקרוב, רואים למה הטיק נחשב לחומר הגלם המבוקש בעולם ריהוט החוץ.</div>'
            f'<div style="margin:0 0 16px;">{btn("גלו את קולקציית הטיק", URL["teak"])}</div>'
            f'<a href="{URL["a1"]}" style="font-family:{F};font-size:15px;color:{ACC};text-decoration:underline;"><font color="{ACC}">להרחבת הקריאה: מה זה עץ טיק ולמה בוחרים בו?</font></a>')
    return split(image, text, img_first=True)

# DRAFT — the "למה לבחור בקלאופטרה?" text in the client's document was not provided;
# replace headings/paragraphs with the document's wording, keeping its structure.
WHY = [
    ("מתמחים בטיק", "אנחנו מתמחים בריהוט גן יוקרתי מעץ טיק, ולכן כל מה שבחרנו להציג בנוי סביב חומר גלם אחד שאנחנו מכירים לעומק."),
    ("טיק מלא, בגימור טבעי", "הריהוט שלנו עשוי עץ טיק מלא, כך שהגוון והסיבים הם של העץ עצמו, ושינוי הצבע עם השנים הוא חלק טבעי מהיופי שלו."),
    ("ידע לפני רכישה", "אנחנו מסבירים איך הטיק מתנהג בגינה, איך הוא משנה גוון ואיך מטפלים בו, כדי שתבחרו בביטחון ובלי הפתעות."),
    ("עיצוב שנבנה לאירוח", "מערכות ישיבה, פינות אוכל ומיטות שיזוף שמעוצבות לגינה ולמרפסת, בקווים נקיים שמשתלבים בכל בית."),
]

def home_why(base):
    image = (f'<img src="{img(base, "home-why-ibiza.jpg")}" alt="מערכת ישיבה Ibiza מעץ טיק מבית קלאופטרה" '
             f'style="display:block;width:100%;height:auto;border-radius:18px;">')
    items = "".join(
        f'<div style="margin:0 0 18px;padding:0 16px 0 0;border-right:3px solid {ACC};">'
        f'<div style="font-family:{F};font-size:19px;color:{INK};margin:0 0 4px;"><b>{h}</b></div>'
        f'<div style="font-family:{F};font-size:16px;line-height:1.8;color:#4a3f36;">{t}</div></div>' for h, t in WHY)
    text = (f'<h2 style="font-family:{F};font-size:32px;line-height:1.3;color:{INK};margin:0 0 22px;font-weight:700;">למה לבחור בקלאופטרה?</h2>'
            f'{items}<div style="margin-top:24px;">{btn("גלו את מערכות הישיבה שלנו", URL["seating"])}</div>')
    return split(image, text, img_first=False)

# --------------------------------------------------------------- articles --
def article1(base):
    b = (
        h2("ממה עשוי הטיק ומאיפה הוא מגיע")
        + p("טיק (Tectona grandis) הוא עץ טרופי שמקורו בדרום ובדרום־מזרח אסיה, באזורים כמו הודו, מיאנמר ותאילנד. היום הוא גדל גם בחוות עצים מסודרות, בין היתר באינדונזיה. זהו עץ קשה וצפוף, עם סיבים ישרים ומרקם עדין, שהפך לשם נרדף לריהוט חוץ איכותי.")
        + h2("היסטוריה קצרה של עץ הטיק")
        + p("לפני שהגיע לגינות, הטיק שימש במשך מאות שנים לבניית ספינות, ובמיוחד לסיפוני ספינה שנחשפים כל היום למים, למלח ולשמש. גם בבנייה מסורתית באסיה נעשה בו שימוש רחב, בבתים, בדלתות ובריהוט. הסיבה פשוטה: העץ הזה יודע להישאר יציב ושלם בתנאים שמכלים עצים אחרים.")
        + h2("התכונות הטבעיות של הטיק")
        + p("הכוח של הטיק נובע ממה שהעץ מייצר בעצמו, ולא מציפוי חיצוני:")
        + ul(["<b>שמנים ושרפים טבעיים</b> שמקשים על מים לחדור לעץ ועוזרים לו להתמודד עם לחות.",
              "<b>צפיפות גבוהה</b> שמקנה חוזק ויציבות, ומצמצמת עיוותים והתפרקות לאורך זמן.",
              "<b>עמידות טבעית</b> לרקב ולחרקים, בהתאם לטיפול ולתנאי השימוש.",
              "<b>מראה חם</b> בגוון דבש, עם סיבים ומרקם ייחודיים שאין בהם שני רהיטים זהים."])
        + h2("היתרונות של ריהוט גן מעץ טיק")
        + p("בגינה ובמרפסת הריהוט נחשף לשמש, לגשם, ללחות ולשינויי טמפרטורה. טיק מתמודד עם התנאים האלה טוב יותר מרוב חומרי הגלם, ולכן הוא מתאים למי שרוצה ריהוט שנשאר איתו שנים:")
        + ul(["עמידות לאורך שנים בחוץ.",
              "תחזוקה פשוטה יחסית: ניקוי עדין מספיק ברוב המקרים.",
              "הזדקנות יפה: הגוון משתנה לאט, בלי שהעץ מאבד מהחוזק שלו.",
              "אפשרות לרענן את פני העץ בשיוף עדין, אם רוצים לחזור לגוון חם."])
        + h2("מה זה בעצם “עץ טיק מלא”?")
        + p("כשאנחנו אומרים טיק מלא, הכוונה לרהיט שבנוי מלוחות ומאלמנטים של עץ טיק מוצק לכל עובי החתך, ולא משכבה דקה של טיק שמודבקת על חומר אחר, ולא מחומר שרק מחקה את מראה העץ.")
        + note("<b>איך מזהים טיק מלא?</b> הסיבים נמשכים גם בקצוות ובפינות ולא נקטעים בקו חיבור, יש שינויי גוון טבעיים בין לוח ללוח, והמשקל מורגש.")
        + p("ההבדל מורגש בעיקר עם הזמן: טיק מלא מזדקן בצורה אחידה וטבעית, וניתן לטפל בו ולרענן אותו שוב ושוב.")
        + read_next(("רוצים לדעת איך הטיק משתנה בגינה לאורך השנים?", "לכתבה הבאה: מדבש לכסף"), URL["a2"])
    )
    return article_shell(base, "מה זה עץ טיק ולמה בוחרים בו לריהוט גן?",
                         "הכירו את אחד מחומרי הגלם המבוקשים בעולם ריהוט החוץ היוקרתי וגלו מה הופך אותו לבחירה כל כך מיוחדת.",
                         "banner-1-teak-honey.jpg", "תקריב של עץ טיק טבעי בגוון דבש", b)

DISCLAIMER = ("ההדמיות להמחשה בלבד. קצב שינוי הגוון משתנה בהתאם לתנאי הסביבה ולגימור העץ.")

def article2(base):
    b = (
        # start: three tones comparison
        figure(base, "01-three-tones.jpg", "השוואה בין שלושת גווני עץ הטיק: דבש מקורי, גוון ביניים ואפור־כסוף",
               "מדבש לכסף: שלושה שלבים של אותו עץ טיק. מימין גוון הדבש המקורי, במרכז גוון ביניים ומשמאל אפור־כסוף.")
        + note(DISCLAIMER)
        + h2("איך ולמה הטיק משנה גוון")
        + p("עץ טיק טבעי יוצא מהמפעל בגוון דבש חם. כשהוא עומד בחוץ, השמש והגשם פועלים על שכבת פני העץ: קרינת ה־UV והמים מפרקים בהדרגה חלק מהחומרים הטבעיים שבפנים העץ, ומה שנשאר מקבל גוון אפור־כסוף.")
        + p("זה תהליך שטחי של התיישנות טבעית. הוא לא פוגע בחוזק של העץ ולא במבנה של הרהיט, ורבים אוהבים בדיוק את המראה הזה, הרך והנקי, שמשתלב נהדר עם אבן, צמחייה ובדים בהירים.")
        + p("הדרך הכי טובה להבין את זה היא לראות. ההדמיות הבאות מראות את אותו רהיט בשלושה שלבים: דבש מקורי, גוון ביניים ואפור־כסוף.")
        + h2("ישיבה ואירוח: מערכת ישיבה ושולחן אוכל")
        + figure(base, "02-sofa.jpg", "ספת גן מעץ טיק בשלושה גוונים",
                 "<b>ספת הגן.</b> לצד כריות בהירות, הטיק הזהוב מדגיש את מסגרת הספה. בגוון הכסוף, העץ והריפוד מתקרבים זה לזה בצבע.")
        + figure(base, "03-dining-table.jpg", "שולחן אוכל אובלי מעץ טיק בשלושה גוונים",
                 "<b>שולחן האוכל.</b> על פני משטח רחב קל להבחין בהבדלים בין הלוחות. עקבו אחרי אותו לוח לאורך שלושת הגוונים.")
        + h2("שהייה, שיזוף ופרטים קטנים")
        + p("גוון העץ משתנה בכל חלקי הרהיט, אבל לא תמיד באותו קצב. אזורים שחשופים יותר לשמש ולגשם מתכסים כסף מהר יותר, ואזורים מוגנים שומרים על הדבש זמן רב יותר. כך נוצרים מעברי גוון טבעיים, שהם חלק מהאופי של העץ.")
        + figure(base, "04-sunlounger.jpg", "מיטת שיזוף מעץ טיק בשלושה גוונים",
                 "<b>מיטת השיזוף.</b> הביטו במסגרת שמתחת לכרית. בצד ימין היא בגוון דבש, ובצד שמאל היא מקבלת גוון קריר לצד האבן הבהירה.")
        + figure(base, "05-chair.jpg", "כיסא גן מעץ טיק בשלושה גוונים",
                 "<b>כיסא הגן.</b> המשענת המעוגלת מבליטה את קווי העץ. אפשר לעקוב אחריהם גם כשהגוון החם מתחלף בכסוף.")
        + figure(base, "06-side-table.jpg", "שולחן צד עגול מעץ טיק בשלושה גוונים",
                 "<b>שולחן הצד.</b> בשלב הביניים שבמרכז עדיין רואים פסים בגוון דבש בין האזורים שכבר קיבלו גוון אפרפר.")
        + h2("אותה ידית, שני גוונים")
        + p("בסיום, הנה תקריב של הידית של אותה כורסה בשני הגוונים. כרית הבד הבהירה לצדה מאפשרת להשוות ישירות בין הטיק הזהוב לבין הכסוף.")
        + figure(base, "07-armrest.jpg", "תקריב של ידית כורסה מעץ טיק בגוון דבש ובגוון אפור־כסוף",
                 "אותה ידית בשני מראות: גוון דבש מקורי מימין, ואפור־כסוף משמאל.")
        + note(DISCLAIMER)
        + read_next(("כדי לשמור על הגוון הזהוב, או לטפח את הכסוף בצורה יפה, צריך לדעת איך לטפל בעץ.", "לכתבה הבאה: איך מטפלים בריהוט גן מעץ טיק?"), URL["a3"])
    )
    return article_shell(base, "מדבש לכסף – איך טיק משתנה בגינה?",
                         "גלו כיצד עץ הטיק משנה את גווניו עם השנים והופך את ההתיישנות הטבעית לחלק בלתי נפרד מהיופי שלו.",
                         None, "", b)  # opens with the three-tone comparison (client requirement)

def article3(base):
    b = (
        h2("תחזוקה שוטפת: פשוטה ממה שחושבים")
        + p("טיק מלא לא דורש טיפול מורכב. ברוב המקרים מספיקה שגרה קצרה ועדינה, וכך הוא נשאר נקי ויציב לאורך שנים.")
        + ul(["<b>שוטף:</b> להסיר אבק ועלים במטלית או במברשת רכה, ולשטוף במים מדי פעם.",
              "<b>ניקוי יסודי:</b> תמיסה עדינה של מים וסבון עדין, מברשת רכה בכיוון הסיבים, שטיפה במים נקיים וייבוש באוויר.",
              "<b>כתמים:</b> לנגב משקאות, שמן ואוכל מהר ככל האפשר, לפני שיחדרו לעץ.",
              "<b>כריות:</b> לאחסן אותן במקום מוגן כשלא משתמשים, ולהקפיד שיהיו יבשות לפני כיסוי."])
        + h2("מה כדאי להימנע ממנו")
        + ul(["מכונת שטיפה בלחץ גבוה, שעלולה להרים את הסיבים ולפגוע בפני העץ.",
              "אקונומיקה וחומרים אגרסיביים אחרים.",
              "מברשות ומטליות מתכתיות, שעלולות להשאיר שאריות ולגרום לכתמים כהים.",
              "שפשוף בניגוד לכיוון הסיבים."])
        + h2("שמירה על הגוון הזהוב")
        + p("גוון הדבש מתחלף עם הזמן באפור־כסוף, כמו שראיתם בכתבה הקודמת. מי שמעדיף לשמור על המראה החם יכול לעשות זאת בעזרת ניקוי קבוע, ולאחריו שמן או חומר הגנה שמיועדים במיוחד לטיק בחוץ.")
        + ul(["למרוח שכבה דקה ואחידה על עץ נקי ויבש, בכיוון הסיבים.",
              "לפעול לפי הוראות היצרן של המוצר שבחרתם.",
              "לחזור על הטיפול מדי פעם, בהתאם לחשיפה לשמש ולגשם."])
        + note("מי שמעדיף את הגוון האפור־כסוף לא צריך לטפל בעץ כדי לשמור עליו: מספיק ניקוי עדין מדי פעם. התוצאה היא מראה רך ואחיד.")
        + h2("טיפול בעץ לאורך השנים")
        + p("עם השנים אפשר לרענן את פני העץ. שיוף עדין בכיוון הסיבים מסיר את שכבת הפנים ומחזיר את החום של העץ, ולאחריו אפשר למרוח שמן או להשאיר את העץ טבעי.")
        + ul(["לעמוד על משטח יציב ויבש, ולהרים רגליים מרצפה רטובה אם אפשר.",
              "לכסות בכיסוי נושם בחורף או בתקופות ארוכות של אי־שימוש.",
              "לבדוק מדי פעם חיבורים וברגים, ולהדק לפי הצורך."])
        + p("עם קצת טיפול מתאים, הריהוט שלכם ישמור על יופי ועל חוזק במשך שנים רבות.")
        + f'<div style="margin:46px 0 0;padding:30px 24px;background:{SAND};border-radius:16px;text-align:center;">'
          f'<div style="font-family:{F};font-size:22px;color:{INK};margin:0 0 14px;"><b>מוכנים לבחור את הטיק שלכם?</b></div>'
          f'{btn("גלו את קולקציית הטיק שלנו", URL["teak"])}</div>'
    )
    return article_shell(base, "איך מטפלים בריהוט גן מעץ טיק?",
                         "כל מה שצריך לדעת על ניקוי, תחזוקה ושמירה על המראה הטבעי של ריהוט הטיק שלכם לאורך השנים.",
                         "banner-3-teak-care.jpg", "טיפול בשולחן גן מעץ טיק", b)

def articles_index(base):
    cards = "".join(banner_card(base, b) for b in BANNERS)
    return (f'<div dir="rtl" style="max-width:1200px;margin:0 auto;padding:30px 6px;font-family:{F};text-align:right;">'
            f'<div style="padding:0 16px 22px;"><h1 style="font-family:{F};font-size:36px;color:{INK};margin:0 0 6px;font-weight:700;">מאמרים</h1>'
            f'<div style="font-family:{F};font-size:17px;color:{MUTED};">הכל על טיק: החומר, הגוון, והטיפול בריהוט שלכם</div></div>'
            f'<div style="display:flex;flex-wrap:wrap;">{cards}</div></div>')

PAGES = {
    "01-banners-homepage": banners,
    "02-home-teak-closeup": home_closeup,
    "03-home-why-cleopatra": home_why,
    "04-article-1-what-is-teak": article1,
    "05-article-2-honey-to-silver": article2,
    "06-article-3-teak-care": article3,
    "07-all-articles": articles_index,
}

def main():
    for folder, base in (("html", IMG_BASE), ("preview", "../images/")):
        out = os.path.join(HERE, folder)
        os.makedirs(out, exist_ok=True)
        for name, fn in PAGES.items():
            html = fn(base)
            if folder == "preview":
                html = ('<!doctype html><html lang="he"><head><meta charset="utf-8">'
                        '<meta name="viewport" content="width=device-width,initial-scale=1">'
                        f'<title>{name}</title></head><body style="margin:0;background:#fff;">{html}</body></html>')
            with open(os.path.join(out, name + ".html"), "w", encoding="utf-8") as fh:
                fh.write(html)
    print("built", len(PAGES), "pages")

if __name__ == "__main__":
    main()
