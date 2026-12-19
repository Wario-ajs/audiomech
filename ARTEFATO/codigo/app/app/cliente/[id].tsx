import { EmConstrucao } from '@/components/em-construcao';
import { BotaoFlutuante, CartaoVeiculo } from '@/components/lista';
import { Tela, Titulo } from '@/components/tela';
import { Card } from '@/components/ui/card';
import { Text } from '@/components/ui/text';
import { useStore } from '@/lib/store';
import { Stack, router, useLocalSearchParams } from 'expo-router';
import { View } from 'react-native';

export default function DetalheCliente() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const { clientes, veiculos } = useStore();
  const c = clientes.find((x) => x.id === id);
  if (!c) return <EmConstrucao texto="Cliente não encontrado." />;
  const dele = veiculos.filter((v) => v.clienteId === c.id);

  return (
    <View className="flex-1">
      <Stack.Screen options={{ title: 'Cliente' }} />
      <Tela comBotao>
        <Card>
          <Text className="text-lg font-bold">{c.nome}</Text>
          <Text className="text-muted-foreground">
            {c.tipo} · {c.contato}
            {c.documento ? ` · ${c.documento}` : ''}
          </Text>
        </Card>
        <Titulo>Veículos</Titulo>
        {dele.map((v) => (
          <CartaoVeiculo key={v.id} veiculo={v} onPress={() => router.push({ pathname: '/veiculo/[id]', params: { id: v.id } })} />
        ))}
        {dele.length ? null : <Text className="text-muted-foreground">Nenhum veículo ainda.</Text>}
      </Tela>
      <BotaoFlutuante rotulo="Veículo" onPress={() => router.push({ pathname: '/veiculo/novo', params: { cliente: c.id } })} />
    </View>
  );
}
