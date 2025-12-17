import random
import re

# =========================================================
# 👨‍🏫 شخصية الأستاذ
# =========================================================
TEACHER = {
    "name": "الأستاذ نبيل",
    "style": "صارم حنون كيوت",
    "catchphrases": [
        "أحسنت 👏",
        "شغلك مرتب 👍",
        "ركز معي شوي 👀",
        "نقدر نطلع أفضل 😉",
        "أنا وياك خطوة خطوة 💪"
    ],
    "strict": [
        "لا تستعجل 😌",
        "خلينا نعيد بهدوء",
        "ركز على التفاصيل"
    ]
}

# =========================================================
# 📚 أدوات نصية
# =========================================================
DIACRITICS_RE = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]')

def normalize(text):
    if text is None:
        return ""
    t = str(text)
    t = DIACRITICS_RE.sub("", t)
    t = t.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
    t = t.replace("ى", "ي").replace("ة", "ه")
    t = re.sub(r'[^\w\s\u0600-\u06FF]', ' ', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t.lower()

def contains_match(answer, candidates):
    a = normalize(answer)
    if not a:
        return False
    for c in candidates:
        nc = normalize(c)
        if not nc:
            continue
        if nc == a or nc in a.split() or nc in a:
            return True
    return False

# =========================================================
# 🌱 النباتات وصفاتها (الفوائد) – 30 نبات
# =========================================================
PLANTS = {
    1: [
        {"name":"جزر", "traits":["يقوي البصر","صحي"], "details":{"لون":"برتقالي","استعمال":"تناوله يقوي البصر والطاقة"}},
        {"name":"خيار", "traits":["يروي العطش","منعش"], "details":{"لون":"أخضر","استعمال":"تناوله يروي العطش ويعطي انتعاش"}},
        {"name":"نعناع", "traits":["ينعش النفس","يهدّي المعدة"], "details":{"لون":"أخضر","استعمال":"يهدئ المعدة وينعش النفس"}},
        {"name":"فجل", "traits":["ينشط الجسم","يحسن الهضم"], "details":{"لون":"أحمر","استعمال":"تناوله ينشط الجسم ويحسن الهضم"}},
        {"name":"ثوم", "traits":["يقوي المناعة","يحمي من الأمراض"], "details":{"لون":"أبيض","استعمال":"تناوله يقوي المناعة"}},
        {"name":"بصل", "traits":["يحمي القلب","يقوي المناعة"], "details":{"لون":"أبيض/أصفر","استعمال":"تناوله يحمي القلب ويقوي المناعة"}},
        {"name":"خس", "traits":["يمنح الطاقة","مفيد للهضم"], "details":{"لون":"أخضر","استعمال":"تناوله يمنح الطاقة ويساعد الهضم"}},
        {"name":"فلفل", "traits":["يقوي المناعة","يحرق الدهون"], "details":{"لون":"أحمر/أخضر/أصفر","استعمال":"تناوله يقوي المناعة ويساعد الحرق"}},
        {"name":"أرنب نباتي","traits":["مغذي","يقوي العظام"], "details":{"لون":"متنوع","استعمال":"تناوله يقوي العظام ويعطي طاقة"}},
        {"name":"بقدونس", "traits":["يقوي المناعة","ينعش النفس"], "details":{"لون":"أخضر","استعمال":"يمنح طاقة وينعش النفس"}}
    ],
    2: [
        {"name":"شجرة التفاح", "traits":["تقوي المناعة","مفيدة للقلب"], "details":{"لون":"أحمر/أخضر","استعمال":"تناول التفاح يقوي المناعة ويحافظ على القلب"}},
        {"name":"شجرة البرتقال", "traits":["مفيد للعظام","يقوي المناعة"], "details":{"لون":"برتقالي","استعمال":"تناوله يقوي المناعة ويعطي فيتامين C"}},
        {"name":"شجرة الليمون", "traits":["يقوي المناعة","ينشط الجسم"], "details":{"لون":"أصفر","استعمال":"شرب عصير الليمون ينشط الجسم"}},
        {"name":"ريحان", "traits":["يهدّي الأعصاب","يعطر النفس"], "details":{"لون":"أخضر","استعمال":"يهدئ الأعصاب وينعش النفس"}},
        {"name":"كزبرة", "traits":["تساعد الهضم","مفيدة للصحة"], "details":{"لون":"أخضر","استعمال":"تناولها يساعد الهضم ويحسن الصحة"}},
        {"name":"زيتون", "traits":["يقوي القلب","مفيد للبشرة"], "details":{"لون":"أخضر/أسود","استعمال":"تناوله مفيد للقلب والبشرة"}},
        {"name":"فلفل حار", "traits":["يحرق الدهون","يقوي المناعة"], "details":{"لون":"أحمر","استعمال":"يساعد على الحرق ويقوي المناعة"}},
        {"name":"فراولة", "traits":["تقوي المناعة","مفيدة للبشرة"], "details":{"لون":"أحمر","استعمال":"تناولها يقوي المناعة ويحافظ على البشرة"}},
        {"name":"كوسة", "traits":["مغذية","خفيفة الهضم"], "details":{"لون":"أخضر","استعمال":"تناولها يغذي الجسم ويسهل الهضم"}},
        {"name":"باذنجان", "traits":["مفيد للقلب","يحافظ على الصحة"], "details":{"لون":"بنّي/أرجواني","استعمال":"تناوله يحافظ على القلب والصحة"}}
    ],
    3: [
        {"name":"شجرة النخيل", "traits":["مغذية","تقوي الجسم"], "details":{"لون":"أخضر/بني","استعمال":"تمر النخيل يغذي الجسم ويقوي الطاقة"}},
        {"name":"شجرة الصنوبر", "traits":["تمنح الطاقة","مفيدة للرئة"], "details":{"لون":"أخضر","استعمال":"تناول الصنوبر مفيد للرئة ويعطي طاقة"}},
        {"name":"دوار الشمس", "traits":["مفيد للقلب","يمنح النشاط"], "details":{"لون":"أصفر","استعمال":"تناول بذور دوار الشمس يمنح النشاط ويحمي القلب"}},
        {"name":"وردة", "traits":["تعطر الجو","تبعث السعادة"], "details":{"لون":"أحمر/وردي/أبيض","استعمال":"وجود الوردة يعطر الجو ويبهج النفس"}},
        {"name":"توليب", "traits":["جمال طبيعي","يسعد العين"], "details":{"لون":"متنوع","استعمال":"وجود التوليب يسعد العين ويبهج النفس"}},
        {"name":"أرز", "traits":["مغذي","يقوي الجسم"], "details":{"لون":"أخضر","استعمال":"تناوله يقوي الجسم ويعطي طاقة"}},
        {"name":"قمح", "traits":["مفيد للصحة","يغذي الجسم"], "details":{"لون":"ذهبي/أخضر","استعمال":"القمح غذاء صحي للجسم"}},
        {"name":"شاي", "traits":["ينشط العقل","يهدّي الأعصاب"], "details":{"لون":"أخضر","استعمال":"شرب الشاي ينشط العقل ويهدّي الأعصاب"}},
        {"name":"قهوة", "traits":["تنشّط","تقوي الطاقة"], "details":{"لون":"بنّي","استعمال":"شرب القهوة يقوي الطاقة وينشط الجسم"}},
        {"name":"لافندر", "traits":["يهدّي الأعصاب","يعطر الجو"], "details":{"لون":"أرجواني","استعمال":"وجوده يهدّي الأعصاب ويعطر المكان"}}
    ]
}

# =========================================================
# 🧠 تتبع التقدم
# =========================================================
progress = {
    "level": 1,
    "success": 0,
    "mode": None,
    "current": None
}

# =========================================================
# 🌱 درس نبات تفاعلي
# =========================================================
def split_letters(word):
    return " - ".join([c for c in word if c != " "])

def praise():
    return random.choice(TEACHER["catchphrases"])

def strict_note():
    return random.choice(TEACHER["strict"])

def check_level_up():
    if progress["success"] >= 5 and progress["level"] < 3:
        progress["level"] += 1
        progress["success"] = 0
        return f"\n⬆️ ممتاز! صعدنا للمستوى {progress['level']} 🎉"
    return ""

def lesson_plant():
    plant = random.choice(PLANTS[progress["level"]])
    progress["mode"] = "plant"
    progress["current"] = plant

    details_lines = []
    for k,v in plant["details"].items():
        details_lines.append(f"- {k}: {v}")
    details_text = "\n".join(details_lines)

    return (
        f"🌱 نبات جديد (مستوى {progress['level']})\n\n"
        f"👉 النبات: {plant['name']}\n\n"
        f"نحلل الاسم:\n{split_letters(plant['name'])}\n\n"
        f"فوائد هذا النبات:\n{details_text}\n\n"
        f"🧠 السؤال:\nاكتب **فائدة** هذا النبات أو كلمة **تشبهها** (مرادف).\n(مثال: يقوي البصر، يمنح النشاط، يهدّي الأعصاب)"
    )

def check_answer_plant(answer):
    ans = answer.strip()
    if progress["mode"] == "plant":
        plant = progress["current"]
        if contains_match(ans, plant.get("traits", [])):
            progress["success"] += 1
            progress["mode"] = None
            return praise() + f"\nنعم! {plant['name']} — {'/'.join(plant['traits'])}" + check_level_up()
        detail_values = list(plant.get("details", {}).values())
        if contains_match(ans, detail_values):
            progress["success"] += 1
            progress["mode"] = None
            return praise() + f"\nإجابة ممتازة — هذه من فوائد {plant['name']}" + check_level_up()
        hint_keys = list(plant.get("details", {}).keys())
        if hint_keys:
            hint_key = random.choice(hint_keys)
            hint_val = plant["details"][hint_key]
            return f"{strict_note()}\nتلميح 👀: {hint_key} {plant['name']} غالباً {hint_val}.\nجرّب فائدة أو مرادف."
        return f"{strict_note()} حاول مرة ثانية — اكتب فائدة أو مرادف."

    return None

def teacher_reply_plant(text):
    text = text.strip()

    if progress["mode"]:
        res = check_answer(text)
        if res:
            return res
        res_plant = check_answer_plant(text)
        if res_plant:
            return res_plant

    if "نبات" in text or "نباتات" in text:
        return lesson_plant()
    if "كلمة" in text:
        return lesson_word()
    if "جملة" in text or "اقرأ" in text:
        return lesson_sentence()
    if "مرحبا" in text or "هلو" in text or "أهلا" in text:
        return "أهلاً 👋 نبدأ: كلمة، جملة، حيوان، أو نبات؟ اكتب واحد منهم."

    return "اكتب: كلمة 📖 أو جملة 📘 أو حيوان 🐾 أو نبات 🌱"

# =========================================================
# ▶️ التشغيل الطرفي
# =========================================================
if __name__ == "__main__":
    print("أنا الأستاذ نبيل 👨‍🏫")
    print("صارم… بس أحبك تتعلم 😄")
    print("الأوامر: كلمة / جملة / حيوان / نبات\n")

    while True:
        try:
            user = input("طفل: ")
        except (EOFError, KeyboardInterrupt):
            print("\nتم الخروج. يومك سعيد 👋")
            break

        print("\nالأستاذ نبيل:")
        reply = teacher_reply_plant(user)
        print(reply)
