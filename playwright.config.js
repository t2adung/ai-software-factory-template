import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './examples',
  testMatch: '**/*.browser.spec.js',
  use: {
    launchOptions: { executablePath: process.env.FACTORY_CHROMIUM || undefined },
  },
  webServer: [
    { command: 'npm run dev', cwd: './examples/laravel-vue', url: 'http://127.0.0.1:5173' },
    { command: 'npm run dev', cwd: './examples/node-react', url: 'http://127.0.0.1:5174' },
    { command: 'npm start', cwd: './examples/node-react', url: 'http://127.0.0.1:3101/api/quote?seats=1' },
    {
      command: 'php -S 127.0.0.1:3100 -t public public/index.php',
      cwd: './examples/laravel-vue',
      url: 'http://127.0.0.1:3100/api/quiz',
      gracefulShutdown: { signal: 'SIGTERM', timeout: 3000 },
    },
  ],
});
