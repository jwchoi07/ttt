# 🎓 Final Project: Birthday Party Mission

## 1. Project Information

| Item | Description |
| --- | --- |
| Group | Group 2 |
| Members | Kang Yujin, Kim Yujin, Lee Yuchan, Choi Junwi |
| Selected textbook lesson | Lesson 5 |
| Lesson topic | Happy Birthday Around the World |
| Target learners | Middle School 2nd grade |
| Lesson duration | 45 minutes |
| Learning Focus 1 | Grammar |
| Learning Focus 2 | Writing |
| Streamlit website | <https://jxu2nmghwbua53prsfaemz.streamlit.app/> |
| Video tour | <https://youtu.be/wdQhu9xp4aI> |

## 2. Lesson Overview

This 45-minute lesson is based on Lesson 5, "Happy Birthday Around the World," and is designed for second-grade middle school students. The whole lesson is built around a **Birthday Party Mission**: students prepare a birthday party by completing step-by-step learning missions on our Streamlit website.

Students first guess what three countries' customs have in common, then read and listen to the story of Hajun's birthday, learn 14 key words, and practice two grammar points: Wh-questions and ordinal numbers. Finally, they write a reply to Sofia, a friend from Mexico, introducing Korean birthday customs, and share it on an online class board. Each finished mission earns a party item (candles, balloons, a cake, gifts), so the birthday party is complete by the end of the lesson.

### Learning Objectives

By the end of the lesson, students will be able to:

- Use Wh-questions and ordinal numbers.
- Write a reply introducing Korean birthday customs.

## 3. Lesson Plan

The lesson follows the flow of the app: introduction → reading → vocabulary → grammar (Learning Focus 1) → writing (Learning Focus 2) → wrap-up on a chalkboard. Students log in once and move through eight missions in the sidebar menu.

| Stage | Time | Teacher Activities | Learner Activities | Digital Resources |
| --- | --: | --- | --- | --- |
| Introduction | 5 min | Presents the learning goals; shows three countries' birthday scenes and asks what they share | Guess the common keyword (birthday) from the scenes and hints | Mission 1 · Introduction |
| Reading | 7 min | Plays the story video/slides; guides students to tap key words and grammar words | Read and listen to Hajun's story (speed control, Korean translation); answer 5 quiz questions with evidence | Missions 2–3 · Reading, Reading Quiz |
| Vocabulary | 6 min | Monitors progress; encourages the games | Study 14 flashcards (word and example audio); play matching, the 60-second spelling game, and context fill-in | Mission 4 · Vocabulary |
| Learning Activity 1: Grammar | 12 min | Explains Wh-question word order and ordinal number rules with the mini lessons | Choose Wh-words, arrange questions, find errors; make date sentences, type birthdays, build the cake | Missions 5–6 · Wh-questions, Ordinal numbers |
| Learning Activity 2: Writing | 10 min | Reads Sofia's letter with the class; gives feedback on drafts | Write a 3-part reply with the writing tutor, decorate it, and post it to the class board | Mission 7 · Writing |
| Review and Assessment | 5 min | Leads the chalkboard review; checks scores and party items | Fill 8 blanks on the chalkboard; check first-try scores | Mission 8 · Wrap-up |
| **Total** | **45 min** | | | |

## 4. Learning Activities

### 4.1. Learning Focus 1: Grammar

**Activity Title:** Ask about Birthdays: Wh-questions and Ordinal Numbers

**Learning Objective**

Students can ask about birthdays with Wh-questions (When, What, Why) in the correct word order and say dates with ordinal numbers (e.g., July 15th).

**Activity Description**

The grammar part has two missions. Each starts with a short mini lesson (video or slides) and a rule table.

- **Wh-questions:** students fill in the Wh-word by reading the answer, tap word cards in order to build a full question, and fix a wrong sentence in the error detective game.
- **Ordinal numbers:** students learn regular (-th) and irregular forms (first, second, third, fifth, twelfth, twentieth), choose a month and day to see and hear a birthday sentence, type random birthdays in English, and build a four-layer cake: each correct answer adds a layer, and the last one adds a candle.

