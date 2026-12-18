import { ICONES, VIEWBOX_ICONE, carro, type Carroceria, type CorCarro, type Forma, type Sistema } from '@/lib/iso';
import Svg, { Polygon } from 'react-native-svg';

const desenhar = (formas: Forma[]) =>
  formas.map((f, i) => <Polygon key={i} points={f.pontos} fill={f.cor} stroke={f.cor} strokeWidth={0.4} strokeLinejoin="round" />);

export function IconeSistema({ sistema, tamanho = 48 }: { sistema: Sistema; tamanho?: number }) {
  return (
    <Svg width={tamanho} height={tamanho} viewBox={VIEWBOX_ICONE} accessibilityLabel={sistema}>
      {desenhar(ICONES[sistema])}
    </Svg>
  );
}

export function Carro({ tipo, cor, altura = 150 }: { tipo: Carroceria; cor: CorCarro; altura?: number }) {
  const { formas, viewBox } = carro(tipo, cor);
  return (
    <Svg width="100%" height={altura} viewBox={viewBox} accessibilityLabel={`Carro ${tipo} ${cor}, ilustrativo`}>
      {desenhar(formas)}
    </Svg>
  );
}
