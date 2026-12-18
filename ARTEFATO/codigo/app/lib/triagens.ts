// Modelo e regras de listagem das triagens. Puro, sem React.
// atalho: dados fictícios em memória, trocar pela API quando existir (TSK-002).
import type { Carroceria, CorCarro, Sistema } from './iso.ts';

export const ETAPAS = {
  testes: 'Testes',
  bancada: 'Bancada',
  final: 'Diagnóstico final',
  aguardando: 'Aguardando aprovação',
  manutencao: 'Manutenção',
  arquivada: 'Arquivada',
  recusada: 'Não aprovada',
} as const;
export type Etapa = keyof typeof ETAPAS;
export const ETAPAS_ABERTAS = ['testes', 'bancada', 'final', 'aguardando', 'manutencao'] as const;

export type Triagem = {
  id: string;
  veiculo: string;
  cliente: string;
  placa: string;
  tipo: Carroceria;
  cor: CorCarro;
  sistema: Sistema;
  etapa: Etapa;
  passos: { feitos: number; total: number };
};

export const FILTROS = ['abertas', 'aguardando', 'manutenção', 'encerradas'] as const;
export type Filtro = (typeof FILTROS)[number];

export const aberta = (t: Triagem) => (ETAPAS_ABERTAS as readonly Etapa[]).includes(t.etapa);

export function filtrar(lista: Triagem[], filtro: Filtro): Triagem[] {
  const regra: Record<Filtro, (t: Triagem) => boolean> = {
    abertas: aberta,
    aguardando: (t) => t.etapa === 'aguardando',
    'manutenção': (t) => t.etapa === 'manutencao',
    encerradas: (t) => !aberta(t),
  };
  return lista.filter(regra[filtro]);
}

export const contarPorEtapa = (lista: Triagem[], etapa: Etapa) => lista.filter((t) => t.etapa === etapa).length;

// Percentual do atendimento: os testes ocupam os primeiros 30%.
export function andamento({ etapa, passos }: Triagem): number {
  if (etapa === 'testes') return passos.total ? Math.round((30 * passos.feitos) / passos.total) : 0;
  return { bancada: 45, final: 60, aguardando: 70, manutencao: 85, arquivada: 100, recusada: 100 }[etapa];
}

export function queixas(lista: Triagem[]): { sistema: Sistema; total: number }[] {
  const soma = new Map<Sistema, number>();
  for (const t of lista) soma.set(t.sistema, (soma.get(t.sistema) ?? 0) + 1);
  return [...soma].map(([sistema, total]) => ({ sistema, total })).sort((a, b) => b.total - a.total);
}

export const EXEMPLOS: Triagem[] = [
  { id: '1', veiculo: 'Hatch Exemplo 2018', cliente: 'Maria Exemplo', placa: 'AAA0A00', tipo: 'hatch', cor: 'Vermelho', sistema: 'correias', etapa: 'testes', passos: { feitos: 2, total: 5 } },
  { id: '2', veiculo: 'Sedã Exemplo 2020', cliente: 'Frota Exemplo Ltda', placa: 'BBB1B11', tipo: 'sedã', cor: 'Prata', sistema: 'motor', etapa: 'bancada', passos: { feitos: 5, total: 5 } },
  { id: '3', veiculo: 'Picape Exemplo 2021', cliente: 'Frota Exemplo Ltda', placa: 'CCC2C22', tipo: 'picape', cor: 'Azul', sistema: 'correias', etapa: 'aguardando', passos: { feitos: 5, total: 5 } },
  { id: '4', veiculo: 'SUV Exemplo 2019', cliente: 'Maria Exemplo', placa: 'DDD3D33', tipo: 'suv', cor: 'Branco', sistema: 'motor', etapa: 'arquivada', passos: { feitos: 9, total: 9 } },
];
