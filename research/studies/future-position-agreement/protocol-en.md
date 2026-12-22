# Do independent raters agree on a person's proposed Future position?

English · [Русский](protocol-ru.md)

**Status:** draft 0.2, 2026-12-22. Not registered, with no external or ethics review yet. Data collection has not started.

**Preparation:** the AI assistant Claude drafted the protocol, rubric and code from materials in this repository. A separate AI reviewer commented on version 0.1. Neither replaces human review, which the person responsible for the study must complete before registration.

**Translation:** this is an English version of the Russian draft for reviewers. If the two differ, the Russian text applies.

**Files:** [rubric and interview questions](rubric-en.md) · [analysis code](agreement.py) · [sample-size simulation](sample-size.csv)

## In brief

Temporistics is a typology from the Russian-speaking community. It has not been validated. It proposes that every person holds one of four "positions" toward the future. Four trained raters will independently read the same interviews, up to 100, and choose one position for each. We will learn whether their answers match much more often than chance would produce.

If they do not agree, this rubric cannot be used in other studies. If they do, that still does not show that the positions exist. People can agree and all be wrong.

## Why this matters

Two hypotheses recorded in this project depend on the Future position. Both documents are in Russian:

- [migraine and forecasting](../../instruments/migraine-forecasting-hypothesis-2026-10-01.md): H2 and H3 separate the first position from the rest;
- [age of the people served in church ministry](../../instruments/future-ministry-age-hypothesis-2026-10-30.md): H1 and H2 compare the first and fourth positions with the second and third.

Both require a check of rater agreement first. Without it, their results cannot be interpreted.

A quick search on 2026-12-22 found no published data on agreement between independent raters who assign Temporistics positions or Socionics types. It was not a systematic review. A full search is needed before registration, including eLibrary and the proceedings of Socionics conferences.

## Question and hypothesis

**Question.** How closely do four trained raters agree on the Future position when they read de-identified interview transcripts and use version 1 of the rubric? Version 1 will be the text frozen after the pilot.

**Primary measure.** Krippendorff's alpha for four unordered categories. Zero means agreement at chance level, and one means complete agreement.

**Hypothesis.** Alpha is at least 0.667. Krippendorff describes this value as the lowest limit at which tentative conclusions are still acceptable; the usual requirement is 0.800 [1].

An [early project plan](../../../raw/general/scientific-validation-plan.md) proposed something different: kappa above 0.7, at least ten typologists and 200 people. That plan concerned the whole type. This study concerns one position out of four. The threshold here is lower, but the whole interval must lie above it. With 100 interviews, that takes an alpha of about 0.75 or more.

## Decision rule

The decision uses the 95% interval, not the point estimate alone.

| Result | Conclusion | What we do |
|---|---|---|
| The whole interval is at or above 0.667 and the reading control passes | These four raters agree well enough for tentative conclusions | Check clearance for each hypothesis separately |
| The whole interval is below 0.667 | Agreement is insufficient | We do not test the hypotheses with this rubric |
| The interval includes 0.667, or the reading control fails despite a high alpha | No conclusion | We do not test the hypotheses with this rubric. We add no new interviews to this sample |

**Clearance for each hypothesis.** Overall alpha can be high even if raters confuse exactly the positions a hypothesis depends on. One more interval must therefore lie entirely at or above 0.667:

- for migraine H2 and H3, the first position against the rest;
- for ministry H1 and H2, the first and fourth positions against the second and third.

A positive conclusion applies only to these four people. If a later study uses other raters, it must measure agreement again. It must also use the same forced choice of position.

After a failure, the rubric may be revised, but it must then be tested on new interviews under a new registration. Every publication will list all earlier attempts. We will publish the result whatever it is.

## Participants

- Up to 100 adults aged 18 or over who speak the interview language fluently.
- We exclude people who have studied Temporistics or been typed with it, public figures, acquaintances of the raters, and anyone who depends on the organizers through work, study or church service.
- We ask about familiarity with Temporistics inside a list of several typologies, so that the topic is not revealed. After the interview we explain what was studied.
- We recruit people of different ages and genders from several unrelated sources. We do not ask about health or religion.
- We record how many people were invited, declined and dropped out.

An interrupted or unintelligible interview is replaced before rating begins. If a participant withdraws consent later, we delete their data and replace the interview before that block is analyzed. If we cannot reach 100 interviews, we publish a description without a decision.

This will be a convenience sample, not a random one. The result describes similar people, not the whole population.

## Raters and interviewers

