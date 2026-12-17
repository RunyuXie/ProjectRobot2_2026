# Sprint Plan and Burndown

**Role:** Scrum Master
**Project:** ProjectRobot2 — Face Recognition with micro:bit Robot

## 1. Sprint Overview

The project is delivered in three time-boxed sprints over seven working days.

| Sprint | Duration | Epic | Sprint Goal |
|--------|----------|------|-------------|
| Sprint 1 | 2 days | E1 | Build the robot and show numbers on the LED |
| Sprint 2 | 3 days | E2 | Recognise faces and link each face to a number |
| Sprint 3 | 2 days | E3 | Protect face data with hashing |

## 2. Sprint Backlogs

### Sprint 1 (2 days) — Build the robot and display numbers

| Task | Story | Points |
|------|-------|--------|
| Assemble the micro:bit robot car | US-01 | 2 |
| Flash a program that shows numbers on the LED | US-02 | 1 |

### Sprint 2 (3 days) — Face recognition

| Task | Story | Points |
|------|-------|--------|
| Capture training face images (two people) | US-03 | 2 |
| Train the LBPH face recogniser | US-04 | 3 |
| Link each recognised face to a number | US-05 | 2 |

### Sprint 3 (2 days) — Protect face data

| Task | Story | Points |
|------|-------|--------|
| Hash the recognised face data with SHA-256 | US-06 | 1 |

## 3. Burndown Chart

The burndown chart (`burndown-chart.xlsx`) tracks the story points remaining
per day against the ideal (linear) line. Total planned work is 11 story points
over 7 days.

## 4. Definition of Done

A story is considered "done" when:

- the code is committed and pushed to the developer branch;
- the feature runs end-to-end on the physical robot; and
- the change is merged into main.

## 5. Sprint Retrospective

- **What went well:** clear sprint goals and small user stories kept each
  sprint focused and shippable.
- **What to improve:** face-recognition accuracy needed tuning during Sprint 2,
  which consumed extra time.
- **Action:** capture at least 20 training images per person in varied lighting
  to improve accuracy early.
