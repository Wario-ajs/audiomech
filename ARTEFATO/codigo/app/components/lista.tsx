import { Carro } from '@/components/iso';
import { Tag } from '@/components/ui/tag';
import { Text } from '@/components/ui/text';
import { nomeVeiculo, type Cliente, type Veiculo } from '@/lib/cadastro';
import { THEME } from '@/lib/theme';
import { PlusIcon } from 'lucide-react-native';
import { Pressable, View } from 'react-native';

const CARTAO = 'flex-row items-center gap-3 rounded-lg border border-border bg-card p-3 active:border-primary';

export function CartaoCliente({ cliente: c, onPress }: { cliente: Cliente; onPress: () => void }) {
  return (
    <Pressable role="button" onPress={onPress} className={CARTAO}>
      <View className="flex-1">
        <Text className="font-bold">{c.nome}</Text>
        <Text className="text-sm text-muted-foreground">{c.contato}</Text>
      </View>
      <Tag>{c.tipo}</Tag>
    </Pressable>
  );
}

export function CartaoVeiculo({ veiculo: v, legenda, onPress }: { veiculo: Veiculo; legenda?: string; onPress: () => void }) {
  return (
    <Pressable role="button" onPress={onPress} className={CARTAO}>
      <View className="w-16">
        <Carro tipo={v.tipo} cor={v.cor} altura={48} />
      </View>
      <View className="flex-1">
        <Text className="font-bold">{nomeVeiculo(v)}</Text>
        <Text className="text-sm text-muted-foreground">{legenda ? `${v.placa} · ${legenda}` : v.placa}</Text>
      </View>
    </Pressable>
  );
}

// Botão "+" flutuante, fixo sobre a lista.
export function BotaoFlutuante({ rotulo, onPress }: { rotulo: string; onPress: () => void }) {
  return (
    <Pressable
      role="button"
      accessibilityLabel={`Adicionar ${rotulo}`}
      onPress={onPress}
      className="absolute bottom-6 right-5 h-14 flex-row items-center gap-2 rounded-full bg-primary px-5 active:opacity-80">
      <PlusIcon color={THEME.primaryForeground} size={22} />
      <Text className="font-bold text-primary-foreground">{rotulo}</Text>
    </Pressable>
  );
}
