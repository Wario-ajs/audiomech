import { View } from 'react-native';

// atalho: onda estática; animar com Reanimated quando houver gravação real (TSK-013).
export function Onda() {
  return (
    <View className="h-12 flex-row items-center gap-[3px]" aria-hidden>
      {Array.from({ length: 36 }, (_, i) => (
        <View key={i} className="flex-1 rounded-sm bg-primary" style={{ height: `${20 + Math.abs(Math.sin(i * 1.7)) * 75}%` }} />
      ))}
    </View>
  );
}
