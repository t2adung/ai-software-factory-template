import assert from 'node:assert/strict';
import { once } from 'node:events';
import { createServer } from 'node:http';
import test from 'node:test';
import { handleRequest } from '../src/controller.js';

test('quotes valid seats and rejects invalid API requests', async (context) => {
  const server = createServer(handleRequest).listen(0, '127.0.0.1');
  context.after(() => new Promise((resolve) => server.close(resolve)));
  await once(server, 'listening');
  const base = 'http://127.0.0.1:' + server.address().port;

  const response = await fetch(base + '/api/quote?seats=10');
  assert.equal(response.status, 200);
  assert.deepEqual(await response.json(), { seats: 10, monthlyCents: 9000 });
  for (const seats of ['', '0', '101', '2.5', 'NaN']) {
    const invalid = await fetch(base + '/api/quote?seats=' + seats);
    assert.equal(invalid.status, 422);
    assert.equal((await invalid.json()).error, 'Enter a whole number from 1 to 100.');
  }
  assert.equal((await fetch(base + '/missing')).status, 404);
  assert.equal((await fetch(base + '/api/quote?seats=10', { method: 'POST' })).status, 404);
});
