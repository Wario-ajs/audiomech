import assert from 'node:assert/strict';
import { test } from 'node:test';
import { VEICULOS_EXEMPLO, proximoId, semErros, validarCliente, validarVeiculo, type NovoVeiculo } from '../lib/cadastro.ts';
import { EXEMPLOS } from '../lib/triagens.ts';

const ok: NovoVeiculo = { clienteId: '1', marca: 'Fiat', modelo: 'Argo', ano: '2019', versao: '1.0', cor: 'Azul', placa: 'eee-4e44', km: '10', adaptacoes: '', outros: '', tipo: 'hatch' };
const campos = (v: Partial<NovoVeiculo>) => Object.keys(validarVeiculo({ ...ok, ...v }, VEICULOS_EXEMPLO));

test('cliente exige nome e contato; documento é opcional', () => {
  assert.deepEqual(Object.keys(validarCliente({ tipo: 'PF', nome: ' ', contato: '', documento: '' })), ['nome', 'contato']);
  assert.ok(semErros(validarCliente({ tipo: 'PJ', nome: 'X', contato: '1', documento: '' })));
});

test('veículo válido passa, com placa em qualquer formatação', () => assert.deepEqual(campos({}), []));

test('veículo recusa campos inválidos', () => {
  assert.deepEqual(campos({ cor: '', ano: '19', km: 'x', versao: ' ' }), ['versao', 'ano', 'km', 'cor']);
  assert.deepEqual(campos({ placa: '123' }), ['placa']);
});

test('placa repetida é recusada', () => assert.deepEqual(campos({ placa: 'aaa 0a00' }), ['placa']));

test('toda triagem de exemplo aponta para um veículo existente', () =>
  EXEMPLOS.forEach((t) => assert.ok(VEICULOS_EXEMPLO.some((v) => v.id === t.veiculoId))));

test('próximo id', () => assert.equal(proximoId([{ id: '2' }, { id: '9' }]), '10'));
