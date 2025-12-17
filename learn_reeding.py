import random

# =========================================================
#  شخصية الأستاذ
# =========================================================
TEACHER = {
    "name": "الأستاذ نبيل",
    "strict": True,
    "phrases_good": [
        "أحسنت ",
        "شغل مرتب ",
        "ممتاز… كمل ",
        "هكذا يكون التعلم "
    ],
    "phrases_fix": [
        "ركز شوي ",
        "لا تستعجل… نعيد بهدوء ",
        "قريب! حاول مرة ثانية "
    ]
}

# =========================================================
# الكلمات – 30
# =========================================================
WORDS = {
    1: ["أنا","أمي","أبي","بيت","باب","ماء","قلم","يد","عين","شمس"],
    2: ["الولد","البنت","الكتاب","المدرسة","الطفل","كرة","قصة","دفتر","حديقة","يقرأ"],
    3: ["المعلم","الطالبة","القراءة","الكتابة","الصديق","يذهب","يتعلم","يجلس","يشرب","ينام"]
}

# =========================================================
#  الجمل – 30
# =========================================================
SENTENCES = {
    1: [
        "أنا أحب أمي","أنا في بيت","هذا باب","هذا كتاب","أنا أشرب ماء",
        "الشمس جميلة","أبي في البيت","أمي تحبني","أنا طفل","هذا قلم"
    ],
    2: [
        "الولد يلعب كرة","البنت تقرأ قصة","أنا أحب الكتاب","الطفل في الحديقة",
        "أمي تحب القراءة","أبي يقرأ كتاب","أنا أكتب في الدفتر",
        "المدرسة جميلة","الطفل يقرأ","البنت تكتب"
    ],
    3: [
        "الولد يذهب إلى المدرسة","الطفل يتعلم القراءة","أنا أحب قراءة الكتاب",
        "المعلم يحب الطلاب","البنت تقرأ قصة جميلة",
        "الطالب يجلس بهدوء","الطفل يشرب الماء",
        "الصديق يحب صديقه","أنا أتعلم كل يوم","الطالبة تحب المدرسة"
    ]
}

# =========================================================
#  التقدم
# =========================================================
progress = {
    "level": 1,
    "word_ok": 0,
    "sentence_ok": 0,
    "mode": None,
    "current": None,
    "last_item": None,
    "fails": 0
}

# =========================================================
# أدوات
# =========================================================
def split_letters(word):
    return " - ".join(word)

def good():
    return random.choice(TEACHER["phrases_good"])

def fix():
    return random.choice(TEACHER["phrases_fix"])

def check_level_up():
    if progress["word_ok"] >= 4 and progress["sentence_ok"] >= 3:
        if progress["level"] < 3:
            progress["level"] += 1
            progress["word_ok"] = 0
            progress["sentence_ok"] = 0
            return f"\n⬆️ ممتاز! انتقلت للمستوى {progress['level']} "
    return ""

# =========================================================
# درس كلمة
# =========================================================
def lesson_word():
    choices = [w for w in WORDS[progress["level"]] if w != progress["last_item"]]
    word = random.choice(choices)

    progress["mode"] = "word"
    progress["current"] = word
    progress["last_item"] = word

    return f"""
 كلمة جديدة (مستوى {progress['level']})
 {word}

نحللها:
{split_letters(word)}

 اكتب الكلمة:
"""

# =========================================================
# درس جملة
# =========================================================
def lesson_sentence():
    choices = [s for s in SENTENCES[progress["level"]] if s != progress["last_item"]]
    sentence = random.choice(choices)

    progress["mode"] = "sentence"
    progress["current"] = sentence
    progress["last_item"] = sentence

    words = sentence.split()

    msg = " جملة جديدة\n\nنقرأها كلمة كلمة:\n"
    for w in words:
        msg += f"- {w}\n"
    msg += f"\nالجملة كاملة:\n{sentence}\n"
    msg += "\n❓ كم كلمة في الجملة؟"
    return msg

# =========================================================
# التحقق
# =========================================================
def check_answer(ans):
    if progress["mode"] == "word":
        if ans.strip() == progress["current"]:
            progress["word_ok"] += 1
            progress["fails"] = 0
            progress["mode"] = None
            return good() + check_level_up()
        else:
            progress["fails"] += 1
            return fix() + "\n" + split_letters(progress["current"])

    if progress["mode"] == "sentence":
        if ans.strip() == str(len(progress["current"].split())):
            progress["sentence_ok"] += 1
            progress["fails"] = 0
            progress["mode"] = None
            return good() + check_level_up()
        else:
            progress["fails"] += 1
            return fix() + "\nعدّ الكلمات وحدة وحدة."

# =========================================================
# عقل الأستاذ
# =========================================================
def teacher_reply(text):
    if progress["mode"]:
        return check_answer(text)

    if "كلمة" in text:
        return lesson_word()

    if "جملة" in text or "اقرأ" in text:
        return lesson_sentence()

    if "مرحبا" in text:
        return "أهلاً  نبدأ بكلمة لو جملة؟"

    return "اكتب: كلمة  أو جملة "

# =========================================================
# تشغيل
# =========================================================
if __name__ == "__main__":
    print("أنا الأستاذ نبيل ")
    print("صارم بس ما أتركك ")
    print("اكتب: كلمة / جملة\n")

    while True:
        user = input("طفل: ")
        print("\nالأستاذ:")
        print(teacher_reply(user))
