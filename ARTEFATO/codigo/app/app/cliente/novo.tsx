import { Chips } from '@/components/chips';
import { Tela } from '@/components/tela';
import { Button } from '@/components/ui/button';
import { Field } from '@/components/ui/field';
import { Text } from '@/components/ui/text';
import { semErros, validarCliente, type Erros, type NovoCliente } from '@/lib/cadastro';
import { useStore } from '@/lib/store';
import { Stack, router, useLocalSearchParams } from 'expo-router';
import * as React from 'react';

export default function ClienteNovo() {
  const { triagem } = useLocalSearchParams<{ triagem?: string }>();
  const { addCliente } = useStore();
  const [c, setC] = React.useState<NovoCliente>({ tipo: 'PF', nome: '', contato: '', documento: '' });
  const [erros, setErros] = React.useState<Erros<NovoCliente>>({});
  const mudar = (k: keyof NovoCliente) => (v: string) => setC((a) => ({ ...a, [k]: v }));

  function salvar() {
    const e = validarCliente(c);
    setErros(e);
    if (!semErros(e)) return;
    const id = addCliente(c);
    router.replace(triagem ? { pathname: '/nova-triagem/[cliente]', params: { cliente: id } } : { pathname: '/cliente/[id]', params: { id } });
  }

  return (
    <>
      <Stack.Screen options={{ title: 'Novo cliente' }} />
      <Tela>
        <Chips rotulo="Tipo" opcoes={['PF', 'PJ']} valor={c.tipo} onChange={mudar('tipo')} />
        <Field rotulo={c.tipo === 'PJ' ? 'Razão social' : 'Nome'} value={c.nome} onChangeText={mudar('nome')} erro={erros.nome} />
        <Field rotulo={c.tipo === 'PJ' ? 'CNPJ (opcional)' : 'CPF (opcional)'} value={c.documento} onChangeText={mudar('documento')} />
        <Field rotulo="Telefone ou e-mail" value={c.contato} onChangeText={mudar('contato')} erro={erros.contato} />
        <Button size="lg" onPress={salvar}>
          <Text>Salvar cliente</Text>
        </Button>
      </Tela>
    </>
  );
}
