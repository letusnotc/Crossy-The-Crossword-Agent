# Improvement log

Written by the code. Target: each persona solves 5 or 6 of 8. "Off target" is how many words the three personas are away from that in total, so 0 is perfect.

## Round 1: 2026-12-19

| Persona | Solved | Gave up |
|---|---|---|
| sports_fan | 2 of 8 | yes |
| entertainment_fan | 2 of 8 | yes |
| current_affairs_fan | 0 of 8 | yes |

Made with strategy 0. Off target: **11**.

**What went wrong:** All three readers scored far too low due to obscure article-level details and overly hard non-sports headline clues that failed to provide enough recognizable context.

**Changes tried:**

- Changed the word mix: entertainment/headline 1 to 2, entertainment/article 2 to 0, current_affairs/headline 1 to 2
- Added rule "For article-level clues, replace niche side details with major story achievements, key opponents, or prominent events so that readers of that section can reliably solve them." because Article-level clues relied on obscure trivia like strength coaches, green pathways, and exact run counts, causing all readers to fail early on article words.
- Added rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." because Headline clues referenced birthday visits and generic campaign words rather than central headline hooks, leading to missed solves across topics.

**Practice puzzle, same news:** {'sports_fan': 8, 'entertainment_fan': 8, 'current_affairs_fan': 7}, 5 off target on its first play.

**Result:** Kept: over 3 plays each, the practice puzzle averaged 5.3 off target, against 9.3 for this round's puzzle. A change must gain at least 1. The next round uses strategy 1. (49 Gemini calls)

## Round 2: 2026-12-21

| Persona | Solved | Gave up |
|---|---|---|
| sports_fan | 4 of 8 | yes |
| entertainment_fan | 1 of 8 | yes |
| current_affairs_fan | 3 of 8 | no |

Made with strategy 1. Off target: **7**.

**What went wrong:** The current clues for headline-level entertainment and current affairs stories are insufficiently sharp, causing entertainment_fan to miss headline clues in their own topic while current_affairs_fan struggles with generic headline framing.

**Changes tried:**

- Changed the word mix: sports/headline 1 to 3, sports/article 2 to 0
- Changed rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." to "For headline-level clues, incorporate distinct named entities or core quote keywords from the headline to make them instantly recognizable to readers scanning the news." because Entertainment and current affairs headline clues like 3D (RELEASE) and 5D (GUPTA) were missed or misguessed because they lacked the specific key terms from the headlines, leaving entertainment_fan with only 1 solve.

**Practice puzzle, same news:** {'sports_fan': 8, 'entertainment_fan': 8, 'current_affairs_fan': 8}, 6 off target on its first play.

**Result:** Undone: over 3 plays each, the practice puzzle averaged 5.3 off target, against 5.0 for this round's puzzle. A change must gain at least 1. The next round uses strategy 1. (50 Gemini calls)

## Round 3: 2026-12-26

| Persona | Solved | Gave up |
|---|---|---|
| sports_fan | 8 of 8 | no |
| entertainment_fan | 7 of 8 | no |
| current_affairs_fan | 5 of 8 | no |

Made with strategy 1. Off target: **3**.

**What went wrong:** Scores were too high overall (8, 7, 5) because headline clues were overly descriptive and easy across all topics, allowing readers to solve outside their primary domain.

**Changes tried:**

- Changed the word mix: sports/article 2 to 1, entertainment/article 0 to 1, current_affairs/headline 2 to 1, current_affairs/article 1 to 2
- Changed rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." to "For headline-level clues, focus strictly on the specific narrative action or event while omitting ancillary named entities, preventing non-domain readers from easily guessing the answer." because Headline clues provided too many secondary clues and distinct names, allowing sports_fan and entertainment_fan to solve almost all headlines outside their main topics and score well above the target range.

**Practice puzzle, same news:** {'sports_fan': 7, 'entertainment_fan': 8, 'current_affairs_fan': 7}, 4 off target on its first play.

**Result:** Undone: over 3 plays each, the practice puzzle averaged 3.0 off target, against 3.0 for this round's puzzle. A change must gain at least 1. The next round uses strategy 1. (48 Gemini calls)

## Round 4: 2026-12-27

| Persona | Solved | Gave up |
|---|---|---|
| sports_fan | 7 of 8 | no |
| entertainment_fan | 8 of 8 | no |
| current_affairs_fan | 8 of 8 | no |

Made with strategy 1. Off target: **5**.

**What went wrong:** All three readers scored above the target range (7, 8, and 8 solves) because headline and article clues contained obvious contextual hints that allowed non-domain readers to easily guess them.

**Changes tried:**

- Changed the word mix: entertainment/headline 2 to 1, entertainment/article 0 to 2, current_affairs/headline 2 to 1
- Changed rule "For headline-level clues, explicitly include the main subject's claim to fame or primary event rather than minor personal details to ensure high headline recognition." to "For headline-level clues, focus strictly on specific core events while avoiding major iconic details or broad context that allow non-domain readers to easily guess the answer." because Headline clues like PETRAPOLE, AIRLINES, VAISHALI, SHANKR, and FEMINISM were solved by all three readers regardless of their topic focus because the clues provided overt, high-recognition giveaways.

**Practice puzzle, same news:** {'sports_fan': 5, 'entertainment_fan': 6, 'current_affairs_fan': 6}, 0 off target on its first play.

**Result:** Kept: over 3 plays each, the practice puzzle averaged 3.0 off target, against 4.7 for this round's puzzle. A change must gain at least 1. The next round uses strategy 2. (49 Gemini calls)

## Round 5: 2026-12-28

| Persona | Solved | Gave up |
|---|---|---|
| sports_fan | 7 of 8 | no |
| entertainment_fan | 6 of 8 | no |
| current_affairs_fan | 7 of 8 | no |

Made with strategy 2. Off target: **2**.

**What went wrong:** All three readers scored too high (7, 6, and 7 solves) because headline clues remain overly easy for non-domain readers while article clues are also being solved across topics.

**Changes tried:**

- Changed the word mix: sports/article 2 to 3, entertainment/headline 1 to 0
- Changed rule "For headline-level clues, focus strictly on specific core events while avoiding major iconic details or broad context that allow non-domain readers to easily guess the answer." to "For headline-level clues, describe the core event using distinct narrative details from the main story rather than general descriptors or broad context, ensuring only readers who scanned that topic can identify the answer." because Headline clues across current affairs, entertainment, and sports were solved by all three readers because their phrasing allowed easy guessing across domain boundaries.
- Changed rule "For article-level clues, replace niche side details with major story achievements, key opponents, or prominent events so that readers of that section can reliably solve them." to "For article-level clues, focus on specific narrative actions and exact in-article outcomes rather than famous career achievements so that non-domain readers cannot easily solve them." because Article clues like DEVGN, NIZAM, and CARLSEN were solved by readers outside their respective domains because the clues referenced recognizable career traits or well-known general facts.

**Practice puzzle, same news:** {'sports_fan': 7, 'entertainment_fan': 6, 'current_affairs_fan': 5}, 1 off target on its first play.

**Result:** Undone: over 3 plays each, the practice puzzle averaged 2.7 off target, against 2.7 for this round's puzzle. A change must gain at least 1. The next round uses strategy 2. (49 Gemini calls)
