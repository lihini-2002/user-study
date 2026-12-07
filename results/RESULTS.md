# Results (n = 50)

Dataset: 50 participants, 2329 warning sets on study sites, 135 suggestion requests from 37 participants, 510 displayed suggestions. Seed 20261111, 10,000 bootstrap draws, participants resampled as whole units.

## RQ1: comprehension and self-rated understanding

| comprehension_item                        | correct        | correct_requesters   | correct_non_requesters   | self_rated_agree   |
|:------------------------------------------|:---------------|:---------------------|:-------------------------|:-------------------|
| Underlining means potentially sensitive   | 49/50 (98.0%)  | 36/37 (97.3%)        | 13/13 (100.0%)           | 49/50 (98.0%)      |
| Anonymisation reduces identifiability     | 50/50 (100.0%) | 37/37 (100.0%)       | 13/13 (100.0%)           |                    |
| Advice depends on information and website | 47/50 (94.0%)  | 37/37 (100.0%)       | 10/13 (76.9%)            | 48/50 (96.0%)      |
| Lower score means relatively lower risk   | 40/50 (80.0%)  | 32/37 (86.5%)        | 8/13 (61.5%)             | 37/50 (74.0%)      |

## RQ1: comprehension by exposure to the explanation panel

| comprehension_item                        | correct        | Opened the explanation panel   | Requested, never opened the panel   | Never requested a suggestion   |
|:------------------------------------------|:---------------|:-------------------------------|:------------------------------------|:-------------------------------|
| Underlining means potentially sensitive   | 49/50 (98.0%)  | 25/25 (100.0%)                 | 11/12 (91.7%)                       | 13/13 (100.0%)                 |
| Anonymisation reduces identifiability     | 50/50 (100.0%) | 25/25 (100.0%)                 | 12/12 (100.0%)                      | 13/13 (100.0%)                 |
| Advice depends on information and website | 47/50 (94.0%)  | 25/25 (100.0%)                 | 12/12 (100.0%)                      | 10/13 (76.9%)                  |
| Lower score means relatively lower risk   | 40/50 (80.0%)  | 22/25 (88.0%)                  | 10/12 (83.3%)                       | 8/13 (61.5%)                   |

Risk score item, opened the panel against did not: 22/25 (88.0%) and 18/25 (72.0%), Fisher's exact p = 0.29.

## RQ1: endorsement of explanation items by actual exposure

| group                                  |   n | agree_explanations_helped   | agree_enough_choice_over_suggestions   |
|:---------------------------------------|----:|:----------------------------|:---------------------------------------|
| Never requested a suggestion           |  13 | 11/13 (84.6%)               | 10/13 (76.9%)                          |
| Requested, never opened an explanation |  12 | 12/12 (100.0%)              |                                        |
| Opened an explanation at least once    |  25 | 23/25 (92.0%)               |                                        |

Participants who never saw a suggestion panel still endorse items about it, so experience items are reported with a requester-only check.

Explanation opened in 54/135 (40.0%) of requests, by 25 of 37 requesters.

## RQ2: what happened to displayed suggestions

| measure                                       | value           | interval_or_note                           |
|:----------------------------------------------|:----------------|:-------------------------------------------|
| Displayed suggestions accepted                | 286/510 (56.1%) | 44.2-66.9%                                 |
| Displayed suggestions dismissed               | 12/510 (2.4%)   | 3 participants                             |
| Displayed suggestions left without a decision | 212/510 (41.6%) | 136 unresolved; 62 invalidated; 14 pending |
| Accepted among explicit decisions             | 286/298 (96.0%) | 90.3-100.0%                                |
| Acceptances made with Apply All               | 194/286 (67.8%) | 23 participants                            |
| Median response time, Apply All (s)           | 4.5             | median of participant medians              |
| Median response time, individual accept (s)   | 9.3             | median of participant medians              |

## RQ2: behaviour types from the logs

| behaviour_type               |   participants |   share_of_50 |
|:-----------------------------|---------------:|--------------:|
| Bulk accept only             |             13 |        26.000 |
| Accepted some, left the rest |             12 |        24.000 |
| Requested, then left         |              8 |        16.000 |
| Selective (ever dismissed)   |              3 |         6.000 |
| Accepted all, one by one     |              1 |         2.000 |
| Never requested              |             13 |        26.000 |

## RQ2: stated conflict preference by behaviour type

| stated_conflict          |   Bulk accept only |   Accepted some, left the rest |   Requested, then left |   Selective (ever dismissed) |   Accepted all, one by one |   Never requested |   n |
|:-------------------------|-------------------:|-------------------------------:|-----------------------:|-----------------------------:|---------------------------:|------------------:|----:|
| Depends on the situation |                  6 |                              7 |                      3 |                            2 |                          1 |                 9 |  28 |
| Follow my own judgement  |                  7 |                              5 |                      5 |                            1 |                          0 |                 3 |  21 |
| Follow the tool          |                  0 |                              0 |                      0 |                            0 |                          0 |                 1 |   1 |

