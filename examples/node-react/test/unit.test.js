import assert from 'node:assert/strict';
import test from 'node:test';
import { quote } from '../src/quote.js';

test('quotes integer cents across the discount boundary', () => {
  assert.deepEqual(quote(9), { seats: 9, monthlyCents: 10800 });
  assert.deepEqual(quote(10), { seats: 10, monthlyCents: 9000 });
});
