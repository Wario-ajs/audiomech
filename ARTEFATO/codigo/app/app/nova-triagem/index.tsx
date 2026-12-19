import { BotaoFlutuante, CartaoCliente } from '@/components/lista';
import { Tela, Titulo } from '@/components/tela';
import { useStore } from '@/lib/store';
import { Stack, router } from 'expo-router';
import { View } from 'react-native';

export default function EscolherCliente() {
  const { clientes } = useStore();
  return (
    <View className="flex-1">
      <Stack.Screen options={{ title: 'Nova triagem' }} />
      <Tela comBotao>
        <Titulo>1 · Cliente</Titulo>
        {clientes.map((c) => (
          <CartaoCliente key={c.id} cliente={c} onPress={() => router.push({ pathname: '/nova-triagem/[cliente]', params: { cliente: c.id } })} />
        ))}
      </Tela>
      <BotaoFlutuante rotulo="Cliente" onPress={() => router.push({ pathname: '/cliente/novo', params: { triagem: '1' } })} />
    </View>
  );
}
