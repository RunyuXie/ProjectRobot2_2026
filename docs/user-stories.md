# Product Backlog and User Stories

**Role:** Product Owner
**Project:** ProjectRobot2 — Face Recognition with micro:bit Robot

## 1. Project Vision

Build a vision-enabled micro:bit robot that recognises different faces and
displays a different number on its LED matrix for each recognised person, while
protecting the captured face data through hashing.

## 2. Epics

The work is broken into three epics, delivered across three Scrum sprints:

| Epic | Title | Sprint | Duration |
|------|-------|--------|----------|
| E1 | Build the robot and display numbers | Sprint 1 | 2 days |
| E2 | Face recognition | Sprint 2 | 3 days |
| E3 | Protect face data | Sprint 3 | 2 days |

## 3. User Stories

Each epic is expressed as one or more user stories in the standard format:
"As a &lt;role&gt;, I want to &lt;goal&gt; so that &lt;benefit&gt;."

### Epic E1 — Build the robot and display numbers

**US-01**
As a developer, I want to build a micro:bit robot so that I have a physical
platform on which to run the face-recognition software.
*Acceptance criteria:* the robot powers on and connects to a PC over USB.
*Story points:* 2 — *Priority:* High

**US-02**
As a developer, I want to show numbers (1, 2, 3) on the micro:bit LED matrix so
that the robot can display output.
*Acceptance criteria:* pressing button A cycles 1 -> 2 -> 3 on the LED matrix.
*Story points:* 1 — *Priority:* High

### Epic E2 — Face recognition

**US-03**
As a developer, I want to capture training images of faces so that the
recogniser can learn to identify people.
*Acceptance criteria:* at least 20 grayscale face images captured for each of
two people.
*Story points:* 2 — *Priority:* High

**US-04**
As a developer, I want to recognise different faces so that each person is
identified correctly.
*Acceptance criteria:* a known face is labelled with the correct name in real
time.
*Story points:* 3 — *Priority:* High

**US-05**
As a developer, I want to link each recognised face to a different number image
on the LED matrix so that the robot responds differently to each person.
*Acceptance criteria:* person A -> LED "1", person B -> LED "2", unknown -> LED "0".
*Story points:* 2 — *Priority:* Medium

### Epic E3 — Protect face data

**US-06**
As a developer, I want to protect stored face images by hashing them so that
raw biometric data is never kept in plaintext.
*Acceptance criteria:* the program outputs a SHA-256 hash of the face data
rather than the raw image bytes.
*Story points:* 1 — *Priority:* High

## 4. Prioritised Product Backlog

| Rank | ID | Story | Priority (MoSCoW) | Points |
|------|----|-------|-------------------|--------|
| 1 | US-01 | Build the robot | Must have | 2 |
| 2 | US-02 | Show numbers on LED | Must have | 1 |
| 3 | US-03 | Capture face images | Must have | 2 |
| 4 | US-04 | Recognise faces | Must have | 3 |
| 5 | US-05 | Link face to number | Should have | 2 |
| 6 | US-06 | Hash face data | Must have | 1 |
