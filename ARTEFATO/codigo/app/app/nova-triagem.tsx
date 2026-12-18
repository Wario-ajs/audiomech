import { EmConstrucao } from '@/components/em-construcao';
import { Stack } from 'expo-router';

export default function NovaTriagem() {
  return (
    <>
      <Stack.Screen options={{ title: 'Nova triagem' }} />
      <EmConstrucao texto="Cliente, veículo e rotina de diagnóstico chegam nas TSK-012 e TSK-013." />
    </>
  );
}
