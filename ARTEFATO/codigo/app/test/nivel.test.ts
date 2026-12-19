import assert from 'node:assert/strict';
import test from 'node:test';
import { variacaoDb } from '../lib/nivel.ts';

test('nível constante não varia; redução de ruído aparece como queda', () => {
  assert.equal(variacaoDb([-20, -20, -20, -20, -20, -20]), 0);
  assert.equal(variacaoDb([-20, -20, -26, -30, -32, -32]), -12);
  assert.equal(variacaoDb([-20, -20]), null);
});

test('ignora leituras vazias (-160) e picos isolados', () => {
  assert.equal(variacaoDb([-160, -20, -20, -20, -160, -20, -20, -20]), 0);
  assert.equal(variacaoDb([-20, -20, -2, -20, -20, -20, -20, -20, -20]), 0);
});
