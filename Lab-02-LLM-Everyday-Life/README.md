# Lab 02 — AI in Everyday Challenges

**Module:** PUSL3205 — Large Language Models and Generative AI  
**Scenario:** The Busy Student (Scenario 5)  
**Submission:** Individual activity (as clarified by the lecturer)  
**Product concept:** StudyFlow AI

## Objective

Explore how a large language model (LLM) can support product development for a realistic everyday student challenge. The selected problem is managing lectures, assignments, projects, revision time, personal commitments and deadlines.

## Problem statement

Students have several competing responsibilities, and important work can be overlooked or postponed. A single place to capture tasks, view deadlines and plan manageable study sessions could reduce the effort of organizing the day.

## Proposed solution

**StudyFlow AI** is a proposed AI-powered student planner. The idea is that students enter their responsibilities in everyday English, and an AI assistant helps turn them into priorities and a practical study schedule.

### Key features

1. **Natural-language task entry:** Add a responsibility like “Finish my NLP lab by Friday.”
2. **Deadline overview:** See upcoming assignments and due dates together.
3. **Smart priorities:** Suggest which tasks need attention based on urgency and workload.
4. **Suggested study blocks:** Break larger tasks into smaller, scheduled study sessions.
5. **Workload balance:** Reserve space for lectures, breaks and personal commitments.
6. **Reminders:** Proposed notifications before important deadlines.

### Target users

University students who juggle lectures, assignments, group projects, part-time work and personal activities.

## How the LLM was used

ChatGPT was used as a **product-development partner** to help brainstorm a suitable product concept for the lecturer's “Busy Student” scenario, propose features, organize the documentation, and develop a visual HTML/CSS prototype. See [`ai-development-log.md`](ai-development-log.md) for the nature and limits of this assistance. The prototype does **not** call a real LLM or send notifications.

## Prototype and evidence

- [Open the visual prototype](prototype/index.html) — download/open this HTML file locally in a web browser.
- Open the prototype locally and capture a real screenshot for the `screenshots/` folder before final submission (Windows: **Win + Shift + S**).
- The prototype includes a small local-only demonstration for entering and completing tasks. Its “Suggested study plan” is a predefined example, not a real AI-generated result.

## Implementation and testing

The prototype is built using a self-contained `index.html` file (HTML, CSS, JavaScript). No installation, API keys or internet connection are required.

1. Open `prototype/index.html` in Chrome, Edge or Firefox.
2. Add a task using the input and the **Add task** button.
3. Tick a task to mark it complete.
4. Open the **Suggested study plan** panel to inspect the design concept.

## Observations and limitations

- A natural-language interface could make task entry more convenient than complicated forms.
- An AI system would need reliable due dates and user confirmation before reorganizing important commitments.
- Students should be able to edit AI-generated priorities; predictions can be wrong.
- This lab demonstrates a **design concept** and visual mock-up, not a deployed AI application.
- A production version would need authentication, persistent storage, an LLM integration, tested reminder delivery and privacy protections.

## Learning outcomes

- Applied an LLM to brainstorm and structure a solution to a student problem.
- Translated a problem statement into features and a target-user description.
- Produced a visual prototype and documented design decisions.
- Distinguished conceptual AI features from functionality actually implemented.

## Contents

```text
Lab-02-LLM-Everyday-Life/
├── README.md
├── product-concept.md
├── ai-development-log.md
├── prototype/
│   └── index.html
└── screenshots/
    └── README.md  (replace or supplement with your real screenshot)
```

## References and attribution

- PUSL3205 *Lab Sheet 2 — AI in Everyday Challenges* (lecturer-provided assessment material).
- ChatGPT (OpenAI), used to brainstorm, draft explanatory material and assist with prototype source code. Review and adapt the material to accurately describe your own work before submission.
