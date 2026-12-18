import { cn } from '@/lib/utils';
import { View } from 'react-native';

export function Card({ className, ...props }: React.ComponentProps<typeof View>) {
  return <View className={cn('gap-2 rounded-lg border border-border bg-card p-4', className)} {...props} />;
}
