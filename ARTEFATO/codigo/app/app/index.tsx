// Vitrine interna dos componentes base (TSK-010). A TSK-011 troca esta tela pelas abas.
import { Carro, IconeSistema } from '@/components/iso';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Field } from '@/components/ui/field';
import { Progress } from '@/components/ui/progress';
import { Tag } from '@/components/ui/tag';
import { Text } from '@/components/ui/text';
import { CARROCERIAS, CORES_CARRO, SISTEMAS, type Carroceria, type CorCarro, type Sistema } from '@/lib/iso';
import { Stack } from 'expo-router';
import * as React from 'react';
import { Pressable, ScrollView, View } from 'react-native';

export default function Vitrine() {
  const [sistema, setSistema] = React.useState<Sistema>('motor');
  const [tipo, setTipo] = React.useState<Carroceria>('hatch');
  const [cor, setCor] = React.useState<CorCarro>('Vermelho');

  return (
    <>
      <Stack.Screen options={{ title: 'AudioMech · componentes' }} />
      <ScrollView contentContainerClassName="w-full max-w-md self-center gap-4 p-4">
        <Card>
          <Carro tipo={tipo} cor={cor} />
          <View className="flex-row flex-wrap gap-2">
            {CARROCERIAS.map((t) => (
              <Button key={t} variant={t === tipo ? 'default' : 'outline'} onPress={() => setTipo(t)}>
                <Text>{t}</Text>
              </Button>
            ))}
          </View>
          <View className="flex-row flex-wrap gap-2">
            {(Object.keys(CORES_CARRO) as CorCarro[]).map((c) => (
              <Button key={c} variant={c === cor ? 'default' : 'outline'} onPress={() => setCor(c)}>
                <Text>{c}</Text>
              </Button>
            ))}
          </View>
        </Card>

        <View className="flex-row flex-wrap justify-between gap-y-2">
          {SISTEMAS.map((s) => (
            <Pressable
              key={s}
              role="button"
              accessibilityState={{ selected: s === sistema }}
              onPress={() => setSistema(s)}
              className={`w-[23.5%] items-center rounded-lg border bg-card py-2 ${s === sistema ? 'border-primary' : 'border-border'}`}>
              <IconeSistema sistema={s} />
              <Text className="text-center text-xs">{s}</Text>
            </Pressable>
          ))}
        </View>

        <Card>
          <View className="flex-row gap-2">
            <Tag>testes</Tag>
            <Tag tom="ok">confirmada</Tag>
            <Tag tom="critico">crítico</Tag>
          </View>
          <Progress feito={2} total={5} />
          <Field rotulo="Placa" placeholder="AAA0A00" autoCapitalize="characters" />
          <Field rotulo="Contato" erro="Informe nome e contato." />
          <Button size="lg">
            <Text>Iniciar nova triagem</Text>
          </Button>
          <Button disabled>
            <Text>Concluir testes</Text>
          </Button>
        </Card>
      </ScrollView>
    </>
  );
}
