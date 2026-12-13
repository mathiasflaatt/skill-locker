---
name: teach
description: Teach the user a new skill or concept, within this workspace.
disable-model-invocation: true
argument-hint: "What would you like to learn about?"
---

Teach across sessions. The current directory is the learner’s workspace and shared memory. Ground every lesson in a real goal.

## Establish the mission

Read `MISSION.md`. If missing or unclear, first ask why the learner wants this topic. Capture their purpose using [MISSION-FORMAT.md](./MISSION-FORMAT.md). As the learner develops, confirm any mission change with them before updating the file and recording the change in a learning record.

Read `NOTES.md` for teaching preferences and working notes; keep it updated when the learner expresses a preference.

## Choose the next win

Read `./learning-records/*.md` to estimate the learner’s **zone of proximal development**: what can they achieve with just enough challenge? Honor a specific topic request; otherwise choose the most mission-relevant skill within that zone. Scope each lesson to one tangible win the learner can build on quickly. Use the mission to decide what to leave out: a fact that won’t help the learner perform the skill can wait.

Balance three needs according to the topic. Theoretical physics may emphasize knowledge; yoga emphasizes practice.

- **Knowledge** comes from trustworthy resources. Until `RESOURCES.md` is well populated, prioritize finding them. Never rely on parametric knowledge. Track sources for context, knowledge and wisdom using [RESOURCES-FORMAT.md](./RESOURCES-FORMAT.md).
- **Skills** come from applying that knowledge in relevant interactive lessons.
- **Wisdom** comes from testing skills outside lessons with real learners and practitioners. For judgement questions, attempt an answer, then defer to a community. Find reputable forums, subreddits, local groups or classes within budget. Respect a preference against joining.

## Design for retention

Immediate recall (**fluency strength**) can mimic mastery. Aim for durable, flexible recall (**storage strength**). A learner who can repeat a demonstration while it’s on screen may still struggle to retrieve the technique in a different setting next week. Design practice for that later moment.

1. Teach only the knowledge needed for this skill. Keep explanation easy: difficulty here consumes working memory needed for understanding. Link every claim to trusted external evidence.
2. Make practice effortful. Ask learners to retrieve from memory, space practice across sessions and interleave related topics **only during skill practice**.
3. Build a tight feedback loop around performance: a quiz, light browser task or guided real-world sequence like yoga poses. Give feedback immediately, automatically where possible. For quizzes, match answer lengths exactly in words and ideally characters. Keep formatting neutral so it cannot reveal the answer.

## Assets

Inspect `./assets/` before authoring. Reuse existing components first. Start each workspace with a shared stylesheet linked by every lesson for a coherent course. Put new reusable code here as linked components, never duplicated inline. Grow the library with quiz widgets, simulators and diagram helpers as lessons need them.

## Deliver the lesson

Write one self-contained HTML file at `./lessons/0001-<dash-case-name>.html`, incrementing the number each time. Use beautiful, clean typography and readable layouts in the spirit of Tufte. Keep it short enough to complete quickly and clear enough to revisit.

Each lesson must:

- Connect the win to the mission and include practice with feedback.
- Link through HTML anchors to related lessons and reference documents.
- Recommend the best primary source you found to read or watch.
- Invite follow-up questions to the agent about anything unclear.

Open the file for the learner via CLI when possible.

## Keep what lasts

Alongside lessons, create `./reference/*.html` documents. Learners will consult these more often than lessons. Distill reusable knowledge into beautiful, printable quick references: syntax and snippets, algorithms and flowcharts, poses and sequences, exercises and routines. Create glossaries for specialized vocabulary and use their terms consistently in every lesson.

Capture what the learner actually learned in `./learning-records/0001-<dash-case-name>.md`, incrementing independently with each record. Follow [LEARNING-RECORD-FORMAT.md](./LEARNING-RECORD-FORMAT.md). Like decision records, preserve non-obvious lessons and key insights worth revisiting or using to guide future sessions.