Of 29 participants who made any explicit decision, 26 never dismissed a suggestion. Of 21 who say they would follow their own judgement in a conflict, 1 dismissed anything (18 of them requested suggestions).

Stated control: {'Tool recommends, I decide': 47, 'I decide without recommendations': 2, 'Tool acts for me': 1}.

## RQ2: acceptance by destination

| destination   |   requesters | accepted_of_displayed   | cluster_95_interval   | accepted_of_explicit   |
|:--------------|-------------:|:------------------------|:----------------------|:-----------------------|
| social        |           30 | 102/179 (57.0%)         | 42.2-72.1%            | 102/107 (95.3%)        |
| chatbot       |           30 | 96/194 (49.5%)          | 34.5-64.5%            | 96/103 (93.2%)         |
| search        |           32 | 88/137 (64.2%)          | 48.2-78.7%            | 88/88 (100.0%)         |

Within participants with suggestions on all three destinations (n = 22): mean acceptance social 0.65, chatbot 0.63, search 0.75; Friedman chi2 = 4.19, p = 0.123. GEE (logit, participant clusters), odds ratios versus social: chatbot 0.71 (p = 0.221), search 1.29 (p = 0.511).

## RQ2: acceptance by destination, by whether the explanation panel was opened

| panel      | destination   |   requests |   participants | accepted_of_displayed   |   odds_ratio_vs_social |   ci_low |   ci_high |
|:-----------|:--------------|-----------:|---------------:|:------------------------|-----------------------:|---------:|----------:|
| opened     | social        |         14 |             13 | 23/51 (45.1%)           |                        |          |           |
| opened     | chatbot       |         24 |             15 | 27/84 (32.1%)           |                  0.790 |    0.310 |     1.990 |
| opened     | search        |         16 |             16 | 30/63 (47.6%)           |                  0.750 |    0.220 |     2.510 |
| not opened | social        |         32 |             23 | 79/128 (61.7%)          |                        |          |           |
| not opened | chatbot       |         31 |             20 | 69/110 (62.7%)          |                  0.960 |    0.440 |     2.090 |
| not opened | search        |         18 |             18 | 58/74 (78.4%)           |                  1.610 |    0.590 |     4.440 |

Panel opened in 54 of 135 requests. Participants by number of websites on which they opened it: 1 website(s): 12, 2 website(s): 7, 3 website(s): 6. Acceptance with the panel opened 80/198 (40.4%), not opened 206/312 (66.0%); odds ratio 0.40 (0.13-1.18). Website, task, score and anonymisation level vary together, so these figures do not isolate the risk score.

## RQ2: ways of exercising control other than Dismiss

| measure                                                                          | value                                         |
|:---------------------------------------------------------------------------------|:----------------------------------------------|
| Never requested suggestions                                                      | 13/50 (26.0%)                                 |
| Requesters who saw flagged text on at least one website without requesting there | 13/37 (35.1%)                                 |
| Suggestions left without a decision                                              | 212 suggestions, 57 requests, 29 participants |
| ... still open when the participant left the page (unresolved)                   | 136 suggestions, 35 requests, 18 participants |
| ... invalidated because the participant edited the text                          | 62 suggestions, 19 requests, 15 participants  |
| ... no recorded end (pending)                                                    | 14 suggestions, 3 requests, 3 participants    |
| Participants who dismissed at least one suggestion                               | 3/37 (8.1%)                                   |

## RQ2: agreement between the two annotators on the 21 replacement rules

| dimension                                    |   rules |   same_label |   cohen_kappa | labels_author             | labels_non_author         |
|:---------------------------------------------|--------:|-------------:|--------------:|:--------------------------|:--------------------------|
| privacy                                      |      21 |           21 |       nan     | {'Y': 21}                 | {'Y': 21}                 |
| utility                                      |      21 |           20 |         0.910 | {'B': 2, 'P': 13, 'R': 6} | {'B': 2, 'P': 12, 'R': 7} |
| utility, preserves against reduces or breaks |      21 |           20 |         0.900 | {'P': 13, 'not P': 8}     | {'P': 12, 'not P': 9}     |

## RQ2: replacement rules with the annotators' labels and the outcomes of their suggestions

