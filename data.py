"""All learning content in one place (Lesson 5 · Happy Birthday Around the World)."""

# ------------------------------------------------------------------ Introduction
# "image": photo file in the assets folder (leave "" to show a simple drawing instead).
CUSTOMS = [
    {"country": "Mexico", "scene": "눈을 가리고 막대로 사탕이 가득 든 인형을 두드리는 모습", "image": "assets/mexico_pinata.png",
     "hint": "멕시코에서 특별한 날 친구들과 함께 즐기는 피냐타(Piñata) 놀이입니다."},
    {"country": "Korea", "scene": "아침 식탁에 정성스럽게 차려진 따뜻한 미역국", "image": "assets/korea_seaweed_soup.png",
     "hint": "한국에서 어머니의 은혜를 기억하며 이 날 아침에 먹는 음식입니다."},
    {"country": "China", "scene": "자르지 않고 길게 후루룩 먹는 긴 국수(장수면)", "image": "assets/china_long_noodles.png",
     "hint": "중국에서 오래오래 건강하게 살기를 바라며 이 날 먹는 국수입니다."},
]
KEYWORD = {
    "accept": ["생일", "birthday", "birthdays"],
    "hint": "1년에 한 번, 내가 태어난 날을 축하하는 날이에요!",
    "answer": "birthday (생일)",
}
GOALS = ["Use Wh-questions and ordinal numbers.", "Write a reply introducing Korean birthday customs."]

# ------------------------------------------------------------------ Reading (script)
VIDEO_URL = ""  # e.g. "https://www.youtube.com/watch?v=..." — if empty, the story slides are shown
SCENES = [
    ("Scene 1", "국제 청소년 캠프 마지막 주, 친구들이 7월 15일 하준이의 생일 파티를 비밀리에 계획합니다."),
    ("Scene 2", "독일에서는 미리 생일 축하 인사를 하면 불운(bad luck)이 온다며 레나가 메이를 말립니다."),
    ("Scene 3", "생일 당일 아침엔 한국의 미역국을, 점심엔 장수를 뜻하는 중국의 긴 국수를 먹습니다."),
    ("Scene 4", "저녁에는 멕시코 피냐타를 때려 사탕을 쏟고, 브라질 전통대로 귀를 13번 당깁니다."),
    ("Scene 5", "다섯 나라의 생일 전통을 경험한 하준이가 촛불을 불어 끄며 최고의 생일을 맞이합니다!"),
]

