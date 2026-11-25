# Addition practice

## Problem, users and outcomes

Primary-school students need immediate feedback while practicing addition. The smallest journey is to open the page, answer five questions and see a score. A learner can complete the exercise without an account or teacher intervention.

## MVP requirements

- MVP-01 Show one addition question at a time from a five-question preset.
- MVP-02 Give immediate feedback for each valid submission and a final score after five answers.

## Exclusions and future enhancements

Exclude accounts, student records and teacher reporting. Optional later work includes difficulty choices and teacher-authored exercises.

## Input contract

The exercise uses five bundled pairs of integers from 0 through 10. Each answer is a required integer from 0 through 20, entered through a labeled field. Blank, decimal and out-of-range answers show an error and leave progress unchanged.

## Output contract

Show the current question number and correct or incorrect feedback in text. After the fifth answer show a score from 0 to 5. Progress lives in page memory and reload starts a new session. The tool creates no stored records or network requests after load.

## Feasibility and technology

HTML and JavaScript can implement the exercise directly. Vue is an alternative if the factory's quiz reference will be extended. Static delivery avoids server state. Use the prototype profile. No external feasibility research is needed for local integer arithmetic.

## Complexity, cost and risks

Low complexity because scoring and state are local. USD 0 external setup and monthly cost for one local classroom demo on existing equipment, excluding staff time. Keep student names and responses out of storage and telemetry. Use original exercises and check license notices if reusing components. Provide keyboard controls and text feedback.

## Acceptance and evaluation

- AC-01 (MVP-01) Browser test shows exactly one question at each of five steps and permits keyboard submission.
- AC-02 (MVP-02) Submit four correct answers and one incorrect answer. Check feedback after each submission and a final score of 4/5.
- AC-03 (MVP-02) Submit an empty answer, 1.5 and 21. Check that each shows an error without advancing. Inspect browser storage and network calls for absence of submitted answers.

## Assumptions and open decisions

Confirmed in intake are addition practice and immediate feedback. Five preset questions, offline scoring and no student profiles are proposed defaults. No open blockers for review.

**Tóm tắt duyệt:** Trang luyện cộng gồm năm câu, báo đúng hoặc sai ngay và hiển thị điểm cuối. Bản đầu dùng câu hỏi có sẵn, không lưu thông tin học sinh và không phát sinh chi phí ngoài.