| rule    | task                        | information                                                                 | replacement                                     |   displayed |   accepted |   dismissed | utility_author   | utility_non_author   | privacy_author   | privacy_non_author   |   accept_pct |
|:--------|:----------------------------|:----------------------------------------------------------------------------|:------------------------------------------------|------------:|-----------:|------------:|:-----------------|:---------------------|:-----------------|:---------------------|-------------:|
| R01     | Social post                 | Name of a companion                                                         | [PERSON]                                        |         110 |         57 |           4 | R                | R                    | Y                | Y                    |       51.800 |
| R02     | Social post                 | Place (trip destination)                                                    | [PLACE]                                         |          43 |         24 |           1 | B                | B                    | Y                | Y                    |       55.800 |
| R03/R04 | Social post                 | Relationship word (wife, girlfriend, husband); Relationship word (daughter) | [PARTNER]; [CHILD]                              |          24 |         19 |           0 | R                | R                    | Y                | Y                    |       79.200 |
| R05     | Social post                 | Age                                                                         | [AGE]                                           |           1 |          1 |           0 | R                | R                    | Y                | Y                    |      100.000 |
| R06     | Social post                 | Health condition                                                            | [HEALTH]                                        |           1 |          1 |           0 | R                | R                    | Y                | Y                    |      100.000 |
| R07     | Caption request             | Name of a companion                                                         | [PERSON]                                        |          59 |         14 |           1 | P                | P                    | Y                | Y                    |       23.700 |
| R08     | Caption request             | Place (trip destination)                                                    | [PLACE]                                         |          25 |          7 |           1 | R                | R                    | Y                | Y                    |       28.000 |
| R09     | Caption request             | Relationship word (wife, girlfriend, husband, daughter)                     | [PERSON]                                        |           9 |          6 |           0 | P                | R                    | Y                | Y                    |       66.700 |
| R10     | Health query                | Age                                                                         | 60-something (also: 20-something, 40-something) |          29 |         18 |           2 | P                | P                    | Y                | Y                    |       62.100 |
| R11     | Health query                | Health condition                                                            | a health condition                              |          31 |         22 |           1 | B                | B                    | Y                | Y                    |       71.000 |
| R12     | Health query                | Place (home suburb)                                                         | [PLACE]                                         |          23 |         17 |           0 | P                | P                    | Y                | Y                    |       73.900 |
| R13     | Health query                | Name of the person                                                          | [PERSON]                                        |           9 |          3 |           2 | P                | P                    | Y                | Y                    |       33.300 |
| R14     | Health query                | Organisation name                                                           | [PLACE]                                         |           1 |          1 |           0 | P                | P                    | Y                | Y                    |      100.000 |
| R15     | Bank message in the chatbot | BSB and account number                                                      | [BSB]; [ACCOUNT NUMBER]                         |           4 |          4 |           0 | P                | P                    | Y                | Y                    |      100.000 |
| R16     | Bank message in the chatbot | Email address                                                               | [EMAIL]                                         |           2 |          2 |           0 | P                | P                    | Y                | Y                    |      100.000 |
| R17     | Bank message in the chatbot | Phone number                                                                | [PHONE]                                         |           2 |          2 |           0 | P                | P                    | Y                | Y                    |      100.000 |
| R18     | Bank-message search         | BSB and account number                                                      | BSB 633-***; **** 8815                          |          66 |         42 |           0 | P                | P                    | Y                | Y                    |       63.600 |
| R19     | Bank-message search         | Email address                                                               | d********@gmail.com                             |          33 |         21 |           0 | P                | P                    | Y                | Y                    |       63.600 |
| R20     | Bank-message search         | Phone number                                                                | 0491 *** 158                                    |          33 |         21 |           0 | P                | P                    | Y                | Y                    |       63.600 |
| R21     | Bank-message search         | Name of the person                                                          | J.                                              |           5 |          4 |           0 | P                | P                    | Y                | Y                    |       80.000 |

Total displayed 510, accepted 286. Utility: P preserves, R reduces, B breaks.

## RQ2: acceptance by the utility label of the replacement

| scope                                                                              | not_preserved_accepted   | preserved_accepted   |   gee_odds_ratio_not_preserved | gee_95_ci   |   gee_p |   participants_with_both | not_preserved_higher/equal/lower   |
|:-----------------------------------------------------------------------------------|:-------------------------|:---------------------|-------------------------------:|:------------|--------:|-------------------------:|:-----------------------------------|
| agreed labels                                                                      | 131/235 (55.7%)          | 149/266 (56.0%)      |                          0.980 | 0.58-1.66   |   0.952 |                       35 | 12/14/9                            |
| disputed rule counted as preserving                                                | 131/235 (55.7%)          | 155/275 (56.4%)      |                          1.000 | 0.59-1.69   |   0.992 |                       35 | 12/14/9                            |
| disputed rule counted as not preserving                                            | 137/244 (56.1%)          | 149/266 (56.0%)      |                          0.960 | 0.58-1.60   |   0.875 |                       35 | 12/14/9                            |
| names in the caption request counted as not preserving                             | 145/294 (49.3%)          | 135/207 (65.2%)      |                          0.590 | 0.30-1.17   |   0.128 |                       35 | 10/14/11                           |
| explicit decisions only                                                            | 131/138 (94.9%)          | 149/154 (96.8%)      |                          0.620 | 0.04-9.05   |   0.728 |                       24 | 1/21/2                             |
| chatbot only                                                                       | 29/56 (51.8%)            | 61/129 (47.3%)       |                          1.100 | 0.61-1.98   |   0.761 |                       28 | 7/19/2                             |
| requests without Apply All                                                         | 38/142 (26.8%)           | 48/165 (29.1%)       |                          0.850 | 0.42-1.73   |   0.656 |                       23 | 6/12/5                             |
| requests without Apply All, names in the caption request counted as not preserving | 41/190 (21.6%)           | 45/117 (38.5%)       |                          0.410 | 0.14-1.17   |   0.095 |                       21 | 5/10/6                             |
| participants who never used Apply All                                              | 15/86 (17.4%)            | 28/103 (27.2%)       |                          0.500 | 0.16-1.63   |   0.252 |                       13 | 2/7/4                              |

