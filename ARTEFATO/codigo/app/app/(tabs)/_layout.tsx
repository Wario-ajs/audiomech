import { THEME } from '@/lib/theme';
import { Tabs, router } from 'expo-router';
import { CarIcon, HouseIcon, ListIcon, PlusIcon, UsersIcon, type LucideIcon } from 'lucide-react-native';
import { Pressable, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

const icone = (Icone: LucideIcon) =>
  function IconeAba({ color }: { color: import('react-native').ColorValue }) {
    return <Icone color={color as string} size={22} />;
  };

export default function AbasLayout() {
  const { bottom } = useSafeAreaInsets();

  return (
    <Tabs screenOptions={{
        tabBarActiveTintColor: THEME.primary,
        tabBarInactiveTintColor: THEME.mutedForeground,
        tabBarStyle: { height: 68 + bottom, paddingTop: 6, paddingBottom: bottom + 8 },
      }}>
      <Tabs.Screen name="index" options={{ title: 'AudioMech', tabBarLabel: 'Início', tabBarIcon: icone(HouseIcon) }} />
      <Tabs.Screen name="triagens" options={{ title: 'Triagens', tabBarIcon: icone(ListIcon) }} />
      <Tabs.Screen
        name="nova"
        options={{
          title: 'Nova triagem',
          tabBarButton: () => (
            <View className="flex-1 items-center">
              <Pressable
                role="button"
                accessibilityLabel="Nova triagem"
                onPress={() => router.push('/nova-triagem')}
                className="h-14 w-14 items-center justify-center rounded-full bg-primary active:opacity-80">
                <PlusIcon color={THEME.primaryForeground} size={28} />
              </Pressable>
            </View>
          ),
        }}
      />
      <Tabs.Screen name="veiculos" options={{ title: 'Veículos', tabBarIcon: icone(CarIcon) }} />
      <Tabs.Screen name="clientes" options={{ title: 'Clientes', tabBarIcon: icone(UsersIcon) }} />
    </Tabs>
  );
}