- Four main raters and one reserve. Two of the main raters have experience assigning Temporistics positions, and two do not.
- The project author, the interviewers and the people who de-identify the texts do not become raters.
- Everyone trains from written materials only. Any clarification given during training is added to the rubric.
- Raters do not discuss the main interviews and do not see each other's answers until the work is finished. They are not told about the hypotheses on migraine and ministry. They receive a separate copy of the rubric without links. Afterwards we ask what they knew about the study.
- The reserve replaces a main rater only if that rater withdraws or misses a deadline set in advance. This is decided before agreement is calculated. The reserve then rates all interviews from the start, and we describe the incomplete ratings separately.
- Interviewers do not know the rubric. We record a code for each interviewer.

The repository is public, so the topic cannot be hidden completely. The OSF registration stays under embargo until rating ends.

## Procedure

1. **External review.** A psychometrician with no connection to the project reads the protocol. With the reviewer's consent, we publish the comments and our replies.
2. **Ethics approval.** Without it we do not run even the pilot.
3. **Pilot.** 12 interviews with other people: six for training and six for trial independent rating. The pilot is not part of the main analysis.
4. **Registration.** We correct and freeze the protocol, rubric, questions and code. We register them before the first main interview and report what the pilot showed.
5. **First block: 50 interviews.** Each follows one script and lasts about 30–40 minutes. We transcribe the recording and check the text against the audio. Each rater receives the texts of the block in their own random order.
6. **Interim check.** It decides whether the second block takes place.
7. **Second block: 50 more interviews** under the same rules.
8. **Analysis and publication.**

**When the pilot succeeds.** All four raters name the same plan domain in at least five of the six interviews, and no more than half of the ratings are marked "insufficient evidence". Agreement on the position does not affect this decision. If these conditions are not met, we correct the materials and run one more pilot with six new interviews. After a second failure the study does not begin. The report describes both pilots.

**De-identification.** We remove names, places, organizations, details of health and religion, and any mention of typologies. If the reason for an action is removed, we mark it "[personal reason removed]".

## What each rater records

Four fields are required for every interview:

- **Future position:** 1, 2, 3 or 4. A choice is always required, even in doubt. Otherwise hard cases would drop out of the calculation and agreement would look higher.
- **Insufficient evidence:** yes or no. This shows where the choice was close to a guess.
- **Plan domain in the first answer:** study and work, family and relationships, housing and moving, other, no plan named.
- **Worry about the future:** from 1 to 4.

The forced choice serves only to measure agreement. It is not a finding about the person, and participants are not told it.

## Two controls

**Reading control:** plan domain. It shows only that raters read the text carefully.

**Judgment control:** worry about the future. Like the position, it must be inferred from the whole account. It shows whether these people can agree at all on something the text does not state directly.

A control passes if the lower bound of its interval is at least 0.667. When agreement on the position is low, the controls help explain why, but they do not change the decision:

| Reading control | Judgment control | Likely cause |
|---|---|---|
| Passed | Passed | The rubric, or the division into four positions itself |
| Passed | Failed | Cannot be told apart: the texts, the training or the rubric |
| Failed | Either | A breakdown in the procedure. The rubric cannot be judged |

## Sample size

We chose the sample by simulation, with 2,000 artificial studies per scenario. Positions were either equally common or uneven, from 10% for the first to 50% for the third. Errors were either scattered over all interviews or concentrated in hard ones. The table shows the least favorable of these four scenarios for four raters.

| Interviews | Correctly finds sufficient agreement at alpha 0.80 | Correctly finds insufficient agreement at alpha 0.40 |
|---|---|---|
| 40 | 48% | 84% |
| 60 | 62% | 96% |
| 80 | 72% | 99% |
| **100** | **81%** | **over 99%** |
| 120 | 88% | over 99% |
| 200 | 98% | over 99% |

With 100 interviews and a true alpha of exactly 0.667, the wrong conclusion "sufficient" occurred in no more than 4% of cases, and "insufficient" in no more than 3%. If the true alpha is close to 0.667, the study will almost always end without a conclusion. If 70% of people hold one position, the 81% falls to 69%.

**For clearing the hypotheses, 100 interviews may be too few.** This is how often a hypothesis would be cleared with 100 interviews:

| Clearance | Alpha 0.80, equal positions | Alpha 0.80, first position held by 10% | Alpha 0.90, first position held by 10% |
|---|---|---|---|
| Migraine | 63% | 36% | 84% |
| Ministry | 78% | 64% | 99% |

At alpha 0.80 with 200 interviews, the migraine hypothesis would be cleared in 89% of cases if positions are equally common and in 57% if the first is rare. One hundred interviews therefore answer the main question, but a failure to clear the migraine hypothesis may simply reflect too little data.

The number of raters matters little in this model: 79% with three, 81% with four or five. But the model treats raters as interchangeable. Real raters may differ in accuracy and in the answers they favor, and another group of four would then obtain a different alpha.