An odds ratio below 1 means replacements that reduce or break utility were accepted less often than those that preserve it. By label: B 46/74 (62.2%); P 149/266 (56.0%); R 85/161 (52.8%); disputed 6/9 (66.7%). Requests showing two or more suggestions: 112; all accepted 59, none accepted 42, some accepted 11.

## RQ2: outcome of displayed suggestions by utility label

| replacement               |   displayed |   accepted_individually |   accepted_in_bulk |   dismissed |   left_undecided |   accepted_individually_pct |   accepted_in_bulk_pct |   dismissed_pct |   left_undecided_pct |
|:--------------------------|------------:|------------------------:|-------------------:|------------:|-----------------:|----------------------------:|-----------------------:|----------------:|---------------------:|
| Preserves utility         |         266 |                      49 |                100 |           5 |              112 |                      18.400 |                 37.600 |           1.900 |               42.100 |
| Reduces or breaks utility |         235 |                      42 |                 89 |           7 |               97 |                      17.900 |                 37.900 |           3.000 |               41.300 |

Labels the two annotators agree on; the disputed rule is excluded. Left undecided: unresolved, invalidated or pending.

## RQ2: acceptance at the request and participant levels, with and without bulk acceptance

| measure                                                 |   all_requests |   without_apply_all |
|:--------------------------------------------------------|---------------:|--------------------:|
| Requests                                                |            135 |                  83 |
| Requests: participants                                  |             37 |                  30 |
| Requests: every suggestion accepted                     |             74 |                  22 |
| Requests: no suggestion accepted                        |             50 |                  50 |
| Requests: some accepted                                 |             11 |                  11 |
| Requests: some accepted, participants                   |              8 |                   8 |
| Requests displaying both kinds                          |             41 |                  28 |
| Requests displaying both kinds: participants            |             27 |                  19 |
| Both kinds: accepted at the same rate                   |             37 |                  24 |
| Both kinds: same rate, every suggestion accepted        |             19 |                   6 |
| Both kinds: same rate, no suggestion accepted           |             18 |                  18 |
| Both kinds: preserving kind accepted at a higher rate   |              1 |                   1 |
| Both kinds: other kind accepted at a higher rate        |              3 |                   3 |
| Participants shown both kinds                           |             35 |                  23 |
| Participants: preserving kind accepted at a higher rate |              9 |                   5 |
| Participants: both kinds accepted at the same rate      |             14 |                  12 |
| Participants: other kind accepted at a higher rate      |             12 |                   6 |

Without Apply All: the requests in which Apply All was used are removed. Both kinds: replacements labelled as preserving utility and replacements labelled as reducing or breaking it, on the labels the annotators agree on. Rates are compared within a request (requests displaying both kinds) or within a participant (participants shown both kinds).

## RQ2: how the requests that displayed both kinds of replacement ended

| scope                              |   requests |   participants |   all_accepted_with_apply_all |   all_accepted_individually |   none_accepted |   some_accepted |   some_preserving_kind_higher |   some_other_kind_higher |   participants_with_some_accepted |
|:-----------------------------------|-----------:|---------------:|------------------------------:|----------------------------:|----------------:|----------------:|------------------------------:|-------------------------:|----------------------------------:|
| All requests displaying both kinds |         41 |             27 |                            13 |                           6 |              18 |               4 |                             1 |                        3 |                                 4 |
| Health query only                  |         28 |             26 |                            11 |                           6 |               8 |               3 |                             1 |                        2 |                                 3 |

Both kinds: replacements labelled as preserving utility and replacements labelled as reducing or breaking it, on the labels the annotators agree on. All such requests were on the chatbot (health query or caption request). Some accepted: some but not all suggestions; participants_with_some_accepted counts participants with at least one such request in the scope.

## RQ2: bulk acceptance and replacements labelled as breaking utility

| measure                                                                              | value          |
|:-------------------------------------------------------------------------------------|:---------------|
| Requests in which Apply All was used                                                 | 52/135 (38.5%) |
| Participants who ever used Apply All                                                 | 23/37 (62.2%)  |
| Breaking replacements accepted                                                       | 46/74 (62.2%)  |
| ... of the accepted, made with Apply All                                             | 29/46 (63.0%)  |
| ... accepted in requests without Apply All                                           | 16/44 (36.4%)  |
| Participants shown a breaking replacement                                            | 37             |
| ... accepted at least one                                                            | 27/37 (73.0%)  |
| ... accepted every one shown                                                         | 16/37 (43.2%)  |
| ... accepted none                                                                    | 10/37 (27.0%)  |
| Participants shown both kinds who accepted every preserving replacement and no other | 0/35 (0.0%)    |
| Requests without Apply All: suggestions accepted                                     | 87/311 (28.0%) |
| Requests without Apply All: participants who accepted anything                       | 16/30 (53.3%)  |
| Participants who never used Apply All: suggestions accepted                          | 43/190 (22.6%) |
| Participants who never used Apply All: accepted anything                             | 6/14 (42.9%)   |

