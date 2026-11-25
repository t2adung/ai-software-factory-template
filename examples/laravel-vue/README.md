# Laravel + Vue quiz

Install the locked dependencies and create the Laravel runtime directories as shown in the root README. In this directory, start the API and Vue frontend in separate terminals:

```bash
php -S 127.0.0.1:3100 -t public public/index.php
npm run dev
```

Open http://127.0.0.1:5173. Vite proxies the same-origin API calls. The quiz uses a public fixture and stores no attempts. Run `php vendor/bin/phpunit` from here for backend verification, or use the root Playwright suite to check the browser flow.