## Interim check

When all four raters finish the first block, a person who does not rate runs:

```powershell
python agreement.py analyze ratings.csv --interim
```

The program reports only "stop" or "continue". The study stops if the 99% interval lies entirely below 0.667. It cannot stop because of a good result.

At a true alpha of 0.40, this check would spare the second block in at least 73% of cases, or in 45% if 70% of people hold one position. The error rates above already include this check. After a stop, we publish the full analysis of the 50 interviews with 95% intervals and state that the study ended early.

## Analysis

**Primary.** Krippendorff's alpha for the "position" field over all interviews and four raters. The interval comes from the jackknife, which leaves out one interview at a time. Hughes reports that this method gives better intervals than the customary bootstrap [2]. He combines it with a modified estimate of alpha, whereas we use the ordinary one, so we checked its accuracy separately. With 100 interviews and four raters, the interval contained the true value in at least 92% of cases, against a nominal 95%.

**Clearance and controls.** The same calculation for the two comparisons and the two controls. For worry, the distance between scores is taken into account.

**Secondary, with no influence on the decision:**

- agreement on each position against the rest;
- agreement within each pair of raters, to compare experienced raters with newcomers;
- agreement when "insufficient evidence" counts as a fifth category;
- the share of such marks and the number of choices for each position;
- which positions are confused most often;
- mean worry for each position. If the third is chosen mostly for the most worried people, the rubric may be measuring anxiety.

The code treats missing, repeated and invalid values as errors and stops. It gives a decision only for 100 interviews and four raters, or after an early stop. Any analysis beyond this list will be called exploratory. The report will follow the GRRAS guidelines [3].

## What this study will not show

- **Whether the ratings are correct.** Raters could agree in mistaking anxiety for the third position and a planning habit for the first. That requires another study that measures these traits separately.
- **Stability.** Each person gives one interview. Yet the source says that in the fourth position a person's picture of the future may change by the next day.
- **The nature of the positions,** innateness, or any link with ability, health or compatibility.
- **How other raters would perform.** The interval reflects chance in the choice of interviews, not in the choice of these four people.

## Protecting participants and data

- Consent separately covers recording, transcription, storage, publication of ratings and the right to withdraw. The deadline for withdrawing data is stated in advance. If the topic is revealed only after the interview, the ethics committee must approve this.
- Talking about the future can cause anxiety. Participants may skip any question or end the interview without giving a reason.
- Audio is deleted once the transcript has been checked. The key to names is stored separately with restricted access.
- We publish ratings under random numbers, the rubric, the code and deviations from the plan. We do not publish full transcripts, because a person may be recognized from their story even without a name.
- Participant data are never placed in this repository. It is public, and a deleted file stays in its history.
- A cloud transcription service may be used only with the participant's explicit consent. AI does not act as a rater.

## To decide before registration

| Question | Proposal in this draft |
|---|---|
| Who is responsible for the study and who gives ethics approval? | A university co-author and their committee |
| Which language are the interviews in? | One language for the whole study. The rubric and its sources are currently in Russian |
| Are the 0.667 threshold and the pilot conditions suitable? | An external psychometrician approves them |
| Are 100 interviews enough if the migraine hypothesis matters most? | First use the pilot to estimate how rare the first position is |
| Who will rate, how much are they paid, and how is experience confirmed? | Not decided |
| Where are participants recruited, and how are they thanked? | Not decided |
| Where and for how long are recordings and the key to names kept? | According to the institution's rules and national law |

## References

1. Krippendorff K. Reliability in Content Analysis: Some Common Misconceptions and Recommendations. *Human Communication Research*, 2004, 30(3), 411–433. [doi:10.1111/j.1468-2958.2004.tb00738.x](https://doi.org/10.1111/j.1468-2958.2004.tb00738.x)
2. Hughes J. Toward improved inference for Krippendorff's Alpha agreement coefficient. *Journal of Statistical Planning and Inference*, 2024, 233, 106170. [doi:10.1016/j.jspi.2024.106170](https://doi.org/10.1016/j.jspi.2024.106170), [preprint](https://arxiv.org/abs/2210.13265)
3. Kottner J. et al. Guidelines for Reporting Reliability and Agreement Studies (GRRAS) were proposed. *Journal of Clinical Epidemiology*, 2011, 64(1), 96–106. [doi:10.1016/j.jclinepi.2010.03.002](https://doi.org/10.1016/j.jclinepi.2010.03.002)

Bibliographic details were checked against Crossref on 2026-12-22, and the finding in [2] against the preprint abstract. The full texts have not been read. Before registration, the threshold from [1] and the choice of interval from [2] must be checked against them.
