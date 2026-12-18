import { Text } from '@/components/ui/text';
import { THEME } from '@/lib/theme';
import { cn } from '@/lib/utils';
import { TextInput, View } from 'react-native';

type Props = React.ComponentProps<typeof TextInput> & { rotulo: string; erro?: string };

export function Field({ rotulo, erro, className, ...props }: Props) {
  return (
    <View className="gap-1">
      <Text className="text-sm text-muted-foreground">{rotulo}</Text>
      <TextInput
        accessibilityLabel={rotulo}
        placeholderTextColor={THEME.mutedForeground}
        className={cn('min-h-12 rounded-md border border-input bg-card px-3 text-base text-foreground', erro && 'border-destructive', className)}
        {...props}
      />
      {erro ? <Text role="alert" className="text-sm text-destructive">{erro}</Text> : null}
    </View>
  );
}
