import assert from 'node:assert/strict';
import { test } from 'node:test';
import { CARROCERIAS, CORES_CARRO, ICONES, SISTEMAS, carro, tom, type CorCarro, type Forma } from '../lib/iso.ts';

const valida = (formas: Forma[]) => {
  assert.ok(formas.length > 0);
  for (const f of formas) {
    assert.match(f.cor, /^#[0-9a-f]{6}$/);
    assert.ok(!f.pontos.includes('NaN') && f.pontos.split(' ').length >= 3);
  }
};

test('todo sistema tem ícone desenhável', () => SISTEMAS.forEach((s) => valida(ICONES[s])));

test('carroceria usa a cor escolhida', () => {
  for (const tipo of CARROCERIAS)
    for (const cor of Object.keys(CORES_CARRO) as CorCarro[]) {
      const { formas } = carro(tipo, cor);
      valida(formas);
      assert.ok(formas.some((f) => f.cor === CORES_CARRO[cor]));
    }
});

test('tom clareia e escurece', () => {
  assert.equal(tom('#808080', 1), '#ffffff');
  assert.equal(tom('#808080', -1), '#000000');
});
