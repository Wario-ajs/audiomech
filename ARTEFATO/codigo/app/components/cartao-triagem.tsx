import { Carro } from '@/components/iso';
import { Tag } from '@/components/ui/tag';
import { Text } from '@/components/ui/text';
import { ETAPAS, andamento, type Triagem } from '@/lib/triagens';
import { Link } from 'expo-router';
import { Pressable, View } from 'react-native';

export function CartaoTriagem({ triagem: t }: { triagem: Triagem }) {
  return (
    <Link href={{ pathname: '/triagem/[id]', params: { id: t.id } }} asChild>
      <Pressable
        role="button"
        accessibilityLabel={`${t.veiculo}, ${t.cliente}, ${ETAPAS[t.etapa]}`}
        className="gap-2 rounded-lg border border-border bg-card p-3 active:border-primary">
        <View className="flex-row items-center gap-3">
          <View className="w-16">
            <Carro tipo={t.tipo} cor={t.cor} altura={48} />
          </View>
          <View className="flex-1 gap-1">
            <Text className="font-bold">{t.veiculo}</Text>
            <Text className="text-sm text-muted-foreground">
              {t.cliente} · {t.placa}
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
