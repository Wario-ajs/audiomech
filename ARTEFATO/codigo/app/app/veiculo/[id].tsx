import { CartaoTriagem } from '@/components/cartao-triagem';
import { EmConstrucao } from '@/components/em-construcao';
import { Carro } from '@/components/iso';
import { Tela, Titulo } from '@/components/tela';
import { Card } from '@/components/ui/card';
import { Text } from '@/components/ui/text';
import { nomeVeiculo } from '@/lib/cadastro';
import { useStore } from '@/lib/store';
import { EXEMPLOS } from '@/lib/triagens';
import { Stack, useLocalSearchParams } from 'expo-router';

export default function DetalheVeiculo() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const { clientes, veiculos } = useStore();
  const v = veiculos.find((x) => x.id === id);
  if (!v) return <EmConstrucao texto="Veículo não encontrado." />;
  const historico = EXEMPLOS.filter((t) => t.veiculoId === v.id);

  return (
    <>
      <Stack.Screen options={{ title: 'Veículo' }} />
      <Tela>
        <Card>
          <Carro tipo={v.tipo} cor={v.cor} />
          <Text className="text-lg font-bold">
            {nomeVeiculo(v)} {v.versao}
          </Text>
          <Text className="text-muted-foreground">
            Placa {v.placa} · {v.km} km
          </Text>
          <Text className="text-muted-foreground">Cliente: {clientes.find((c) => c.id === v.clienteId)?.nome}</Text>
          <Text className="text-muted-foreground">Adaptações: {v.adaptacoes || 'nenhuma'}</Text>
          {v.outros ? <Text className="text-muted-foreground">{v.outros}</Text> : null}
        </Card>
        <Titulo>Histórico</Titulo>
        {historico.map((t) => (
          <CartaoTriagem key={t.id} triagem={t} />
        ))}
        {historico.length ? null : <Text className="text-muted-foreground">Sem triagens.</Text>}
      </Tela>
    </>
  );
}