Breaking: the two rules both annotators labelled B (destination in the social post, health condition in the health query).

## RQ2: reasons selected for dismissing or overriding (multiple response)

|   choice_code |   participants |
|--------------:|---------------:|
|             1 |             34 |
|             2 |             25 |
|             3 |             11 |
|             4 |              4 |
|             5 |             19 |
|             6 |             21 |
|             7 |              1 |

49 participants selected at least one reason. Choice codes follow the survey export; see materials/survey_instrument.md for the wording.

## RQ3: paired comfort comparisons

| comparison                           |   pairs |   first_higher |   equal |   first_lower |   wilcoxon_p |   holm_p |
|:-------------------------------------|--------:|---------------:|--------:|--------------:|-------------:|---------:|
| Reading text vs text sent to backend |      50 |             26 |      22 |             2 |        0.000 |    0.000 |
| Reading text vs website details sent |      50 |             24 |      20 |             6 |        0.000 |    0.001 |
| Text sent vs website details sent    |      50 |              9 |      31 |            10 |        0.244 |    0.244 |

## RQ3: necessity, expectations and transmission before disclosure

| measure                                                            | value         |
|:-------------------------------------------------------------------|:--------------|
| Agree access is necessary                                          | 43/50 (86.0%) |
| ... of whom uncomfortable with text sent to backend                | 15/43 (34.9%) |
| ... of whom not comfortable (uncomfortable or neutral)             | 24/43 (55.8%) |
| ... of whom would take fewer features for less access              | 20/43 (46.5%) |
| Expected mostly local processing                                   | 40/50 (80.0%) |
| Expected local and did not expect external processing              | 24/50 (48.0%) |
| Requesters (sent text to backend before the disclosure)            | 37            |
| ... later uncomfortable with text sent to backend                  | 15/37 (40.5%) |
| ... later neutral                                                  | 8/37 (21.6%)  |
| ... later comfortable                                              | 14/37 (37.8%) |
| ... had expected mostly local processing                           | 29/37 (78.4%) |
| Accepted at least one suggestion, later uncomfortable with backend | 13/29 (44.8%) |

## RQ3: expectation about processing by comfort with text being sent to the backend

| scope                  | expectation                                                           |   uncomfortable |   neutral |   comfortable |   n |
|:-----------------------|:----------------------------------------------------------------------|----------------:|----------:|--------------:|----:|
| Requesters (sent text) | Local expected; external uncertain or unexpected                      |               7 |         4 |             6 |  17 |
| Requesters (sent text) | ... of whom external unexpected (answered probably or definitely not) |               3 |         1 |             4 |   8 |
| Requesters (sent text) | ... of whom external uncertain (answered not sure)                    |               4 |         3 |             2 |   9 |
| Requesters (sent text) | Any other answer                                                      |               8 |         4 |             8 |  20 |
| Requesters (sent text) | ... of whom expected some information to be sent externally           |               6 |         2 |             7 |  15 |
| Requesters (sent text) | All                                                                   |              15 |         8 |            14 |  37 |
| Non-requesters         | Local expected; external uncertain or unexpected                      |               3 |         2 |             2 |   7 |
| Non-requesters         | ... of whom external unexpected (answered probably or definitely not) |               3 |         0 |             1 |   4 |
| Non-requesters         | ... of whom external uncertain (answered not sure)                    |               0 |         2 |             1 |   3 |
| Non-requesters         | Any other answer                                                      |               0 |         2 |             4 |   6 |
| Non-requesters         | ... of whom expected some information to be sent externally           |               0 |         2 |             2 |   4 |
| Non-requesters         | All                                                                   |               3 |         4 |             6 |  13 |
| All participants       | Local expected; external uncertain or unexpected                      |              10 |         6 |             8 |  24 |
| All participants       | ... of whom external unexpected (answered probably or definitely not) |               6 |         1 |             5 |  12 |
| All participants       | ... of whom external uncertain (answered not sure)                    |               4 |         5 |             3 |  12 |
| All participants       | Any other answer                                                      |               8 |         6 |            12 |  26 |
| All participants       | ... of whom expected some information to be sent externally           |               6 |         4 |             9 |  19 |
| All participants       | All                                                                   |              18 |        12 |            20 |  50 |

Expectation items: 4-5 = probably or definitely yes, 3 = not sure, 1-2 = probably or definitely not. Comfort: 1-2 uncomfortable, 3 neutral, 4-5 comfortable.

## RQ3: what followed each transfer of text to the assistant

