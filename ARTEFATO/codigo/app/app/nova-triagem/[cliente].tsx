import { EmConstrucao } from '@/components/em-construcao';
import { BotaoFlutuante, CartaoVeiculo } from '@/components/lista';
import { Tela, Titulo } from '@/components/tela';
import { Text } from '@/components/ui/text';
import { useStore } from '@/lib/store';
import { Stack, router, useLocalSearchParams } from 'expo-router';
import { View } from 'react-native';

export default function EscolherVeiculo() {
  const { cliente } = useLocalSearchParams<{ cliente: string }>();
  const { clientes, veiculos } = useStore();
  const c = clientes.find((x) => x.id === cliente);
  if (!c) return <EmConstrucao texto="Cliente não encontrado." />;
  const dele = veiculos.filter((v) => v.clienteId === c.id);

  return (
    <View className="flex-1">
      <Stack.Screen options={{ title: 'Nova triagem' }} />
      <Tela comBotao>
        <Titulo>2 · Veículo</Titulo>
        <Text className="text-muted-foreground">{c.nome}</Text>
        {dele.map((v) => (
          <CartaoVeiculo key={v.id} veiculo={v} onPress={() => router.push({ pathname: '/nova-triagem/rotina', params: { veiculo: v.id } })} />
        ))}
        {dele.length ? null : <Text className="text-muted-foreground">Este cliente ainda não tem veículo.</Text>}
      </Tela>
      <BotaoFlutuante rotulo="Veículo" onPress={() => router.push({ pathname: '/veiculo/novo', params: { cliente: c.id, triagem: '1' } })} />
    </View>
  );
}