**Teacher Activities**

- Explains word order (Wh-word + do/does/be + subject) and cardinal vs ordinal numbers with the mini lessons.
- Walks around and helps students who are stuck after a hint; uses common errors (e.g., "What you eat?", "3th") for a quick class review.

**Learner Activities**

- Choose Wh-words, arrange word cards, and correct wrong questions.
- Make birthday sentences with ordinal numbers, type three random birthdays, and finish the cake game.

**Digital Resources**

- Streamlit app · Mission 5 (Wh-questions), Mission 6 (Ordinal numbers)
- Instant feedback, speech for the date sentences, and a growing cake turn rule practice into a game.

**Assessment and Feedback**

- Learners: the first wrong answer shows a hint, the second shows the answer and explanation; the cake shows progress at a glance.
- Teacher: checks first-try scores for Wh-questions and ordinal numbers on the Wrap-up page.

### 4.2. Learning Focus 2: Writing

**Activity Title:** Reply to Sofia: Introduce Korean Birthday Customs

**Learning Objective**

Students can write a short reply that introduces a Korean birthday custom with its reason (because), their birthday date with an ordinal number, and a Wh-question for a friend.

**Activity Description**

Students read a letter from Sofia, a friend from Mexico, who asks when their birthday is and what Koreans eat and why. They write a reply in three parts (① greeting and birthday date, ② Korean custom and reason, ③ a Wh-question and closing). A writing tutor gives starter tips and, on request, checks the draft. Students then choose paper, ink color, and font, and post the letter to the online class board, where everyone can read each other's replies.

**Teacher Activities**

- Reads Sofia's letter with the class and models one sentence for each part.
- Reads posts on the board and gives short feedback; shares good examples with the class.

**Learner Activities**

- Plan and write the three parts using the tutor's tips and example sentences.
- Press the check button (내 글 검사받기), revise, decorate the letter, and post it; read classmates' letters on the board.

**Digital Resources**

- Streamlit app · Mission 7 (Writing), Google Sheet (class board storage)
- The tutor gives step-by-step support, and the shared board gives students a real audience.

**Assessment and Feedback**

- Learners: the tutor checks the greeting, ordinal date, ordinal spelling (e.g., 3th → 3rd), because, Wh-question and word order, capital I, and the closing.
- Teacher: reads all posts on the class board (and in the Google Sheet) to assess the target grammar in writing.

## 5. Website Structure

The website is a multipage Streamlit app. Each page is one stage of the lesson plan, and the sidebar shows the missions, finished missions, and collected party items. Member accounts and writing posts are saved in one Google Sheet through Google Apps Script. A debug mode (for the admin account, or for everyone when turned on in Secrets) lets the teacher solve all questions, complete all missions, reset progress, and preview the finished cake.

| Page | Main Content and Function |
| --- | --- |
| Home | Log in / sign up (saved in the Google Sheet); welcome screen and party items; admin view of all members; post-it tips on the first login |
| 1. Introduction | Learning goals; scenes from Mexico, Korea, and China with hints; common keyword guessing |
| 2. Reading | Story video or slides; script and bonus script with clickable key words and grammar words (meaning + pronunciation); full-text audio with speed control; Korean translation |
| 3. Reading Quiz | 5 questions (O/X, T/F, multiple choice; easy 2, medium 2, hard 1) with hints and evidence sentences from the script |
| 4. Vocabulary | 14 flashcards (front: spelling, back: part of speech, meaning, example, word and example audio); E–K matching; 60-second spelling game; context fill-in |
| 5. Wh-questions | Mini lesson and word order table; Wh-word choice, word arrangement, error detective |
| 6. Ordinal numbers | Mini lesson and rules; birthday sentence maker; random birthday typing; cake-building game |
| 7. Writing | Sofia's letter; 3-part reply with a writing tutor; paper, ink, and font choices; online class board |
| 8. Wrap-up | Big chalkboard with 8 blanks to fill; party result; first-try scores by area |