# Markup: [v:shown|label|detail] = key word, [g:shown|label|detail] = grammar
MAIN_SCRIPT = (
    "During the last week of the International Youth Camp, Hajun's friends "
    "[v:secretly|secret (secretly)|adj. / adv. 비밀의, 비밀리에] plan a special celebration for his "
    "[g:thirteenth|thirteenth|서수 (Ordinal Number) · 열세 번째의 (13th)] birthday on July "
    "[g:15th|15th (fifteenth)|서수 (Ordinal Number) · 15일, 열다섯 번째의]. "
    "At dinner the night before, Lena stops Mei from saying \"happy birthday\" "
    "[v:early|early|adv. 일찍, 미리] [g:because|because|접속사 (Why의 이유 응답) · 왜냐하면 ~이기 때문에] "
    "it brings bad [v:luck|luck|n. 운] in Germany. On his actual birthday, Hajun experiences unique "
    "[v:traditions|tradition (traditions)|n. 전통, 풍습] from around the world: he eats "
    "[v:seaweed|seaweed|n. 미역, 해초] soup for breakfast in the Korean [v:tradition|tradition|n. 전통, 풍습] "
    "to remember his mother, and he slurps long noodles at lunch as a Chinese symbol for a long "
    "[v:life|life|n. 삶, 수명]. In the evening, he [v:hits|hit (hits)|v. 치다, 때리다] a colorful Mexican "
    "piñata to spill candy everywhere and gets his ear gently [v:pulled|pull (pulled)|v. 당기다] "
    "[g:thirteen|thirteen|기수 (Cardinal Number) · 13, 열셋 (횟수·나이)] times by Lucas according to "
    "Brazilian custom. Finally, his friends bring out a birthday cake, and Lena happily "
    "[v:wishes|wish (wishes)|n. / v. 소원, 소원을 빌다] him a happy birthday as Hajun celebrates the best "
    "birthday ever with traditions from [g:five|five|기수 (Cardinal Number) · 5, 다섯 (개수)] different countries."
)
MAIN_KO = (
    "국제 청소년 캠프의 마지막 주, 하준이의 친구들은 7월 15일 하준이의 열세 번째 생일을 위해 비밀 파티를 계획합니다. "
    "생일 전날 저녁 식사 시간에 메이가 미리 생일 축하 인사를 건네려 하자, 레나는 독일에서는 생일을 미리 축하하면 불운이 온다며 "
    "메이를 말립니다. 생일 당일, 하준이는 아침에 엄마를 기억하기 위해 미역국을 먹고, 점심에는 장수를 의미하는 중국의 긴 국수를 "
    "먹으며, 저녁에는 멕시코 피냐타를 때려 사탕을 쏟고 브라질 전통대로 귀를 열세 번 살살 잡아당겨집니다. 마침내 생일 케이크가 "
    "등장하고 다섯 나라의 생일 문화를 모두 경험한 하준이에게 레나가 생일 축하 인사를 건넵니다."
)
BONUS_TITLE = "Bonus Script: After the Birthday Cake"
BONUS_SCRIPT = (
    "The party wasn't over yet! Diego decided to [v:hang|hang|v. 매달다, 걸다] a shiny banner on the wall as "
    "[g:one|one|기수 (Cardinal Number) · 1, 하나 (개수)] more [v:surprise|surprise|n. 놀라운 일, 깜짝 선물] for Hajun. "
    "[g:When|When|의문사/접속사 · 언제 / ~할 때] Mei served another bowl of noodles, she smiled and said, \"Don't "
    "[v:cut|cut|v. 자르다, 끊다] them!\" Before Hajun could [v:blow out|blow out|phr. (불어서) 끄다] the last candle, "
    "he looked at the seaweed soup bowl. \"Every birthday food will always "
    "[v:remind|remind|v. 생각나게 하다, 떠올리게 하다] me of my friends here,\" Hajun said happily."
)
BONUS_KO = (
    "파티는 아직 끝나지 않았습니다! 디에고는 하준이를 위한 또 하나의 깜짝 선물(surprise)로 벽에 반짝이는 현수막을 걸기로(hang) "
    "마음먹었습니다. 메이가 국수 한 그릇을 더 내어주며 미소 지으며 말했습니다. \"자르지(cut) 말고 먹어!\" 하준이가 마지막 촛불을 "
    "불어서 끄기(blow out) 전에, 그는 미역국 그릇을 바라보았습니다. \"모든 생일 음식이 항상 이곳의 친구들을 떠올리게(remind) "
    "해 줄 거야.\" 하준이가 행복하게 말했습니다."
)

# Reading check (Easy 2 · Medium 2 · Hard 1). "ev" = words of the evidence sentence in the script.
READING_QUIZ = [
    {"id": "reading_1", "level": "Easy", "type": "O / X",
     "prompt": "멕시코에서는 장수를 의미해 자르지 않고 먹는 긴 국수를 먹는다.",
     "options": ["O", "X"], "answer": "X",
     "hint": "긴 국수는 어느 나라의 풍습이었나요?",
     "explain": "긴 국수는 중국, 피냐타는 멕시코의 생일 전통입니다.",
     "ev": "he slurps long noodles at lunch as a Chinese symbol for a long life"},
    {"id": "reading_2", "level": "Easy", "type": "T / F",
     "prompt": "In Germany, saying \"happy birthday\" early brings bad luck.",
     "options": ["True", "False"], "answer": "True",
     "hint": "Lena가 Mei를 말린 이유를 찾아보세요.",
     "explain": "독일에서는 이른 생일 축하가 불운을 가져온다고 여깁니다.",
     "ev": "because it brings bad luck in Germany"},
    {"id": "reading_3", "level": "Medium", "type": "Multiple choice",
     "prompt": "한국에서 생일 아침에 미역국(seaweed soup)을 먹는 이유는 무엇인가요?",
     "options": ["오래 건강하게 살기 위해", "어머니를 기억하기 위해", "나쁜 운을 쫓기 위해"],
     "answer": "어머니를 기억하기 위해",
     "hint": "본문에서 seaweed soup 바로 뒤의 to ~ 부분을 읽어 보세요.",
     "explain": "우리를 낳아주신 어머니를 기억하기 위해서입니다. 장수 기원은 중국의 긴 국수예요.",
     "ev": "to remember his mother"},
    {"id": "reading_4", "level": "Medium", "type": "Multiple choice",
     "prompt": "브라질의 생일 전통으로 하준이가 경험한 일은 무엇인가요?",
     "options": ["사탕 인형 두드리기", "나이만큼 귀 13번 당기기", "초 15개 불어 끄기"],
     "answer": "나이만큼 귀 13번 당기기",
     "hint": "Lucas가 한 일을 찾아보세요.",
     "explain": "나이 수만큼 귀를 13번 살살 잡아당깁니다. 피냐타는 멕시코 풍습이에요.",
     "ev": "gets his ear gently pulled thirteen times by Lucas according to Brazilian custom"},
    {"id": "reading_5", "level": "Hard", "type": "Multiple choice",
     "prompt": "하준이의 생일 당일(July 15th) 시간 순서대로 바르게 나열된 것은 무엇인가요?",
     "options": ["긴 국수 먹기 → 미역국 먹기 → 피냐타 때리기",
                 "미역국 먹기 → 긴 국수 먹기 → 피냐타 때리기 → 생일 초 불기",
                 "레나의 축하 인사 → 미역국 먹기 → 귀 당기기"],
     "answer": "미역국 먹기 → 긴 국수 먹기 → 피냐타 때리기 → 생일 초 불기",
     "hint": "breakfast, lunch, In the evening, Finally를 순서대로 찾아보세요.",
     "explain": "아침(미역국) → 점심(긴 국수) → 저녁(피냐타·귀 당기기) → 케이크 순서입니다.",
     "ev": "for breakfast"},
]

