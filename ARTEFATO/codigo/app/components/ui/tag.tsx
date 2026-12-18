import { Text } from '@/components/ui/text';
import { cn } from '@/lib/utils';
import { View } from 'react-native';

const TONS = {
  destaque: ['border-primary', 'text-primary'],
  ok: ['border-success', 'text-success'],
  critico: ['border-destructive', 'text-destructive'],
} as const;

export function Tag({ children, tom = 'destaque' }: { children: string; tom?: keyof typeof TONS }) {
  const [borda, texto] = TONS[tom];
  return (
    <View className={cn('self-start rounded-full border px-2 py-0.5', borda)}>
      <Text className={cn('font-mono text-xs font-bold uppercase', texto)}>{children}</Text>
    </View>
  );
}
