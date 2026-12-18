import { Tela } from '@/components/tela';
import { Card } from '@/components/ui/card';
import { Text } from '@/components/ui/text';

export function EmConstrucao({ texto }: { texto: string }) {
  return (
    <Tela>
      <Card>
        <Text className="text-muted-foreground">{texto}</Text>
      </Card>
    </Tela>
  );
}
