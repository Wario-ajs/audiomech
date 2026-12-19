// Tela interna (rota /captura-teste): prova de captura sem filtro (TSK-001). Não é o fluxo do produto.
import { Tela, Titulo } from '@/components/tela';
import { Button } from '@/components/ui/button';
import { Text } from '@/components/ui/text';
import { FONTES, opcoesCaptura } from '@/lib/captura';
import { variacaoDb } from '@/lib/nivel';
import {
  requestRecordingPermissionsAsync,
  setAudioModeAsync,
  useAudioPlayer,
  useAudioRecorder,
  useAudioRecorderState,
  type RecordingSource,
} from 'expo-audio';
import { Stack } from 'expo-router';
import * as Sharing from 'expo-sharing';
import * as React from 'react';
import { View } from 'react-native';

export default function CapturaTeste() {
  const [fonte, setFonte] = React.useState<RecordingSource>('unprocessed');
  return (
    <>
      <Stack.Screen options={{ title: 'Teste de captura' }} />
      <Tela>
        <Text>Use um som constante (ventilador ou o motor em marcha lenta), com o celular parado. Grave 20 s com cada fonte.</Text>
        <Titulo>Fonte</Titulo>
        <View className="flex-row flex-wrap gap-2">
          {FONTES.map((f) => (
            <Button key={f} variant={f === fonte ? 'default' : 'outline'} accessibilityState={{ selected: f === fonte }} onPress={() => setFonte(f)}>
              <Text>{f}</Text>
            </Button>
          ))}
        </View>
        {/* key: o gravador é recriado com as opções da fonte escolhida */}
        <Gravador key={fonte} fonte={fonte} />
      </Tela>
    </>
  );
}

function Gravador({ fonte }: { fonte: RecordingSource }) {
  const gravador = useAudioRecorder(opcoesCaptura(fonte));
  const estado = useAudioRecorderState(gravador, 250);
  const [uri, setUri] = React.useState<string | null>(null);
  const [erro, setErro] = React.useState<string | null>(null);
  const amostras = React.useRef<number[]>([]);
  const player = useAudioPlayer(uri);
  const segundos = Math.round(estado.durationMillis / 1000);
  const variacao = uri ? variacaoDb(amostras.current) : null;

  React.useEffect(() => {
    if (estado.isRecording && estado.metering !== undefined) amostras.current.push(estado.metering);
  }, [estado.isRecording, estado.durationMillis, estado.metering]);

  const tentar = (acao: () => Promise<void>) => async () => {
    setErro(null);
    try {
      await acao();
    } catch (e) {
      setErro(e instanceof Error ? e.message : String(e));
    }
  };

  const gravar = tentar(async () => {
    if (!(await requestRecordingPermissionsAsync()).granted) throw new Error('Permita o uso do microfone nas configurações do aparelho.');
    await setAudioModeAsync({ allowsRecording: true, playsInSilentMode: true });
    setUri(null);
    amostras.current = [];
    await gravador.prepareToRecordAsync();
    gravador.record();
  });

  // Evita chamar stop duas vezes (botão e limite de 30 s).
  const parando = React.useRef(false);
  const parar = tentar(async () => {
    if (parando.current) return;
    parando.current = true;
    try {
      await gravador.stop();
      await setAudioModeAsync({ allowsRecording: false, playsInSilentMode: true });
      setUri(gravador.uri);
    } finally {
      parando.current = false;
    }
  });

  React.useEffect(() => {
    if (estado.isRecording && estado.durationMillis >= 30_000) parar();
  }, [estado.isRecording, estado.durationMillis]);

  return (
    <View className="gap-3">
      {erro ? (
        <Text role="alert" className="text-destructive">
          {erro}
        </Text>
      ) : null}
      <Button size="lg" onPress={estado.isRecording ? parar : gravar}>
        <Text>{estado.isRecording ? `Parar (${segundos} s)` : 'Gravar'}</Text>
      </Button>
      {estado.isRecording && estado.metering !== undefined ? <Text>Nível: {estado.metering.toFixed(0)} dB</Text> : null}
      {uri ? (
        <>
          <Text>
            {fonte}: variação do começo ao fim {variacao === null ? 'sem medição' : `${variacao > 0 ? '+' : ''}${variacao.toFixed(1)} dB`}
          </Text>
          <Button
            variant="outline"
            onPress={tentar(async () => {
              await player.seekTo(0);
              player.play();
            })}>
            <Text>Ouvir</Text>
          </Button>
          <Button variant="outline" onPress={tentar(() => Sharing.shareAsync(uri, { dialogTitle: `captura ${fonte}` }))}>
            <Text>Compartilhar arquivo</Text>
          </Button>
        </>
      ) : null}
    </View>
  );
}
