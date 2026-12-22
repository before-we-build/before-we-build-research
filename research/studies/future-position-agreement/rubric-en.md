# Rubric: proposed Future position

English · [Русский](rubric-ru.md)

**Status:** draft 0.2, 2026-12-22. Not tested on interviews and not validated. It is not suitable for conclusions about individuals. Part of the [protocol](protocol-en.md).

**Translation:** this is an English version of the Russian rubric for reviewers. If the two differ, the Russian text applies. It has not been adapted or tested for rating interviews in English.

**Origin.** The column "What the source says" briefly paraphrases Dr. Radut's descriptions on temporistics.ru, which are in Russian: [Captain](http://temporistics.ru/types/future1), [Steersman](http://temporistics.ru/types/future2), [Stowaway](http://temporistics.ru/types/future3), [Passenger](http://temporistics.ru/types/future4). The signs, the rules for telling positions apart, the worry scale and the interview questions were written for this study. The source neither proposes nor confirms them.

**For organizers.** Raters receive a separate copy with only the sections from "How to rate" to "Rating form". They are not given the protocol, the questions or this introduction.

## How to rate

1. Read the whole transcript and do not choose anything yet.
2. Note the line numbers where the person describes a specific event: what they did, decided or felt. Events count for more than general statements about oneself.
3. For each position, mark the events for and against it.
4. Choose the position that at least two different events support and the others contradict least.
5. If there are no such events, or two positions fit equally well, choose the more likely one and mark "insufficient evidence".
6. Then record the plan domain and the worry about the future.

Rely only on the words in the text: you cannot see the person's face or hear their voice. Do not look for information about the person, and do not discuss the interview with other raters.

## Four positions

| Position | What the source says | Signs in the text | What counts against it |
|---|---|---|---|
| **1. Captain** | The future is an area of self-realization. The person keenly senses changes and their consequences, and plots their own route to a goal through intermediate points. Progress inspires them, even when it is imagined. Often they do not mind whether the goal is realistic | Names a goal and several steps toward it. Says that they set the direction of their life themselves. States directly that progress pleases or inspires them. When the route failed, looked for another way to the same goal | Easily changed the goal itself as interests changed. Waits for circumstances to give direction |
| **2. Steersman** | The future is a tool, not a goal. The person changes long-term plans without hesitation as interests change, and gets through unclear times fairly easily. As a rule, they trust the course of events and watch for changes. After taking one step, they see the next | Changed a goal and does not see this as a defeat. In an unclear time, acted as the situation required. Waited for the right moment and stepped in. Helped others choose a path | Subordinated life to one distant goal for years. Was stopped for a long time by uncertainty |
| **3. Stowaway** | The future is an area of fear and a criterion that strongly affects self-esteem. The person usually feels weak before it. They try to influence the future less so as not to make things worse. They are prone to excessive planning and activity for show | Judges their own worth by their prospects. Asks themselves whether they are doing enough for the future. Did not take a step for fear of making things worse. Preparation took the place of a step they were afraid of | A failed plan did not change how they see themselves. Says directly that the future does not trouble them |
| **4. Passenger** | As a rule, the person has little idea how to influence the future: it happens by itself. Often they see no need to think about it much. They may describe it in detail but answer differently tomorrow. They usually see only the first step and put off decisions | Says that life takes its own course and does not connect this with fear or self-esteem. Names only the first step. Put off a decision until the deadline and did not worry about it. Says directly that there is no point in thinking about the future | Followed a thought-out route for several years. Thinks about the future often and painfully |

## Similar cases

| What looks similar | How to tell them apart |
|---|---|
| 1 and 2: both notice changes and act | Attention to change does not separate these positions. Look at what remained when the plan failed. In the first, the goal stayed and the route changed. In the second, the goal changed easily too |
| 1 and 3: both plan in detail | What does the plan give the person? In the first, it inspires, even if the goal is unrealistic. In the third, it relieves anxiety or replaces a frightening step. Inaction after planning does not decide the choice by itself |
| 3 and 4: both feel they have little influence on the future, and both put things off | Is this connected with fear and self-judgment? In the third, yes. In the fourth, the question simply does not seem important |
| 2 and 4: both live without a distant plan | Does the person step in when something changes? In the second, yes. In the fourth, they do not see what they could influence |
| 2 and 3: both wait | What are they waiting for? In the second, the right moment. In the third, they wait because any step seems dangerous |

A detailed account of a day one year from now does not count against the fourth position: the source allows for such an answer.

## What does not indicate a position by itself

- anxiety, optimism or a confident tone;
- neatness, keeping a planner, or a job that involves planning;
- age, wealth, education or a life crisis;
- faith, or a decision made together with family;
- accuracy of forecasts;
- eloquence or length of answers.

**Fear** counts toward the third position only if the person connects the future with a judgment of themselves. Anxiety about a real threat without that connection does not count.

**The mark "[personal reason removed]"** means that the reason for an action was hidden to protect the person. Do not use such an event to choose a position.

## Worry about the future

| Score | What the text shows |
|---|---|
| 1 | No worry about the future |
| 2 | The person mentions worry, but it does not affect what they do |
| 3 | Worry changed one of the decisions described |
| 4 | Worry changed two or more of the decisions described |

Rate worry independently of the position you chose. A high score is possible with any of them.

## Rating form

| Field | Values | Column in the data file |
|---|---|---|
| Interview number | random code | `interview` |
| Rater | random code | `rater` |
| Future position | 1, 2, 3 or 4 | `position` |
| Insufficient evidence | 0 for no, 1 for yes | `insufficient` |
| Plan domain | `work` for study and work, `family` for family and relationships, `home` for housing and moving, `other` for anything else, `none` if no plan is named | `domain` |
| Worry about the future | 1, 2, 3 or 4 | `worry` |

If the first answer names several plans, rate the first one. Keep line numbers and a brief justification in a separate form: they are not part of the published file.

## Interview questions

The interviewer asks the questions in this order, does not mention Temporistics and does not suggest answers.

1. Is there something important that you expect to occupy you in the coming years? If so, tell me about it. If not, tell me how you picture the coming years.
2. Think of a time when your plans had to change. What happened, and what did you do?
3. Think of a time when it was unclear what would happen next. How did you live then?
4. Think of a decision whose consequences came only much later. How and when did you make it?
5. What has shaped how your life has gone in recent years? Give an example.
6. Imagine an ordinary day one year from now. What do you see?
7. What do you think and feel when you think about your future?
8. Think of someone close to you who was choosing their path. Did you take part in this, and how?

**Allowed follow-ups:** "Tell me more", "What happened then?", "Can you give an example?", "What did you feel at the time?"

If the person does not want to answer, the interviewer moves to the next question and notes the omission.
