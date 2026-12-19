import { Chips } from '@/components/chips';
import { EmConstrucao } from '@/components/em-construcao';
import { Carro } from '@/components/iso';
import { Tela } from '@/components/tela';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Field } from '@/components/ui/field';
import { Text } from '@/components/ui/text';
import { CATALOGO, OUTRO, semErros, validarVeiculo, type Erros, type NovoVeiculo } from '@/lib/cadastro';
import { CARROCERIAS, CORES_CARRO, type Carroceria, type CorCarro } from '@/lib/iso';
import { useStore } from '@/lib/store';
import { Stack, router, useLocalSearchParams } from 'expo-router';
import * as React from 'react';

export default function VeiculoNovo() {
  const { cliente, triagem } = useLocalSearchParams<{ cliente: string; triagem?: string }>();
  const { clientes, veiculos, addVeiculo } = useStore();
  const [v, setV] = React.useState<NovoVeiculo>({
    clienteId: cliente, marca: '', modelo: '', ano: '', versao: '', cor: '', placa: '', km: '', adaptacoes: '', outros: '', tipo: '',
  });
  const [marcaSel, setMarca] = React.useState('');
  const [modeloSel, setModelo] = React.useState('');
  const [erros, setErros] = React.useState<Erros<NovoVeiculo>>({});
  const mudar = (k: keyof NovoVeiculo) => (valor: string) => setV((a) => ({ ...a, [k]: valor }));

  if (!clientes.some((c) => c.id === cliente)) return <EmConstrucao texto="Cliente não encontrado." />;

  const marcaLivre = marcaSel === OUTRO;
  const modeloLivre = marcaLivre || modeloSel === OUTRO;

  function escolherMarca(m: string) {
    setMarca(m);
    setModelo('');
    setV((a) => ({ ...a, marca: m === OUTRO ? '' : m, modelo: '', tipo: '' }));
  }
  function escolherModelo(m: string) {
    setModelo(m);
    setV((a) => ({ ...a, modelo: m === OUTRO ? '' : m, tipo: CATALOGO[marcaSel]?.[m] ?? '' }));
  }
  function salvar() {
    const e = validarVeiculo(v, veiculos);
    setErros(e);
    if (!semErros(e)) return;
    const id = addVeiculo(v);
    router.replace(triagem ? { pathname: '/nova-triagem/rotina', params: { veiculo: id } } : { pathname: '/veiculo/[id]', params: { id } });
  }

  return (
    <>
      <Stack.Screen options={{ title: 'Novo veículo' }} />
      <Tela>
        <Card className="items-center">
          <Carro tipo={(v.tipo || 'hatch') as Carroceria} cor={(v.cor || 'Prata') as CorCarro} />
          <Text className="text-xs text-muted-foreground">Ilustração da carroceria, não do modelo exato</Text>
        </Card>
        <Chips rotulo="Marca" opcoes={[...Object.keys(CATALOGO), OUTRO]} valor={marcaSel} onChange={escolherMarca} erro={marcaLivre ? undefined : erros.marca} />
        {marcaLivre ? <Field rotulo="Nome da marca" value={v.marca} onChangeText={mudar('marca')} erro={erros.marca} /> : null}
        {marcaSel && !marcaLivre ? (
          <Chips rotulo="Modelo" opcoes={[...Object.keys(CATALOGO[marcaSel]), OUTRO]} valor={modeloSel} onChange={escolherModelo} erro={modeloLivre ? undefined : erros.modelo} />
        ) : null}
        {modeloLivre ? (
          <>
            <Field rotulo="Nome do modelo" value={v.modelo} onChangeText={mudar('modelo')} erro={erros.modelo} />
            <Chips rotulo="Carroceria" opcoes={CARROCERIAS} valor={v.tipo} onChange={mudar('tipo')} erro={erros.tipo} />
          </>
        ) : null}
        <Chips rotulo="Cor" opcoes={Object.keys(CORES_CARRO)} valor={v.cor} onChange={mudar('cor')} erro={erros.cor} cores={CORES_CARRO} />
        <Field rotulo="Ano" keyboardType="number-pad" maxLength={4} value={v.ano} onChangeText={mudar('ano')} erro={erros.ano} />
        <Field rotulo="Versão / motorização" value={v.versao} onChangeText={mudar('versao')} erro={erros.versao} />
        <Field rotulo="Placa" autoCapitalize="characters" maxLength={8} value={v.placa} onChangeText={mudar('placa')} erro={erros.placa} />
        <Field rotulo="Quilometragem" keyboardType="number-pad" value={v.km} onChangeText={mudar('km')} erro={erros.km} />
        <Field rotulo="Adaptações e peças importantes trocadas (opcional)" value={v.adaptacoes} onChangeText={mudar('adaptacoes')} multiline />
        <Field rotulo="Outros dados (opcional)" value={v.outros} onChangeText={mudar('outros')} multiline />
        {semErros(erros) ? null : (
          <Text role="alert" className="text-destructive">
            Revise os campos destacados.
          </Text>
        )}
        <Button size="lg" onPress={salvar}>
          <Text>Salvar e vincular ao cliente</Text>
        </Button>
      </Tela>
    </>
  );
}