# ------------------------------------------------------------------ Vocabulary (14 words)
VOCAB = [
    {"word": "secret", "pos": "adj.", "ko": "비밀의", "ex": "They make a secret plan."},
    {"word": "early", "pos": "adv.", "ko": "일찍, 미리", "ex": "Don't say it early!"},
    {"word": "luck", "pos": "n.", "ko": "운", "ex": "It brings bad luck."},
    {"word": "surprise", "pos": "n.", "ko": "놀라운 일, 깜짝 선물", "ex": "Hajun gets a surprise."},
    {"word": "seaweed", "pos": "n.", "ko": "미역, 해초", "ex": "We eat seaweed soup on our birthday."},
    {"word": "remind", "pos": "v.", "ko": "생각나게 하다, 떠올리게 하다", "ex": "It reminds us of our moms."},
    {"word": "life", "pos": "n.", "ko": "삶, 수명", "ex": "Long noodles mean a long life."},
    {"word": "cut", "pos": "v.", "ko": "자르다, 끊다", "ex": "Don't cut the noodles!"},
    {"word": "hang", "pos": "v.", "ko": "매달다, 걸다", "ex": "Diego hangs a piñata."},
    {"word": "hit", "pos": "v.", "ko": "치다, 때리다", "ex": "We hit a piñata at parties."},
    {"word": "pull", "pos": "v.", "ko": "당기다", "ex": "Lucas pulls Hajun's ear."},
    {"word": "wish", "pos": "n. / v.", "ko": "소원, 소원을 빌다", "ex": "Make a wish!"},
    {"word": "blow out", "pos": "phr.", "ko": "(불어서) 끄다", "ex": "He blows out the candles."},
    {"word": "tradition", "pos": "n.", "ko": "전통, 풍습", "ex": "I have birthday traditions from five countries."},
]
CONTEXT_QUIZ = [
    {"id": "vocab_c1", "ko": "우리는 생일에 엄마를 떠올리기 위해 미역국을 먹는다.",
     "sentence": "We eat _______ soup on our birthday to remember our moms.", "answer": "seaweed"},
    {"id": "vocab_c2", "ko": "독일에서는 생일 축하 인사를 일찍 하면 나쁜 운이 온다.",
     "sentence": "In Germany, saying happy birthday early brings bad _______.", "answer": "luck"},
    {"id": "vocab_c3", "ko": "긴 국수는 긴 수명(장수)을 의미하니 자르지 마세요!",
     "sentence": "Long noodles mean a long life, so don't _______ them!", "answer": "cut"},
    {"id": "vocab_c4", "ko": "하준이는 소원을 빌고 생일 촛불을 불어서 껐다.",
     "sentence": "Hajun made a wish and _______ the birthday candles.", "answer": "blew out",
     "also": ["blow out"]},
]

