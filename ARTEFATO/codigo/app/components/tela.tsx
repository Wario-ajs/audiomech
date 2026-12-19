import { Text } from '@/components/ui/text';
import { useStore } from '@/lib/store';
import { ScrollView } from 'react-native';

export function Tela({ children, comBotao }: { children: React.ReactNode; comBotao?: boolean }) {
  const { falha } = useStore();
  return (
    <ScrollView keyboardShouldPersistTaps="handled" contentContainerClassName={`w-full max-w-md self-center gap-3 p-4 ${comBotao ? 'pb-28' : ''}`}>
      {falha ? (
        <Text role="alert" className="text-destructive">
          {falha}
        </Text>
      ) : null}
      {children}
    </ScrollView>
  );
}

export function Titulo({ children }: { children: string }) {
  return (
    <Text role="heading" className="mt-2 font-mono text-xs font-bold uppercase tracking-widest text-muted-foreground">
      {children}
    </Text>
  );
}
