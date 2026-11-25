# Reference acceptance and review

| ID | Acceptance | Verification |
| --- | --- | --- |
| QUIZ-01 | Present a question and grade a valid answer | PHPUnit API test and Playwright keyboard journey |
| QUIZ-02 | Reject an unlisted or incorrectly typed choice | PHPUnit API test |
| PRICE-01 | Calculate monthly cents and apply the ten-seat discount | Node unit and HTTP tests and Playwright pricing journey |
| PRICE-02 | Reject seats outside the supported integer range and show a recoverable network error | Node HTTP test and Playwright pricing journey |
| UX-01 | Fit a 320 px viewport and pass automated accessibility checks | Playwright and axe |
| PERF-01 | Complete ten local requests per API within 1 second per request | Playwright performance smoke check |

The quiz exposes a synthetic question and accepts only a listed integer. The planner accepts a seat count. Neither reference collects identifiers, stores submissions, or uses external analytics or AI. Authentication and database checks are inapplicable to these public stateless workflows.
