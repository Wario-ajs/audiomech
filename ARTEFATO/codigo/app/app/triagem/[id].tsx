import { CartaoTriagem } from '@/components/cartao-triagem';
import { EmConstrucao } from '@/components/em-construcao';
import { Tela } from '@/components/tela';
import { Text } from '@/components/ui/text';
import { EXEMPLOS } from '@/lib/triagens';
import { Stack, useLocalSearchParams } from 'expo-router';

export default function Detalhe() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const triagem = EXEMPLOS.find((t) => t.id === id);
  if (!triagem) return <EmConstrucao texto="Triagem não encontrada." />;

  return (
    <>
      <Stack.Screen options={{ title: 'Triagem' }} />
      <Tela>
        <CartaoTriagem triagem={triagem} />
        <Text className="text-muted-foreground">As etapas da triagem chegam na TSK-013.</Text>
      </Tela>
    </>
  );
}
