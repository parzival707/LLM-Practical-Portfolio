# StudyFlow AI — Product Concept

## 1. Selected scenario

**The Busy Student.** A university student must balance lectures, assignments, group work, studying, extracurricular activities, personal time and deadlines. Overlapping responsibilities make it easy to forget work or leave it until the last minute.

## 2. Product name

**StudyFlow AI** — an AI-assisted student planning concept.

## 3. Intended user

University students who manage multiple modules, assignments and personal commitments, especially those who want a quick, clear view of what to do next.

## 4. Core user problem

A busy student receives an assignment deadline during a lecture, plans a group meeting later and has an examination next week. Tasks are spread across messages, calendar entries and memory. The student needs help capturing tasks and choosing realistic study times.

## 5. How the proposed product works

1. The student enters tasks in everyday language, e.g. “Submit my NLP notebook on Friday.”
2. The proposed AI extracts the activity, possible due date and urgency; the student verifies these details.
3. The app displays upcoming deadlines, active work and completed tasks.
4. The proposed AI recommends priorities and manageable study sessions based on the student's available time.
5. The student can edit or reject the recommendations and mark tasks complete.

## 6. Main features

| Feature | Benefit | Status in mock-up |
|---|---|---|
| Natural-language task entry | Fast capture of work | Basic local task entry demonstrated |
| Deadline dashboard | Clear visibility of upcoming work | Visual demonstration |
| Task completion | Track finished work | Interactive local demo |
| AI priority suggestions | Helps decide where to start | Concept only |
| AI study timetable | Splits large tasks into smaller sessions | Static example only |
| Reminders | Reduces forgotten deadlines | Proposed, not implemented |

## 7. Example user journey

**User:** “I have a database assignment due Friday and a presentation on Monday. I also need to review NLP for two hours.”

**Proposed AI action:** Identify the three tasks, confirm the dates, check available study periods, and propose a schedule with the approaching deadline first.

**User control:** The student approves or changes the plan before it is saved.

## 8. Prototype

Open [`prototype/index.html`](prototype/index.html) locally. The page presents a dashboard with deadlines, task cards and an illustrative study plan. See [`screenshots/studyflow-mockup.png`](screenshots/studyflow-mockup.png).

## 9. Potential risks

- AI may misunderstand dates or priorities; users must review them.
- Sensitive student schedules should be stored securely.
- Too many reminders could become another distraction.
- Automatic planning should account for breaks and realistic study durations.

## 10. Future improvements

Connect a real LLM, save tasks in a database, integrate with a calendar after user approval, and evaluate the relevance of scheduling suggestions with student feedback.
