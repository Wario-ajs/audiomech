import assert from 'node:assert/strict';
import { test } from 'node:test';
import { EXEMPLOS, FILTROS, aberta, andamento, contarPorEtapa, filtrar, queixas } from '../lib/triagens.ts';

const ids = (f: (typeof FILTROS)[number]) => filtrar(EXEMPLOS, f).map((t) => t.id);

test('filtros separam abertas, aguardando, manutenção e encerradas', () => {
  assert.deepEqual(ids('abertas'), ['1', '2', '3']);
  assert.deepEqual(ids('aguardando'), ['3']);
  assert.deepEqual(ids('manutenção'), []);
  assert.deepEqual(ids('encerradas'), ['4']);
});

test('recusada conta como encerrada', () => assert.equal(aberta({ ...EXEMPLOS[0], etapa: 'recusada' }), false));

test('andamento cresce com os passos e não divide por zero', () => {
  assert.equal(andamento(EXEMPLOS[0]), 12);
  assert.equal(andamento({ ...EXEMPLOS[0], passos: { feitos: 0, total: 0 } }), 0);
  assert.equal(andamento(EXEMPLOS[3]), 100);
});

test('contagem e queixas', () => {
  assert.equal(contarPorEtapa(EXEMPLOS, 'bancada'), 1);
  assert.deepEqual(queixas(EXEMPLOS), [{ sistema: 'correias', total: 2 }, { sistema: 'motor', total: 2 }]);
});
