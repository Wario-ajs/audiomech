import { BotaoFlutuante, CartaoCliente } from '@/components/lista';
import { Tela } from '@/components/tela';
import { useStore } from '@/lib/store';
import { router } from 'expo-router';
import { View } from 'react-native';

export default function Clientes() {
  const { clientes } = useStore();
  return (
    <View className="flex-1">
      <Tela comBotao>
        {clientes.map((c) => (
          <CartaoCliente key={c.id} cliente={c} onPress={() => router.push({ pathname: '/cliente/[id]', params: { id: c.id } })} />
        ))}
      </Tela>
      <BotaoFlutuante rotulo="Cliente" onPress={() => router.push('/cliente/novo')} />
    </View>
  );
}
