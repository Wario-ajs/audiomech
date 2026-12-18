import { CartaoTriagem } from '@/components/cartao-triagem';
import { Tela } from '@/components/tela';
import { Button } from '@/components/ui/button';
import { Text } from '@/components/ui/text';
import { EXEMPLOS, FILTROS, filtrar, type Filtro } from '@/lib/triagens';
import * as React from 'react';
import { View } from 'react-native';

export default function Triagens() {
  const [filtro, setFiltro] = React.useState<Filtro>('abertas');
  const lista = filtrar(EXEMPLOS, filtro);

  return (
    <Tela>
      <View className="flex-row flex-wrap gap-2">
        {FILTROS.map((f) => (
          <Button key={f} variant={f === filtro ? 'default' : 'outline'} accessibilityState={{ selected: f === filtro }} onPress={() => setFiltro(f)}>
            <Text>{f}</Text>
          </Button>
        ))}
      </View>
      {lista.length ? (
        lista.map((t) => <CartaoTriagem key={t.id} triagem={t} />)
      ) : (
        <Text className="text-muted-foreground">Nenhuma triagem aqui.</Text>
      )}
    </Tela>
  );
}
