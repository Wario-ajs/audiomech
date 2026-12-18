// Desenho isométrico: um perfil (x,z) extrudado na profundidade y. Puro, sem React.
export type Forma = { pontos: string; cor: string };
type P = [number, number];

export const SISTEMAS = ['motor', 'correias', 'freio', 'câmbio', 'escapamento', 'suspensão', 'rodas', 'não tenho certeza'] as const;
export type Sistema = (typeof SISTEMAS)[number];
export const CARROCERIAS = ['hatch', 'sedã', 'suv', 'picape'] as const;
export type Carroceria = (typeof CARROCERIAS)[number];
export const CORES_CARRO = {
  Branco: '#e8ecef', Prata: '#aab4bd', Preto: '#343b44', Vermelho: '#c8313c', Azul: '#2367c9', Amarelo: '#f2b200',
} as const;
export type CorCarro = keyof typeof CORES_CARRO;

export function tom(cor: string, k: number): string {
  return '#' + [1, 3, 5].map((i) => {
    const v = parseInt(cor.slice(i, i + 2), 16);
    return Math.round(k > 0 ? v + (255 - v) * k : v * (1 + k)).toString(16).padStart(2, '0');
  }).join('');
}

const iso = (x: number, y: number, z: number) => `${((x - y) * 0.866).toFixed(1)},${((x + y) * 0.5 - z).toFixed(1)}`;

function prisma(perfil: P[], y0: number, y1: number, cor: string): Forma[] {
  const seguinte = (i: number) => perfil[(i + 1) % perfil.length];
  const area = perfil.reduce((s, [x, z], i) => s + x * seguinte(i)[1] - seguinte(i)[0] * z, 0);
  const g = area > 0 ? 1 : -1;
  const lados = perfil
    .map(([x, z], i) => {
      const [a, b] = seguinte(i);
      const L = Math.hypot(a - x, b - z) || 1;
      const nx = (g * (b - z)) / L;
      const nz = (-g * (a - x)) / L;
      return {
        visivel: nx * 0.6 + nz > 0,
        ordem: x + a + z + b,
        pontos: [iso(x, y0, z), iso(a, y0, b), iso(a, y1, b), iso(x, y1, z)].join(' '),
        cor: tom(cor, nz > 0.3 ? 0.3 * nz : -0.35),
      };
    })
    .filter((f) => f.visivel)
    .sort((p, q) => p.ordem - q.ordem)
    .map(({ pontos, cor }) => ({ pontos, cor }));
  return [...lados, { pontos: perfil.map(([x, z]) => iso(x, y1, z)).join(' '), cor }];
}

const caixa = (x: number, z: number, w: number, h: number, y: number, d: number, cor: string) =>
  prisma([[x, z], [x + w, z], [x + w, z + h], [x, z + h]], y, y + d, cor);
const disco = (x: number, z: number, r: number, y: number, d: number, cor: string) =>
  prisma(Array.from({ length: 24 }, (_, i): P => [x + r * Math.cos((i / 12) * Math.PI), z + r * Math.sin((i / 12) * Math.PI)]), y, y + d, cor);

const M = '#9aa7b4', E = '#4b5662', AM = '#ffb020', VM = '#e5484d', PN = '#2a2f36';

export const ICONES: Record<Sistema, Forma[]> = {
  motor: [caixa(0, 0, 26, 16, 0, 16, M), caixa(3, 16, 20, 5, 3, 10, AM), ...[7, 13, 19].map((x) => caixa(x - 2, 21, 4, 4, 6, 4, E)), disco(26, 7, 5, 6, 4, E)].flat(),
  correias: [disco(6, 8, 10, 0, 6, E), disco(30, 14, 7, 0, 6, M), prisma([[4, 18], [30, 21], [30, 23], [4, 20]], 4, 7, AM), disco(6, 8, 3, 6, 2, AM), disco(30, 14, 2.5, 6, 2, AM)].flat(),
  freio: [disco(14, 12, 15, 0, 4, M), disco(14, 12, 6, 4, 4, E), caixa(19, 14, 10, 12, 2, 7, VM)].flat(),
  'câmbio': [disco(4, 11, 12, 0, 7, E), prisma([[4, 2], [30, 6], [30, 17], [4, 21]], 0, 10, M), disco(32, 11, 4, 2, 5, AM)].flat(),
  escapamento: [caixa(-6, 8, 16, 4, 4, 4, E), caixa(8, 3, 22, 13, 0, 12, M), caixa(30, 8, 12, 4, 4, 4, E), caixa(40, 7, 3, 6, 3, 6, AM)].flat(),
  'suspensão': [caixa(4, 0, 20, 3, 0, 14, E), ...[5, 10, 15, 20].map((z) => caixa(6, z, 16, 2.5, 1, 12, AM)), caixa(11, 23, 6, 7, 4, 6, M), caixa(4, 30, 20, 3, 0, 14, E)].flat(),
  rodas: [disco(14, 14, 16, 0, 10, PN), disco(14, 14, 10, 10, 1, M), disco(14, 14, 3, 11, 3, AM)].flat(),
  'não tenho certeza': [caixa(0, 0, 22, 22, 0, 18, E), caixa(9.5, 3, 3, 3, 18, 1, AM), caixa(9.5, 8, 3, 4, 18, 1, AM), caixa(9.5, 11, 7, 3, 18, 1, AM), caixa(13.5, 11, 3, 8, 18, 1, AM), caixa(6, 16, 10.5, 3, 18, 1, AM)].flat(),
};
export const VIEWBOX_ICONE = '-24 -32 64 60';

const PERFIL: Record<Carroceria, P[]> = {
  hatch: [[0, 6], [0, 19], [8, 31], [36, 31], [47, 21], [62, 18], [64, 6]],
  'sedã': [[0, 6], [0, 19], [13, 21], [22, 31], [42, 31], [52, 21], [68, 18], [70, 6]],
  suv: [[0, 7], [0, 25], [5, 37], [41, 37], [50, 25], [64, 22], [65, 7]],
  picape: [[0, 7], [0, 21], [26, 21], [27, 35], [48, 35], [56, 23], [72, 20], [73, 7]],
};
const VIDRO: Record<Carroceria, P[]> = {
  hatch: [[5, 21], [10, 28.5], [34, 28.5], [43, 21]],
  'sedã': [[18, 22], [24, 28.5], [40, 28.5], [48, 22]],
  suv: [[4, 26], [7, 34], [39, 34], [46, 26]],
  picape: [[30, 23], [30, 32], [46, 32], [53, 23]],
};

export function carro(tipo: Carroceria, cor: CorCarro): { formas: Forma[]; viewBox: string } {
  const perfil = PERFIL[tipo];
  const L = perfil[perfil.length - 1][0];
  const D = 26;
  const roda = (x: number) => [...disco(x, 7, 8, D - 4, 5, PN), ...disco(x, 7, 4, D + 1, 1, '#c5ced6')];
  return {
    viewBox: `-28 -36 ${(L + D) * 0.866 + 6} ${(L + D) * 0.5 + 42}`,
    formas: [
      ...prisma(perfil, 0, D, CORES_CARRO[cor]),
      { pontos: VIDRO[tipo].map(([x, z]) => iso(x, D, z)).join(' '), cor: '#152433' },
      ...caixa(L - 2, 12, 2, 4, D - 8, 6, '#ffe9a8'),
      ...roda(14),
      ...roda(L - 14),
    ],
  };
}
