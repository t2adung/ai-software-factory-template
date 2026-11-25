# Node.js + React pricing planner

Run `npm ci` from this directory, then start `npm start` and `npm run dev` in separate terminals. Open http://127.0.0.1:5174. Vite proxies API calls to port 3101.

The planner accepts 1–100 seats, charges $12 per seat for teams under ten, and $9 per seat from ten upward. The API calculates integer cents. Run `npm run test:unit` and `npm run test:integration` for backend checks, or the root Playwright suite for the browser flow.