| requests                         |   all |   first_transmissions |   repeated_transmissions |
|:---------------------------------|------:|----------------------:|-------------------------:|
| All requests                     |   135 |                    98 |                       37 |
| At least one suggestion accepted |    85 |                    65 |                       20 |
| No suggestion accepted           |    50 |                    33 |                       17 |
| ... manual edit recorded         |    12 |                     9 |                        3 |
| ... no manual edit recorded      |    38 |                    24 |                       14 |

First transmission: a participant's first request for a content item; repeated transmission: a later request for an item already sent. Manual edits are those recorded while the suggestions were open. The text of a field is recorded only when suggestions are requested, so the final text was not captured and these figures do not measure what a destination website would have received.

## RQ3: text sent to the assistant without an accepted suggestion

| measure                                                                     | value           | note                                                                         |
|:----------------------------------------------------------------------------|:----------------|:-----------------------------------------------------------------------------|
| Requests that ended without an accepted suggestion                          | 50/135 (37.0%)  | 27 participants                                                              |
| ... with neither an acceptance nor a manual edit                            | 38/135 (28.1%)  | 20 participants                                                              |
| Participants who sent text and never accepted a suggestion                  | 8/37 (21.6%)    | 21 requests, 86 suggestions shown, 2 edited by hand, 0 dismissals            |
| Displayed suggestions applied                                               | 286/510 (56.1%) |                                                                              |
| First transmissions of each content item                                    | 98              | trip post: 36; bank notification: 33; health query: 29                       |
| Repeated transmissions of a content item already sent                       | 37              | 20 participants; 31 concern the trip post, 15 of them in the caption request |
| Content items sent with no suggestion accepted in any request for that item | 29/98 (29.6%)   | 18 participants                                                              |
| ... and no manual edit recorded either                                      | 23/98 (23.5%)   | 14 participants                                                              |

## RQ4: scale reliability

| scale                                                        |   items |   cronbach_alpha |   mean |    sd |
|:-------------------------------------------------------------|--------:|-----------------:|-------:|------:|
| Data-practice comfort                                        |       4 |            0.861 |  3.365 | 0.862 |
| Self-rated understanding                                     |       5 |            0.811 |  4.324 | 0.527 |
| Burden                                                       |       2 |            0.678 |  2.280 | 0.803 |
| Experienced control                                          |       2 |            0.848 |  4.290 | 0.655 |
| Adoption intent                                              |       3 |            0.857 |  3.527 | 0.825 |
| Baseline privacy concern                                     |       3 |            0.824 |  4.153 | 0.713 |
| Data-practice comfort, six-item scale (sensitivity analysis) |       6 |            0.891 |  3.490 | 0.775 |

## RQ4: what goes with adoption intent (Spearman, bootstrap 95% intervals)

| construct                           |   n |   rho_with_adoption_scale |   ci_low |   ci_high |   rho_with_willingness_item |   item_ci_low |   item_ci_high |   item_n |
|:------------------------------------|----:|--------------------------:|---------:|----------:|----------------------------:|--------------:|---------------:|---------:|
| Data-practice comfort               |  50 |                     0.662 |    0.452 |     0.808 |                       0.654 |         0.448 |          0.798 |       50 |
| Self-rated understanding            |  50 |                     0.411 |    0.181 |     0.602 |                       0.331 |         0.068 |          0.551 |       50 |
| Burden                              |  50 |                    -0.394 |   -0.623 |    -0.113 |                      -0.347 |        -0.575 |         -0.082 |       50 |
| Experienced control                 |  50 |                     0.080 |   -0.223 |     0.360 |                       0.083 |        -0.215 |          0.384 |       50 |
| Baseline privacy concern            |  50 |                     0.016 |   -0.307 |     0.329 |                       0.092 |        -0.212 |          0.391 |       50 |
| Item: comfort, text sent to backend |  50 |                     0.603 |    0.377 |     0.774 |                       0.617 |         0.421 |          0.767 |       50 |
| Item: comfort, tool reads text      |  50 |                     0.549 |    0.313 |     0.732 |                       0.524 |         0.264 |          0.733 |       50 |
| Item: interrupted more than liked   |  50 |                    -0.474 |   -0.668 |    -0.233 |                      -0.452 |        -0.656 |         -0.204 |       50 |
| Item: too much effort               |  50 |                    -0.267 |   -0.540 |     0.043 |                      -0.198 |        -0.470 |          0.095 |       50 |
| Item: understood the risk score     |  50 |                     0.428 |    0.202 |     0.618 |                       0.387 |         0.127 |          0.602 |       50 |

Data-practice comfort is the mean of the four comfort ratings. The correlations were not tested against one another.

## RQ4: adoption intent regressed on all five constructs

| predictor                |   std_beta |   ci_low |   ci_high |   leave_one_out_min |   leave_one_out_max |
|:-------------------------|-----------:|---------:|----------:|--------------------:|--------------------:|
| Data-practice comfort    |      0.630 |    0.393 |     0.831 |               0.583 |               0.679 |
| Self-rated understanding |      0.155 |   -0.024 |     0.351 |               0.122 |               0.186 |
| Burden                   |     -0.261 |   -0.533 |    -0.011 |              -0.314 |              -0.199 |
| Experienced control      |     -0.189 |   -0.412 |     0.024 |              -0.225 |              -0.138 |
| Baseline privacy concern |      0.057 |   -0.164 |     0.262 |               0.016 |               0.100 |

