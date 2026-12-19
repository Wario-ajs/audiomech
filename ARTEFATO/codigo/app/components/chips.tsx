import { Button } from '@/components/ui/button';
import { Text } from '@/components/ui/text';
import { View } from 'react-native';

type Props = { rotulo: string; opcoes: readonly string[]; valor: string; onChange: (v: string) => void; erro?: string; cores?: Record<string, string> };

export function Chips({ rotulo, opcoes, valor, onChange, erro, cores }: Props) {
  return (
    <View className="gap-1">
      <Text className="text-sm text-muted-foreground">{rotulo}</Text>
      <View className="flex-row flex-wrap gap-2">
        {opcoes.map((o) => (
          <Button key={o} variant={o === valor ? 'default' : 'outline'} accessibilityState={{ selected: o === valor }} onPress={() => onChange(o)}>
            {cores ? <View className="h-3 w-3 rounded-full border border-muted-foreground" style={{ backgroundColor: cores[o] }} /> : null}
            <Text>{o}</Text>
          </Button>
        ))}
      </View>
      {erro ? (
        <Text role="alert" className="text-sm text-destructive">
          {erro}
        </Text>
      ) : null}
    </View>
  );
}
