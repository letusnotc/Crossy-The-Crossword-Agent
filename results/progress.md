# How the creator did

Drawn by the code from the saved results. The full story is in [improvement_log.md](improvement_log.md).

![Words solved in each round](solved.svg)

![Words off target in each round](off_target.svg)

| Round | News day | Sports fan | Entertainment fan | Current affairs fan | Off target |
|---|---|---|---|---|---|
| 1 | 2026-12-19 | 2 | 2 | 0 | 11 |
| 2 | 2026-12-21 | 4 | 1 | 3 | 7 |
| 3 | 2026-12-26 | 8 | 7 | 5 | 3 |
| 4 | 2026-12-27 | 7 | 8 | 8 | 5 |
| 5 | 2026-12-28 | 7 | 6 | 7 | 2 |

## What it changed

- Round 1: Changed the word mix: entertainment/headline 1 to 2, entertainment/article 2 to 0, current_affairs/headline 1 to 2; Added rule "For article-level clues, replace niche side details with major story achievements, key opponents, or prominent events so that readers of that section can reliably solve them." because Article-level clues relied on obscure trivia like strength coaches, green pathways, and exact run counts, causing all readers to fail early on article words.; Added rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." because Headline clues referenced birthday visits and generic campaign words rather than central headline hooks, leading to missed solves across topics.. Kept: over 3 plays each, the practice puzzle averaged 5.3 off target, against 9.3 for this round's puzzle. A change must gain at least 1.
- Round 2: Changed the word mix: sports/headline 1 to 3, sports/article 2 to 0; Changed rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." to "For headline-level clues, incorporate distinct named entities or core quote keywords from the headline to make them instantly recognizable to readers scanning the news." because Entertainment and current affairs headline clues like 3D (RELEASE) and 5D (GUPTA) were missed or misguessed because they lacked the specific key terms from the headlines, leaving entertainment_fan with only 1 solve.. Undone: over 3 plays each, the practice puzzle averaged 5.3 off target, against 5.0 for this round's puzzle. A change must gain at least 1.
- Round 3: Changed the word mix: sports/article 2 to 1, entertainment/article 0 to 1, current_affairs/headline 2 to 1, current_affairs/article 1 to 2; Changed rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." to "For headline-level clues, focus strictly on the specific narrative action or event while omitting ancillary named entities, preventing non-domain readers from easily guessing the answer." because Headline clues provided too many secondary clues and distinct names, allowing sports_fan and entertainment_fan to solve almost all headlines outside their main topics and score well above the target range.. Undone: over 3 plays each, the practice puzzle averaged 3.0 off target, against 3.0 for this round's puzzle. A change must gain at least 1.
- Round 4: Changed the word mix: entertainment/headline 2 to 1, entertainment/article 0 to 2, current_affairs/headline 2 to 1; Changed rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." to "For headline-level clues, focus strictly on specific core events while avoiding major iconic details or broad context that allow non-domain readers to easily guess the answer." because Headline clues like PETRAPOLE, AIRLINES, VAISHALI, SHANKR, and FEMINISM were solved by all three readers regardless of their topic focus because the clues provided overt, high-recognition giveaways.. Kept: over 3 plays each, the practice puzzle averaged 3.0 off target, against 4.7 for this round's puzzle. A change must gain at least 1.
- Round 5: Changed the word mix: sports/article 2 to 3, entertainment/headline 1 to 0; Changed rule "For headline-level clues, focus strictly on specific core events while avoiding major iconic details or broad context that allow non-domain readers to easily guess the answer." to "For headline-level clues, describe the core event using distinct narrative details from the main story rather than general descriptors or broad context, ensuring only readers who scanned that topic can identify the answer." because Headline clues across current affairs, entertainment, and sports were solved by all three readers because their phrasing allowed easy guessing across domain boundaries.; Changed rule "For article-level clues, replace niche side details with major story achievements, key opponents, or prominent events so that readers of that section can reliably solve them." to "For article-level clues, focus on specific narrative actions and exact in-article outcomes rather than famous career achievements so that non-domain readers cannot easily solve them." because Article clues like DEVGN, NIZAM, and CARLSEN were solved by readers outside their respective domains because the clues referenced recognizable career traits or well-known general facts.. Undone: over 3 plays each, the practice puzzle averaged 2.7 off target, against 2.7 for this round's puzzle. A change must gain at least 1.

A round that isn't listed changed nothing.

## Did it really improve?

Rounds use different news, so a score can move because a day was easier. Here both creators get the same days.

![First creator against learned creator](comparison.svg)

The numbers are in [comparison.md](comparison.md).
