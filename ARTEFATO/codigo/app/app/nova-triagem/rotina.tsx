import { EmConstrucao } from '@/components/em-construcao';
import { Stack } from 'expo-router';

export default function Rotina() {
  return (
    <>
      <Stack.Screen options={{ title: 'Nova triagem' }} />
      <EmConstrucao texto="3 · A escolha da rotina de diagnóstico e os testes chegam na TSK-013." />
    </>
  );
}