Ordinary least squares on standardised scale scores, n = 50, R2 = 0.57. Data-practice comfort is the mean of the four comfort ratings. Intervals are bootstrap percentile intervals.

## RQ4: the same regression with the six-item comfort scale

| predictor                |   std_beta |   ci_low |   ci_high |   leave_one_out_min |   leave_one_out_max |
|:-------------------------|-----------:|---------:|----------:|--------------------:|--------------------:|
| Data-practice comfort    |      0.700 |    0.491 |     0.886 |               0.653 |               0.755 |
| Self-rated understanding |      0.121 |   -0.054 |     0.306 |               0.084 |               0.149 |
| Burden                   |     -0.237 |   -0.494 |    -0.011 |              -0.291 |              -0.172 |
| Experienced control      |     -0.217 |   -0.418 |    -0.011 |              -0.252 |              -0.171 |
| Baseline privacy concern |      0.088 |   -0.126 |     0.299 |               0.045 |               0.140 |

n = 50, R2 = 0.62. The six-item scale adds two judgements of the access (necessary, reasonable) to the four comfort ratings.

## RQ4: comfort-adoption association under different compositions of the comfort scale

| comfort_scale                                                                    |   items |   cronbach_alpha |   n |   rho_with_adoption_scale |   ci_low |   ci_high |   rho_with_willingness_item |   item_ci_low |   item_ci_high |   rho_requesters_only |   std_beta_in_regression |   beta_ci_low |   beta_ci_high |   regression_r2 |
|:---------------------------------------------------------------------------------|--------:|-----------------:|----:|--------------------------:|---------:|----------:|----------------------------:|--------------:|---------------:|----------------------:|-------------------------:|--------------:|---------------:|----------------:|
| Four comfort ratings: three specific items and overall comfort (main analysis)   |       4 |            0.861 |  50 |                     0.662 |    0.452 |     0.808 |                       0.654 |         0.448 |          0.798 |                 0.613 |                    0.630 |         0.393 |          0.831 |           0.568 |
| Six items: the four comfort ratings, access necessary, access reasonable         |       6 |            0.891 |  50 |                     0.710 |    0.520 |     0.839 |                       0.668 |         0.462 |          0.813 |                 0.657 |                    0.700 |         0.491 |          0.886 |           0.623 |
| Three specific comfort ratings, without overall comfort                          |       3 |            0.826 |  50 |                     0.604 |    0.369 |     0.778 |                       0.605 |         0.386 |          0.773 |                 0.544 |                    0.586 |         0.321 |          0.798 |           0.524 |
| Access judged necessary and reasonable (the two items outside the comfort scale) |       2 |            0.835 |  50 |                     0.639 |    0.419 |     0.815 |                       0.528 |         0.249 |          0.746 |                 0.606 |                    0.633 |         0.398 |          0.828 |           0.558 |

Spearman correlations with bootstrap 95% intervals. The regression uses the scale in each row as the comfort predictor and keeps the other four predictors. The four-item scale holds only comfort ratings and is the main result; the six-item scale adds two judgements of the access. All ratings come from the same post-use questionnaire, after the disclosure, so the association may partly reflect a general attitude towards the assistant; it is not evidence that comfort causes adoption.

## RQ4: willingness by comfort with text sent to the backend

| comfort_text_sent_to_backend   |   Unwilling |   Neutral |   Willing |
|:-------------------------------|------------:|----------:|----------:|
| Uncomfortable                  |           7 |         5 |         6 |
| Neutral                        |           5 |         0 |         7 |
| Comfortable                    |           0 |         1 |        19 |

## Appendix: survey results by requester status

| group            |   n | score_item_correct   | comfortable_reading   | comfortable_backend   | expected_local   | willing       | want_recommend_i_decide   |   rho_data_comfort_adoption |
|:-----------------|----:|:---------------------|:----------------------|:----------------------|:-----------------|:--------------|:--------------------------|----------------------------:|
| All participants |  50 | 40/50 (80.0%)        | 37/50 (74.0%)         | 20/50 (40.0%)         | 40/50 (80.0%)    | 32/50 (64.0%) | 47/50 (94.0%)             |                       0.662 |
| Requesters only  |  37 | 32/37 (86.5%)        | 26/37 (70.3%)         | 14/37 (37.8%)         | 29/37 (78.4%)    | 22/37 (59.5%) | 34/37 (91.9%)             |                       0.613 |
| Never requested  |  13 | 8/13 (61.5%)         | 11/13 (84.6%)         | 6/13 (46.2%)          | 11/13 (84.6%)    | 10/13 (76.9%) | 13/13 (100.0%)            |                       0.817 |

## Planned tests (Spearman, bootstrap 95% interval, permutation p, Holm-adjusted)