## 6. Video Tour

- **Video title:** A Guided Tour of Birthday Party Mission
- **Duration:** [3–5 minutes]
- **Language:** English
- **Video link:** <https://youtu.be/wdQhu9xp4aI>

The tour follows one student through the app: signing up and logging in, the post-it tips, each mission from the introduction to the chalkboard wrap-up, the writing tutor and class board, and the admin view. It also shows two representative activities in detail: the clickable reading script and the writing tutor.

## 7. Design Rationale

**Why these two focuses.** Lesson 5 is about birthdays around the world, and the most natural things to say about a birthday are asking about it (When is your birthday? What do you eat? Why?) and telling the date (July 15th). So we chose Grammar (Wh-questions and ordinal numbers) as Focus 1 and Writing as Focus 2.

**How they connect.** Grammar is the input and writing is the output. The reply to Sofia must include a birthday date with an ordinal number, a reason with because (the answer to a Why-question), and a Wh-question for Sofia. The writing tutor checks exactly these points, so students use the grammar they practiced in a real message.

**Why these activities.** Each activity moves from understanding to use: tap-to-learn reading and flashcards build meaning, choosing and arranging words build form, and typing birthdays and writing a letter build output. Game elements (matching, a timed spelling game, a cake that grows with each answer) keep second-grade students engaged in short steps.

**How digital resources help.** Students get instant, individual feedback: one hint after the first mistake, then the answer and explanation. Speech lets them hear every word and the whole passage at their own speed. The Google Sheet stores accounts and letters, so the class board gives students a real audience and lets the teacher see everyone's work in one place.

**Why it suits the target learners.** The design follows second-grade middle school students at a beginner level: Korean support for instructions and translations, short missions with clear goals, a birthday party story with collectable items, and post-it tips that explain each page only on the first login. The calm gray-and-magenta design and large text keep attention on the content.

## 8. Group Reflection

- **What we learned.** A digital lesson works best when every page matches one stage of the lesson plan. Planning the learning goals first made it easier to decide which activities and features to build, and which to leave out.
- **Challenges and how we addressed them.**
  - Saving member data: Streamlit Cloud resets its files, so we stored accounts and letters in a Google Sheet. The first setup (Google Cloud service account) was too complex, so we switched to a simpler Google Apps Script web app.
  - Design: our first designs looked too plain or too busy. We settled on a minimal gray-and-magenta style with small birthday touches.
  - Tutorial: an overlay tour with arrows could break when Streamlit updates, so we chose post-it tips that appear next to each activity.
  - Merging versions: we combined the content of our single-page HTML prototype with the multipage Streamlit structure.
- **What we would improve.** Replace the sample scenes with real photos and the slides with a real lesson video, test the app with students on school tablets, add a teacher dashboard for scores, and make the writing tutor give more detailed feedback.

## 9. Resources and AI Use

### Learning Materials and References

- Middle School English 2, Lesson 5 "Happy Birthday Around the World" (publisher: [Publisher])
- Story script and Bonus Script based on the lesson theme (Hajun's birthday at the International Youth Camp)
- 14 key words provided by the course instructor

### Digital Tools

- Streamlit (multipage app, Streamlit Community Cloud)
- GitHub
- Google Sheets + Google Apps Script (member accounts and class board)
- Web Speech API (pronunciation and passage audio in the browser)
- Google Fonts (letter fonts: Gaegu, Nanum Pen Script, Gowun Dodum, Gowun Batang)

### Generative AI

- AI tools used: Claude Opus 5.5 / Gemini 3.7 Flash
- Conversation share link(s): [Insert link(s)]
- Conversation log PDF(s): [Filename(s) or link(s)]


---

*Designed by Group 2*

*Digital Literacy and English Education | Fall 2026*
