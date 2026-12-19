// Clientes e veículos: catálogo, validação e inclusão (RF-10, RF-11). Puro, sem React.
import { CORES_CARRO, type Carroceria, type CorCarro } from './iso.ts';

export type Cliente = { id: string; tipo: 'PF' | 'PJ'; nome: string; contato: string; documento: string };
export type Veiculo = {
  id: string; clienteId: string; marca: string; modelo: string; ano: string; versao: string;
  cor: CorCarro; placa: string; km: string; adaptacoes: string; outros: string; tipo: Carroceria;
};
export type NovoCliente = Omit<Cliente, 'id'>;
export type NovoVeiculo = Omit<Veiculo, 'id' | 'cor' | 'tipo'> & { cor: string; tipo: string };
export type Erros<T> = Partial<Record<keyof T, string>>;

export const OUTRO = 'Outro';
// atalho: catálogo de exemplo, trocar por base completa (ex.: tabela FIPE) antes do piloto.
export const CATALOGO: Record<string, Record<string, Carroceria>> = {
  Volkswagen: { Gol: 'hatch', Polo: 'hatch', Virtus: 'sedã', 'T-Cross': 'suv', Saveiro: 'picape' },
  Chevrolet: { Onix: 'hatch', 'Onix Plus': 'sedã', Tracker: 'suv', S10: 'picape' },
  Fiat: { Argo: 'hatch', Cronos: 'sedã', Pulse: 'suv', Strada: 'picape' },
  Toyota: { Yaris: 'hatch', Corolla: 'sedã', 'Corolla Cross': 'suv', Hilux: 'picape' },
  Hyundai: { HB20: 'hatch', HB20S: 'sedã', Creta: 'suv' },
};

export const normalizarPlaca = (p: string) => p.toUpperCase().replace(/[^A-Z0-9]/g, '');

export function validarCliente(c: NovoCliente): Erros<NovoCliente> {
  const erros: Erros<NovoCliente> = {};
  if (!c.nome.trim()) erros.nome = c.tipo === 'PJ' ? 'Informe a razão social.' : 'Informe o nome.';
  if (!c.contato.trim()) erros.contato = 'Informe telefone ou e-mail.';
  return erros;
}

export function validarVeiculo(v: NovoVeiculo, existentes: Veiculo[]): Erros<NovoVeiculo> {
  const erros: Erros<NovoVeiculo> = {};
  for (const k of ['marca', 'modelo', 'versao'] as const) if (!v[k].trim()) erros[k] = 'Obrigatório.';
  if (!/^(19|20)\d\d$/.test(v.ano.trim())) erros.ano = 'Informe o ano com 4 dígitos.';
  if (!/^\d+$/.test(v.km.trim())) erros.km = 'Informe a quilometragem só com números.';
  if (!(v.cor in CORES_CARRO)) erros.cor = 'Escolha a cor.';
  if (!v.tipo) erros.tipo = 'Escolha a carroceria.';
  const placa = normalizarPlaca(v.placa);
  if (!/^[A-Z]{3}\d[A-Z0-9]\d{2}$/.test(placa)) erros.placa = 'Placa inválida (ex.: ABC1D23 ou ABC1234).';
  else if (existentes.some((e) => e.placa === placa)) erros.placa = 'Já existe veículo com esta placa.';
  return erros;
}

export const semErros = (e: object) => Object.keys(e).length === 0;
export const nomeVeiculo = (v: Veiculo) => `${v.marca} ${v.modelo} ${v.ano}`;
export const proximoId = (lista: { id: string }[]) => String(Math.max(0, ...lista.map((i) => Number(i.id))) + 1);

export const CLIENTES_EXEMPLO: Cliente[] = [
  { id: '1', tipo: 'PF', nome: 'Maria Exemplo', contato: '(00) 90000-0000', documento: '' },
  { id: '2', tipo: 'PJ', nome: 'Frota Exemplo Ltda', contato: 'contato@exemplo.com', documento: '' },
];
const base = { versao: '1.0', km: '80000', adaptacoes: '', outros: '' };
export const VEICULOS_EXEMPLO: Veiculo[] = [
  { ...base, id: '1', clienteId: '1', marca: 'Fiat', modelo: 'Argo', ano: '2018', cor: 'Vermelho', placa: 'AAA0A00', tipo: 'hatch', adaptacoes: 'Correia trocada' },
  { ...base, id: '2', clienteId: '2', marca: 'Toyota', modelo: 'Corolla', ano: '2020', cor: 'Prata', placa: 'BBB1B11', tipo: 'sedã' },
  { ...base, id: '3', clienteId: '2', marca: 'Toyota', modelo: 'Hilux', ano: '2021', cor: 'Azul', placa: 'CCC2C22', tipo: 'picape' },
  { ...base, id: '4', clienteId: '1', marca: 'Hyundai', modelo: 'Creta', ano: '2019', cor: 'Branco', placa: 'DDD3D33', tipo: 'suv' },
];