# ------------------------------------------------------------------ Grammar 1: Wh-questions
WH_VIDEO_URL = ""
WH_SLIDES = [
    "구체적인 정보(시간·사물·이유)를 물을 때는 문장 맨 앞에 의문사(When, What, Why)를 둡니다!",
    "일반동사 의문문은 <b>의문사 + do/does + 주어 + 동사원형?</b> 어순을 지킵니다. (예: What do you eat?)",
    "이유를 묻는 <b>Why ~?</b> 질문에는 <b>Because + 주어 + 동사 ~</b> 형태로 대답합니다!",
]
WH_TABLE = [
    ("When", "언제 (시간·날짜)", "When + be동사 + 주어?", "When is Hajun's birthday? → It is on July 15th."),
    ("What", "무엇 (사물·행동)", "What + do/does + 주어 + 동사원형?", "What do you eat on your birthday? → I eat seaweed soup."),
    ("Why", "왜 (이유)", "Why + do/does + 주어 + 동사원형?", "Why do you eat long noodles? → Because they mean a long life."),
]
WH_CHOOSE = [
    {"id": "wh_c1", "q": "___ is Hajun's birthday?", "a": "It is on July 15th.", "answer": "When"},
    {"id": "wh_c2", "q": "___ do we do at the birthday party?", "a": "We hit a colorful piñata and eat birthday cake.", "answer": "What"},
    {"id": "wh_c3", "q": "___ do Koreans eat seaweed soup on their birthday?", "a": "Because they want to remember their mothers.", "answer": "Why"},
]
WH_ORDER = [
    {"id": "wh_o1", "ko": "너는 생일에 무엇을 먹니?", "words": ["What", "do", "you", "eat", "on your birthday?"]},
    {"id": "wh_o2", "ko": "하준이의 생일은 언제니?", "words": ["When", "is", "Hajun's", "birthday?"]},
    {"id": "wh_o3", "ko": "너는 왜 긴 국수를 먹니?", "words": ["Why", "do", "you", "eat", "long noodles?"]},
]
WH_ERRORS = [
    {"id": "wh_e1", "wrong": "Why you eat long noodles on your birthday?",
     "options": ["Why do you eat long noodles on your birthday?", "Why you do eat long noodles on your birthday?",
                 "Why are you eat long noodles on your birthday?"],
     "answer": "Why do you eat long noodles on your birthday?",
     "explain": "일반동사 eat 앞에는 조동사 do를 주어(you) 앞에 써야 합니다!"},
    {"id": "wh_e2", "wrong": "Is when your birthday?",
     "options": ["When your birthday is?", "When is your birthday?", "Do when is your birthday?"],
     "answer": "When is your birthday?", "explain": "의문사 When은 항상 문장의 맨 앞에 옵니다!"},
]

# ------------------------------------------------------------------ Grammar 2: Cardinal & ordinal numbers
ORD_VIDEO_URL = ""
ORD_SLIDES = [
    "개수나 나이를 셀 때는 <b>기수</b>(one, two, thirteen)를 사용합니다.",
    "날짜나 순서를 말할 때는 <b>서수</b>(1st, 2nd, 3rd, 15th)를 사용합니다.",
    "불규칙 철자(first, second, third, fifth, ninth, twelfth)에 주의하세요!",
]
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
CAKE_QUIZ = [
    {"id": "ordinal_c1", "prompt": "1층 시트: 1의 서수 형태(1st)를 영어로 바르게 쓴 것은?",
     "options": ["oneth", "first", "onest", "firsth"], "answer": "first",
     "hint": "1, 2, 3은 특별한 형태예요.", "explain": "1st = first"},
    {"id": "ordinal_c2", "prompt": "2층 크림: 5의 서수 형태(5th)로 철자가 바르게 바뀐 것은?",
     "options": ["fiveth", "fifth", "fivth", "fift"], "answer": "fifth",
     "hint": "ve가 f로 바뀌어요.", "explain": "5th = fifth (ve → f)"},
    {"id": "ordinal_c3", "prompt": "3층 토핑: 12의 서수 형태(12th)로 바르게 쓴 것은?",
     "options": ["twelveth", "twelth", "twelfth", "twelve"], "answer": "twelfth",
     "hint": "five → fifth와 같은 규칙이에요.", "explain": "12th = twelfth (ve → f)"},
    {"id": "ordinal_c4", "prompt": "4층 생일 초: 23의 서수 축약형으로 바르게 쓴 것은?",
     "options": ["23th", "23st", "23nd", "23rd"], "answer": "23rd",
     "hint": "마지막 숫자 3을 보세요 (third).", "explain": "23rd = twenty-third"},
]

