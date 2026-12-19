// Variação do nível entre o começo e o fim da gravação, em dB. Com um som constante,
// uma queda grande indica redução de ruído ou ganho automático. null = amostras insuficientes.
export function variacaoDb(amostras: number[]): number | null {
  // O expo-audio devolve -160 quando não há leitura (ex.: a primeira); não é som.
  const validas = amostras.filter((x) => x > -160);
  const terco = Math.floor(validas.length / 3);
  if (terco < 1) return null;
  // Mediana: uma batida de porta ou um toque no celular não distorce o resultado.
  const mediana = (a: number[]) => {
    const o = [...a].sort((x, y) => x - y);
    return (o[Math.floor((o.length - 1) / 2)] + o[Math.floor(o.length / 2)]) / 2;
  };
  return mediana(validas.slice(-terco)) - mediana(validas.slice(0, terco));
}
