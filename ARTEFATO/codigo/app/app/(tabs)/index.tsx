import { CartaoTriagem } from '@/components/cartao-triagem';
import { IconeSistema } from '@/components/iso';
import { Onda } from '@/components/onda';
import { Tela, Titulo } from '@/components/tela';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Text } from '@/components/ui/text';
import { ETAPAS, ETAPAS_ABERTAS, EXEMPLOS, aberta, contarPorEtapa, queixas } from '@/lib/triagens';
import { router } from 'expo-router';
import { View } from 'react-native';

const CURTO = { testes: 'Testes', bancada: 'Bancada', final: 'Diagn.', aguardando: 'Aprov.', manutencao: 'Manut.' } as const;

export default function Inicio() {
  const abertas = EXEMPLOS.filter(aberta);
  const ranking = queixas(EXEMPLOS);

  return (
    <Tela>
      <Card className="border-primary/40">
        <Text className="text-xs text-muted-foreground">OFICINA EXEMPLO · DADOS FICTÍCIOS</Text>
        <Text className="text-xl font-bold">Ouça o motor.{'\n'}Confirme na bancada.</Text>
        <Onda />
        <Button size="lg" onPress={() => router.push('/nova-triagem')}>
          <Text>Iniciar nova triagem</Text>
        </Button>
      </Card>

      {/* Atalho só em desenvolvimento, para a prova de captura (TSK-001). */}
      {__DEV__ ? (
        <Button variant="outline" onPress={() => router.push('/captura-teste')}>
          <Text>Teste de captura (interno)</Text>
        </Button>
      ) : null}

      <View className="flex-row gap-3">
        {[
          [abertas.length, 'em aberto'],
          [contarPorEtapa(EXEMPLOS, 'aguardando'), 'aguardando aprovação'],
        ].map(([n, rotulo]) => (
          <Card key={rotulo} className="flex-1 gap-0">
            <Text className="font-mono text-3xl font-bold text-primary">{n}</Text>
            <Text className="text-sm text-muted-foreground">{rotulo}</Text>
          </Card>
        ))}
      </View>

      <Titulo>Pátio por etapa</Titulo>
      <Card className="flex-row gap-1 px-2">
        {ETAPAS_ABERTAS.map((e) => {
          const n = contarPorEtapa(EXEMPLOS, e);
          return (
            <View key={e} accessible accessibilityLabel={`${ETAPAS[e]}: ${n}`} className={`flex-1 items-center border-t-2 pt-1 ${n ? 'border-primary' : 'border-border'}`}>
              <Text className={`font-mono text-xl font-bold ${n ? 'text-primary' : ''}`}>{n}</Text>
              <Text className="text-xs text-muted-foreground">{CURTO[e]}</Text>
            </View>
          );
        })}
      </Card>

      <Titulo>Continuar de onde parou</Titulo>
      {abertas.map((t) => (
        <CartaoTriagem key={t.id} triagem={t} />
      ))}

      <Titulo>Queixas (exemplo)</Titulo>
      <Card>
        {ranking.map(({ sistema, total }) => (
          <View key={sistema} className="flex-row items-center gap-3">
            <IconeSistema sistema={sistema} tamanho={36} />
            <View className="flex-1 gap-1">
              <Text className="text-sm">
                {sistema} · {total}
              </Text>
              <View className="h-1.5 rounded-full bg-primary" style={{ width: `${(total / ranking[0].total) * 100}%` }} />
            </View>
          </View>
        ))}
      </Card>
    </Tela>
  );
}
