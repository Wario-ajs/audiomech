import { Text } from '@/components/ui/text';
import { ScrollView } from 'react-native';

export function Tela({ children }: { children: React.ReactNode }) {
  return <ScrollView contentContainerClassName="w-full max-w-md self-center gap-3 p-4">{children}</ScrollView>;
}

export function Titulo({ children }: { children: string }) {
  return (
    <Text role="heading" className="mt-2 font-mono text-xs font-bold uppercase tracking-widest text-muted-foreground">
      {children}
    </Text>
  );
}
