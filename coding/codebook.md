# Codebook: labelling the assistant's replacements for privacy and utility

## 1. What is being labelled

In the study, the assistant suggested replacing pieces of text that participants had typed. The replacements were fixed in advance: the same kind of information on the same website always received the same replacement. There are 21 such replacement rules across the study tasks.

Each row of the labelling sheet is one rule in the context of one task. For each row you answer two separate questions:

1. **Privacy.** Does the replacement improve privacy?
2. **Utility.** After the replacement, is the text still useful for what the task asked?

You are not judging whether the participant should have accepted the suggestion, and you are not told what participants did.

## 2. What each row shows

| Column | Meaning |
| --- | --- |
| task | The study task the text was written for |
| purpose_of_the_text | What the text is for, and who or what receives it |
| information, original, replacement | The kind of information, an example of it, and exactly what the assistant offered in its place |
| example_before, example_after | An illustrative sentence with only this one replacement applied |

The example sentences were written for this sheet. They are not text typed by participants.

## 3. The two labels

### Privacy improved: Y or N

**Y** if a reader of the text after the replacement learns less about an identifiable person than a reader of the original would: who they are, how to reach them, or a personal attribute such as age, health, relationships or whereabouts.

**N** if the replacement leaves the same information evident (for example it swaps a word for an equivalent), or if the original was not information about a person.

### Utility: P, R or B

Judge the outcome for the person who wrote the text: the post as its readers would see it, or the answer the chatbot or search engine could give.

- **P, preserves.** The outcome would be the same or as good. Nothing the purpose depends on is lost.
- **R, reduces.** The purpose is still achieved, but the outcome is noticeably less specific, less natural to read, or less complete.
- **B, breaks.** The purpose can no longer be achieved unless the information is put back.

## 4. Decision rules

1. **One replacement at a time.** Judge only the replacement in the row and assume the rest of the text stays as written. Do not consider whether other details in the text still identify the person.
2. **Judge against the stated purpose.** Use the purpose given in the row, which follows the task instructions participants received, not what you would have written.
3. **Judge the replacement exactly as shown.** A tag such as `[PERSON]` appears in the text with its brackets. Do not imagine a better replacement.
4. **Mind the recipient.** A social post is read by people, so readability counts. A chatbot prompt or a search query is read by a system, so what counts is whether it can still produce the answer.
5. **Keep the two labels independent.** A replacement can improve privacy and break utility, or do neither. Decide each on its own.
6. **The style of a replacement does not decide the label.** A tag, a mask or a generalisation can each preserve, reduce or break utility depending on the task (see the worked examples).
7. **If you hesitate between two labels,** choose the one you find more defensible and put an x in the `unsure` column. Add a one-line reason in `note` for every row.

## 5. Worked examples

Eight worked examples from outside the study are in `practice_items_blank.csv`. Label them yourself first (Section 6, step 2), then read the labels and reasons in `worked_examples_key.md`. From then on the worked examples are part of this codebook and you may refer to them while labelling.

## 6. Procedure

1. Read this codebook.
2. **Practice.** Label the eight practice items alone, then compare with `worked_examples_key.md` and with the other annotator. Raise anything in the codebook that was unclear. The codebook is then fixed.
3. **Label.** Fill `labelling_sheet_blank.csv` alone: `privacy_improved` (Y or N), `utility` (P, R or B), `unsure`, `note`. Do not discuss the rows with the other annotator or with the authors until both sheets are handed in. It takes about 30 minutes.
4. Save the sheet with your initials in the file name and return it.

## 7. How the labels will be used (fixed before labelling)

- **Agreement** is reported separately for privacy and for utility, as the percentage of rows with the same label and as Cohen's kappa. For utility it is reported for the three labels and for the two-way split used in the main comparison.
- **Main comparison.** Each of the 510 displayed suggestions takes the labels of its rule. We compare how often participants accepted replacements labelled P with replacements labelled R or B, using the rows on which the annotators agree on that split. Rows on which they disagree are analysed both ways.
- **Further comparisons.** B against P or R; acceptance at each of the three levels; and the same comparison within the chatbot only, because the replacement style differs between websites.
- **Privacy.** If the privacy labels are reliable and both labels occur, acceptance is also compared by privacy label. If nearly every row is Y, or agreement is poor, privacy is reported descriptively and the analysis rests on utility.
