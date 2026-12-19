import { CartaoVeiculo } from '@/components/lista';
import { Tela } from '@/components/tela';
import { Text } from '@/components/ui/text';
import { useStore } from '@/lib/store';
import { router } from 'expo-router';

export default function Veiculos() {
  const { clientes, veiculos } = useStore();
  return (
    <Tela>
      {veiculos.map((v) => (
        <CartaoVeiculo
          key={v.id}
          veiculo={v}
          legenda={clientes.find((c) => c.id === v.clienteId)?.nome}
          onPress={() => router.push({ pathname: '/veiculo/[id]', params: { id: v.id } })}
        />
      ))}
      <Text className="text-sm text-muted-foreground">Para adicionar um veículo, abra o cliente.</Text>
    </Tela>
  );
}