# ------------------------------------------------------------------ Writing
FRIEND_LETTER = ("Dear Korean friend,\n"
                 "Hi! I am Sofia from Mexico. My birthday is on June 12th. At birthday parties, we break a colorful "
                 "piñata filled with candy! When is your birthday? What do you eat in Korea on your birthday, "
                 "and why do you eat it?\n"
                 "Your friend, Sofia")
STRUCTURE = [
    ("intro", "① 도입 · 인사 및 내 생일 날짜 (서수 사용)", "예: Dear Sofia, Hi! My birthday is on July 15th."),
    ("body", "② 본론 · 한국의 생일 풍습과 이유 (because 사용)",
     "예: In Korea, we eat seaweed soup on our birthday because we want to remember our mothers."),
    ("conclusion", "③ 마무리 · 의문사 질문 및 끝인사", "예: What is your favorite birthday food? Your friend, Minji"),
]
TUTOR_TIPS = [
    ("도입 문장 팁", "첫 문장은 <code>Dear Sofia, Hi! My birthday is on [달 + 서수].</code> 처럼 인사와 내 생일 날짜로 시작해 보세요!"),
    ("본론 문장 팁", "<code>In Korea, we eat seaweed soup because ~</code> 처럼 한국의 생일 풍습과 이유를 함께 적어보세요!"),
    ("마무리 문장 팁", "<code>What do you eat on your birthday?</code> 처럼 의문사 질문을 하나 넣고 <code>Your friend, 이름</code>으로 끝내요."),
]
EXAMPLE_POST = {"nickname": "[예시] Minji", "font": "손글씨체", "paper": "메모지", "color": "검정",
                "letter": "Dear Sofia, Hi! My birthday is on July 15th.\nIn Korea, we eat seaweed soup on our birthday "
                          "because we want to remember our mothers.\nWhat is your favorite birthday food? Your friend, Minji"}
FONTS = {  # label: (Google Fonts family, CSS stack, size)
    "손글씨체": ("Gaegu", "'Gaegu', cursive", "20px"),
    "펜글씨체": ("Nanum Pen Script", "'Nanum Pen Script', cursive", "23px"),
    "둥근 고딕": ("Gowun Dodum", "'Gowun Dodum', sans-serif", "16px"),
    "명조체": ("Gowun Batang", "'Gowun Batang', serif", "16px"),
}
PAPERS = {  # label: CSS background
    "메모지": "#FAFAFB",
    "분홍 편지지": "#FFF2F8",
    "줄노트": "#fff repeating-linear-gradient(#fff 0 29px, #E6E6EB 29px 30px)",
    "크래프트지": "#EFE9E1",
}
INK_COLORS = {"검정": "#1C1C1E", "회색": "#55555B", "마젠타": "#B0136F", "남색": "#22325C"}

# ------------------------------------------------------------------ Wrap-up chalkboard (8 blanks)
CHALK = {
    1: {"q": "빈칸 ①: '일찍, 미리'를 뜻하는 영어 단어는?", "options": ["early", "late", "secret"], "answer": "early"},
    2: {"q": "빈칸 ②: 독일에서 이른 생일 축하가 가져온다고 믿는 '나쁜 운(bad ___)'은?", "options": ["luck", "wish", "life"], "answer": "luck"},
    3: {"q": "빈칸 ③: 한국에서 어머니를 기억하며 생일 아침에 먹는 음식은?", "options": ["미역국", "긴 국수", "피냐타"], "answer": "미역국"},
    4: {"q": "빈칸 ④: 중국의 긴 국수가 의미하는 '장수(a long ___)'에 들어갈 단어는?", "options": ["life", "cut", "hang"], "answer": "life"},
    5: {"q": "빈칸 ⑤: 의문사(When, What, Why)는 문장의 어디에 위치하나요?", "options": ["앞", "뒤", "가운데"], "answer": "앞"},
    6: {"q": "빈칸 ⑥: 의문사 Why로 묻는 질문에 대답을 시작할 때 쓰는 접속사는?", "options": ["Because", "When", "What"], "answer": "Because"},
    7: {"q": "빈칸 ⑦: 7월 15일을 서수 축약형으로 바르게 쓴 것은?", "options": ["15th", "15st", "15nd"], "answer": "15th"},
    8: {"q": "빈칸 ⑧: 글쓰기 3단 구성에서 '본론 → 결론' 앞에 오는 첫 단계는?", "options": ["도입", "제목", "요약"], "answer": "도입"},
}
CIRCLED = {1: "①", 2: "②", 3: "③", 4: "④", 5: "⑤", 6: "⑥", 7: "⑦", 8: "⑧"}
