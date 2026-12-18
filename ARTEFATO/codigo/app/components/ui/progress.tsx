import { Text } from '@/components/ui/text';
import { View } from 'react-native';

export function Progress({ feito, total }: { feito: number; total: number }) {
  const pct = total > 0 ? Math.min(100, Math.max(0, (feito / total) * 100)) : 0;
  return (
    <View className="gap-1" accessibilityRole="progressbar" accessibilityValue={{ min: 0, max: total, now: feito }}>
      <View className="h-2 overflow-hidden rounded-full bg-accent">
        <View className="h-full rounded-full bg-primary" style={{ width: `${pct}%` }} />
      </View>
      <Text className="text-xs text-muted-foreground">{feito} de {total} passos</Text>
    </View>
  );
}
