import { Carro } from '@/components/iso';
import { Tag } from '@/components/ui/tag';
import { Text } from '@/components/ui/text';
import { nomeVeiculo } from '@/lib/cadastro';
import { useStore } from '@/lib/store';
import { ETAPAS, andamento, type Triagem } from '@/lib/triagens';
import { Link } from 'expo-router';
import { Pressable, View } from 'react-native';

export function CartaoTriagem({ triagem: t }: { triagem: Triagem }) {
  const { clientes, veiculos } = useStore();
  const v = veiculos.find((x) => x.id === t.veiculoId);
  if (!v) return null;
  const cliente = clientes.find((c) => c.id === v.clienteId)?.nome ?? '';

  return (
    <Link href={{ pathname: '/triagem/[id]', params: { id: t.id } }} asChild>
      <Pressable
        role="button"
        accessibilityLabel={`${nomeVeiculo(v)}, ${cliente}, ${ETAPAS[t.etapa]}`}
        className="gap-2 rounded-lg border border-border bg-card p-3 active:border-primary">
        <View className="flex-row items-center gap-3">
          <View className="w-16">
            <Carro tipo={v.tipo} cor={v.cor} altura={48} />
          </View>
          <View className="flex-1 gap-1">
            <Text className="font-bold">{nomeVeiculo(v)}</Text>
            <Text className="text-sm text-muted-foreground">
              {cliente} · {v.placa}
            </Text>
            <Tag>{ETAPAS[t.etapa]}</Tag>
          </View>
        </View>
        <View className="h-1.5 overflow-hidden rounded-full bg-accent">
          <View className="h-full rounded-full bg-primary" style={{ width: `${andamento(t)}%` }} />
        </View>
      </Pressable>
    </Link>
  );
}