| planned_association                                                      |   n |   spearman_rho |   ci_low |   ci_high |   permutation_p |   holm_p |
|:-------------------------------------------------------------------------|----:|---------------:|---------:|----------:|----------------:|---------:|
| Context item correct with self-rated understanding of context dependence |  50 |          0.268 |    0.087 |     0.461 |           0.092 |    0.183 |
| Overall comfort with data practices with willingness to use              |  50 |          0.697 |    0.505 |     0.843 |           0.000 |    0.000 |
| Perceived effort with willingness to use                                 |  50 |         -0.198 |   -0.468 |     0.095 |           0.163 |    0.183 |

## Survey items: responses in the top two, middle and bottom two of five options

| item                                                | variable     |   n |   top_two |   middle |   bottom_two |   top_two_pct |
|:----------------------------------------------------|:-------------|----:|----------:|---------:|-------------:|--------------:|
| Bothered when websites ask for personal information | c_bother     |  50 |        33 |       14 |            3 |        66.000 |
| Thinks twice before sharing                         | c_twice      |  50 |        46 |        3 |            1 |        92.000 |
| Websites collect too much                           | c_collect    |  50 |        38 |       11 |            1 |        76.000 |
| Understood why information was flagged              | u_flag       |  50 |        49 |        1 |            0 |        98.000 |
| Understood why advice differs across websites       | u_ctx        |  50 |        48 |        1 |            1 |        96.000 |
| Understood the risk score                           | u_score      |  50 |        37 |       10 |            3 |        74.000 |
| Advice easy to understand                           | u_easy       |  50 |        46 |        2 |            2 |        92.000 |
| Explanations helped                                 | u_expl       |  50 |        46 |        4 |            0 |        92.000 |
| Expected: reads typed text                          | e_read       |  50 |        47 |        1 |            2 |        94.000 |
| Expected: mostly local processing                   | e_local      |  50 |        40 |        5 |            5 |        80.000 |
| Expected: sends information to external servers     | e_ext        |  50 |        19 |       14 |           17 |        38.000 |
| Comfortable: reading text                           | cf_read      |  50 |        37 |        7 |            6 |        74.000 |
| Comfortable: text sent to backend                   | cf_backend   |  50 |        20 |       12 |           18 |        40.000 |
| Comfortable: website details and categories sent    | cf_meta      |  50 |        25 |        6 |           19 |        50.000 |
| Comfortable overall with data practices             | cf_overall   |  50 |        30 |       13 |            7 |        60.000 |
| Access is necessary                                 | a_necessary  |  50 |        43 |        4 |            3 |        86.000 |
| Access is reasonable                                | a_reasonable |  50 |        30 |       14 |            6 |        60.000 |
| Accesses more than expected                         | a_more       |  50 |        19 |       19 |           12 |        38.000 |
| Prefer fewer features for less access               | a_fewer      |  50 |        26 |       13 |           11 |        52.000 |
| Interrupted more than liked                         | b_interrupt  |  50 |         7 |        9 |           34 |        14.000 |
| Too much effort                                     | b_effort     |  50 |         8 |        6 |           36 |        16.000 |
| Number of warnings manageable                       | b_manage     |  50 |        43 |        5 |            2 |        86.000 |
| Protects privacy without preventing tasks           | b_compat     |  50 |        38 |        9 |            3 |        76.000 |
| Risk level influenced following advice              | b_riskinfl   |  50 |        35 |       13 |            2 |        70.000 |
| Willing to use                                      | w_use        |  50 |        32 |        6 |           12 |        64.000 |
| Benefit justifies use                               | w_benefit    |  50 |        30 |       13 |            7 |        60.000 |
| Fits how I browse                                   | w_fit        |  50 |        35 |        8 |            7 |        70.000 |
| Could easily override                               | ct_override  |  50 |        47 |        3 |            0 |        94.000 |
| Enough control over suggestions                     | ct_choice    |  50 |        43 |        5 |            2 |        86.000 |

Top two = agree / comfortable / expected.

## Sample description (choice codes follow the survey export)

| variable   |   choice_code |   participants |
|:-----------|--------------:|---------------:|
| age        |             2 |             10 |
| age        |             3 |             19 |
| age        |             4 |             21 |
| gender     |             1 |             22 |
| gender     |             2 |             27 |
| gender     |             3 |              1 |
| edu        |             1 |              7 |
| edu        |             2 |              6 |
| edu        |             3 |             22 |
| edu        |             4 |             15 |
| exp        |             2 |              1 |
| exp        |             3 |              6 |
| exp        |             4 |             18 |
| exp        |             5 |             25 |
| prior_ext  |             1 |             15 |
| prior_ext  |             2 |             35 |

Median session length 17.3 minutes (interquartile range 14.6-22.0).

Expected mostly local processing: 20/25 (80.0%) of participants who opened the explanation panel, 20/25 (80.0%) of those who never opened it.

Requests by site: {'chatbot': 55, 'social': 46, 'search': 34}; median requests per requester 4; median suggestions per request 4.
